<?php
session_start();

if (!isset($_SESSION['user_id']) || $_SESSION['user_type'] !== 'student') {
    header("Location: login.php?type=student");
    exit();
}

$servername = "localhost";
$username = "root";
$password = "";
$dbname = "school_management";

$conn = new mysqli($servername, $username, $password, $dbname);

if ($conn->connect_error) {
    die("Connection failed: " . $conn->connect_error);
}

$studentID = $_SESSION['user_id'];
$message = ""; // To display success or error messages

if ($_SERVER['REQUEST_METHOD'] == 'POST') {
    $courseID = $_POST['course_id'];

    // Check if the course exists in the classes table
    $courseCheckSql = "SELECT * FROM classes WHERE course_id = ?";
    $stmt = $conn->prepare($courseCheckSql);
    $stmt->bind_param("s", $courseID);
    $stmt->execute();
    $courseCheckResult = $stmt->get_result();

    if ($courseCheckResult->num_rows > 0) {
        // Insert the course into the course_selector table
        $insertSql = "INSERT INTO course_selector (student_id, course_id) VALUES (?, ?)";
        $stmt = $conn->prepare($insertSql);
        $stmt->bind_param("ss", $studentID, $courseID);
        if ($stmt->execute()) {
            $message = "Course successfully added!";
        } else {
            $message = "Error adding course. Please try again.";
        }
    } else {
        $message = "Course not mounted.";
    }
}

// Fetch student details
$sql = "SELECT * FROM students WHERE student_id = '$studentID'";
$result = $conn->query($sql);
$student = $result->fetch_assoc();

// Fetch enrolled courses
$coursesSql = "SELECT * FROM classes INNER JOIN course_selector ON classes.course_id = course_selector.course_id WHERE course_selector.student_id = '$studentID'";
$coursesResult = $conn->query($coursesSql);

// Fetch academic records
$recordsSql = "SELECT * FROM academic_records WHERE student_id = '$studentID'";
$recordsResult = $conn->query($recordsSql);

// Fetch finance transactions
$financeSql = "SELECT * FROM finance WHERE student_id = '$studentID'";
$financeResult = $conn->query($financeSql);

// Handle Add/Drop Course Logic
if ($_SERVER['REQUEST_METHOD'] == 'POST') {
    $courseID = $_POST['course_id'];
    $action = $_POST['action'];

    if ($action === "add") {
        // Check if the course already exists in the course_selector table
        $checkSql = "SELECT * FROM course_selector WHERE student_id = ? AND course_id = ?";
        $stmt = $conn->prepare($checkSql);
        $stmt->bind_param("ss", $studentID, $courseID);
        $stmt->execute();
        $result = $stmt->get_result();

        if ($result->num_rows === 0) {
            // Add course to course_selector table
            $insertSql = "INSERT INTO course_selector (student_id, course_id) VALUES (?, ?)";
            $stmt = $conn->prepare($insertSql);
            $stmt->bind_param("ss", $studentID, $courseID);
            if ($stmt->execute()) {
                $message = "Course successfully added!";
            } else {
                $message = "Error adding course. Please try again.";
            }
        } else {
            $message = "You are already enrolled in this course.";
        }
    } elseif ($action === "drop") {
        // Remove course from course_selector table
        $deleteSql = "DELETE FROM course_selector WHERE student_id = ? AND course_id = ?";
        $stmt = $conn->prepare($deleteSql);
        $stmt->bind_param("ss", $studentID, $courseID);
        if ($stmt->execute()) {
            $message = "Course successfully dropped!";
        } else {
            $message = "Error dropping course. Please try again.";
        }
    }
}

// Fetch student details
$sql = "SELECT * FROM students WHERE student_id = '$studentID'";
$result = $conn->query($sql);
$student = $result->fetch_assoc();

// Fetch all courses
$allCoursesSql = "SELECT * FROM classes";
$allCoursesResult = $conn->query($allCoursesSql);

// Fetch enrolled courses
$enrolledCoursesSql = "SELECT course_id FROM course_selector WHERE student_id = '$studentID'";
$enrolledCoursesResult = $conn->query($enrolledCoursesSql);
$enrolledCourses = [];
while ($row = $enrolledCoursesResult->fetch_assoc()) {
    $enrolledCourses[] = $row['course_id'];
}


?>

<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Student Dashboard</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            background-color: #f8f8f8;
            padding: 20px;
        }
        .container {
            background-color: white;
            padding: 30px;
            border-radius: 10px;
            box-shadow: 0 0 10px rgba(0, 0, 0, 0.1);
        }
        h1, h2 {
            text-align: center;
        }
        .student-info, .course-list, .academic-records, .finance-transaction, .course-selection {
            margin-bottom: 20px;
        }
        table {
            width: 100%;
            border-collapse: collapse;
        }
        table, th, td {
            border: 1px solid #ddd;
            padding: 8px;
            text-align: left;
        }
        th {
            background-color: #f4f4f4;
        }
        .nav-link {
            display: inline-block;
            margin-top: 20px;
            padding: 10px 20px;
            background-color: #007BFF;
            color: white;
            text-decoration: none;
            border-radius: 5px;
        }
        .nav-link:hover {
            background-color: #0056b3;
        }
        .message {
            font-weight: bold;
            margin-bottom: 20px;
            color: green;
        }
        .error {
            color: red;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>Welcome, <?php echo htmlspecialchars($student['Name']); ?>!</h1>
        <a href="index.html" class="nav-link">Logout</a>

        <?php if ($message): ?>
            <p class="message <?php echo strpos($message, 'Error') !== false || strpos($message, 'not mounted') !== false ? 'error' : ''; ?>">
                <?php echo htmlspecialchars($message); ?>
            </p>
        <?php endif; ?>

        <div class="student-info">
            <h2>Your Information</h2>
            <p><strong>Student ID:</strong> <?php echo htmlspecialchars($student['student_id']); ?></p>
            <p><strong>Department:</strong> <?php echo htmlspecialchars($student['Department']); ?></p>
            
        </div>

        <div class="course-list">
            <h2>Your Enrolled Courses</h2>
            <table>
                <tr>
                    <th>Course ID</th>
                    <th>Course Name</th>
                    <th>Department</th>
                    <th>Day/Time</th>
                </tr>
                <?php while ($course = $coursesResult->fetch_assoc()): ?>
                    <tr>
                        <td><?php echo htmlspecialchars($course['course_id']); ?></td>
                        <td><?php echo htmlspecialchars($course['course_name']); ?></td>
                        <td><?php echo htmlspecialchars($course['department_code']); ?></td>
                        <td><?php echo htmlspecialchars($course['day_time']); ?></td>
                    </tr>
                <?php endwhile; ?>
            </table>
        </div>

        <div class="academic-records">
            <h2>Your Academic Records</h2>
            <table>
                <tr>
                    <th>Record ID</th>
                    <th>Course ID</th>
                    <th>Grade</th>
                    <th>Department</th>
                </tr>
                <?php while ($record = $recordsResult->fetch_assoc()): ?>
                    <tr>
                        <td><?php echo htmlspecialchars($record['record_id']); ?></td>
                        <td><?php echo htmlspecialchars($record['course_id']); ?></td>
                        <td><?php echo htmlspecialchars($record['grade']); ?></td>
                        <td><?php echo htmlspecialchars($record['department_code']); ?></td>
                    </tr>
                <?php endwhile; ?>
            </table>
        </div>

        <div class="finance-transaction">
            <h2>Your Finance Transactions</h2>
            <table>
                <tr>
                    <th>Transaction ID</th>
                    <th>Amount</th>
                    <th>Type</th>
                    <th>Student ID</th>
                </tr>
                <?php while ($finance = $financeResult->fetch_assoc()): ?>
                    <tr>
                        <td><?php echo htmlspecialchars($finance['transaction_id']); ?></td>
                        <td><?php echo htmlspecialchars($finance['amount']); ?></td>
                        <td><?php echo htmlspecialchars($finance['type']); ?></td>
                        <td><?php echo htmlspecialchars($finance['student_id']); ?></td>
                    </tr>
                <?php endwhile; ?>
            </table>
        </div>

        <h2>Available Courses</h2>
        <table>
            <tr>
                <th>Course ID</th>
                <th>Course Name</th>
                <th>Department</th>
                <th>Day/Time</th>
                <th>Action</th>
            </tr>
            <?php while ($course = $allCoursesResult->fetch_assoc()): ?>
                <tr>
                    <td><?php echo htmlspecialchars($course['course_id']); ?></td>
                    <td><?php echo htmlspecialchars($course['course_name']); ?></td>
                    <td><?php echo htmlspecialchars($course['department_code']); ?></td>
                    <td><?php echo htmlspecialchars($course['day_time']); ?></td>
                    <td>
                        <?php if (in_array($course['course_id'], $enrolledCourses)): ?>
                            <form method="POST" style="display:inline;">
                                <input type="hidden" name="course_id" value="<?php echo htmlspecialchars($course['course_id']); ?>">
                                <input type="hidden" name="action" value="drop">
                                <button type="submit">Drop</button>
                            </form>
                        <?php else: ?>
                            <form method="POST" style="display:inline;">
                                <input type="hidden" name="course_id" value="<?php echo htmlspecialchars($course['course_id']); ?>">
                                <input type="hidden" name="action" value="add">
                                <button type="submit">Add</button>
                            </form>
                        <?php endif; ?>
                    </td>
                </tr>
            <?php endwhile; ?>
        </table>
    </div>
</body>
</html>
