<?php
session_start();

// Ensure staff is logged in
if (!isset($_SESSION['user_id']) || $_SESSION['user_type'] !== 'staff') {
    header("Location: login.php?type=staff");
    exit();
}

// Database connection
$servername = "localhost";
$username = "root";
$password = "";
$dbname = "school_management";

$conn = new mysqli($servername, $username, $password, $dbname);

// Check connection
if ($conn->connect_error) {
    die("Connection failed: " . $conn->connect_error);
}

// Variables
$staffID = $_SESSION['user_id'];
$staffName = "Unknown";
$classes = [];
$students = [];
$searchResults = [];
$errors = [];
$successMessage = "";

// Fetch staff name
$staffQuery = $conn->prepare("SELECT Name FROM staff WHERE lecturer_id = ?");
$staffQuery->bind_param("s", $staffID);
$staffQuery->execute();
$result = $staffQuery->get_result();
if ($result->num_rows > 0) {
    $staffName = htmlspecialchars($result->fetch_assoc()['Name']);
}

// Fetch classes assigned to the staff
$classQuery = $conn->prepare("SELECT * FROM classes WHERE lecturer_id = ?");
$classQuery->bind_param("s", $staffID);
$classQuery->execute();
$classesResult = $classQuery->get_result();
while ($row = $classesResult->fetch_assoc()) {
    $classes[] = $row;
}

// Handle course search
if ($_SERVER['REQUEST_METHOD'] === 'POST' && isset($_POST['search_course'])) {
    $courseID = htmlspecialchars(trim($_POST['course_id']));
    if (!empty($courseID)) {
        $studentsQuery = $conn->prepare("
            SELECT cs.student_id, s.name AS student_name, ar.grade 
            FROM course_selector cs
            LEFT JOIN students s ON cs.student_id = s.student_id 
            LEFT JOIN academic_records ar ON cs.student_id = ar.student_id AND cs.course_id = ar.course_id 
            WHERE cs.course_id = ?");
        $studentsQuery->bind_param("s", $courseID);
        $studentsQuery->execute();
        $result = $studentsQuery->get_result();
        while ($row = $result->fetch_assoc()) {
            $students[] = $row;
        }
        if (empty($students)) {
            $errors[] = "No students found for Course ID '$courseID'.";
        }
    } else {
        $errors[] = "Please enter a valid Course ID.";
    }
}

// Handle grade submission
if ($_SERVER['REQUEST_METHOD'] === 'POST' && isset($_POST['submit_grades'])) {
    if (!empty($_POST['records'])) {
        foreach ($_POST['records'] as $record) {
            $studentID = htmlspecialchars($record['student_id']);
            $courseID = htmlspecialchars($record['course_id']);
            $grade = htmlspecialchars($record['grade']);

            if (!empty($studentID) && !empty($courseID) && !empty($grade)) {
                $checkQuery = $conn->prepare("SELECT * FROM academic_records WHERE student_id = ? AND course_id = ?");
                $checkQuery->bind_param("ss", $studentID, $courseID);
                $checkQuery->execute();
                $result = $checkQuery->get_result();

                if ($result->num_rows > 0) {
                    $updateQuery = $conn->prepare("UPDATE academic_records SET grade = ? WHERE student_id = ? AND course_id = ?");
                    $updateQuery->bind_param("sss", $grade, $studentID, $courseID);
                    if (!$updateQuery->execute()) {
                        $errors[] = "Failed to update grade for Student ID '$studentID'.";
                    }
                } else {
                    $insertQuery = $conn->prepare("INSERT INTO academic_records (student_id, course_id, grade) VALUES (?, ?, ?)");
                    $insertQuery->bind_param("sss", $studentID, $courseID, $grade);
                    if (!$insertQuery->execute()) {
                        $errors[] = "Failed to insert grade for Student ID '$studentID'.";
                    }
                }
            } else {
                $errors[] = "Invalid data for one or more records.";
            }
        }

        if (empty($errors)) {
            $successMessage = "Grades submitted successfully!";
        }
    } else {
        $errors[] = "No records submitted.";
    }
}

// Handle academic record search
if ($_SERVER['REQUEST_METHOD'] === 'POST' && isset($_POST['search_records'])) {
    $courseID = htmlspecialchars(trim($_POST['search_course_id']));
    if (!empty($courseID)) {
        $recordQuery = $conn->prepare("
            SELECT ar.student_id, s.name AS student_name, ar.grade 
            FROM academic_records ar 
            LEFT JOIN students s ON ar.student_id = s.student_id 
            WHERE ar.course_id = ?");
        $recordQuery->bind_param("s", $courseID);
        $recordQuery->execute();
        $result = $recordQuery->get_result();
        while ($row = $result->fetch_assoc()) {
            $searchResults[] = $row;
        }
        if (empty($searchResults)) {
            $errors[] = "No academic records found for Course ID '$courseID'.";
        }
    } else {
        $errors[] = "Please enter a valid Course ID.";
    }
}
?>

<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Staff Dashboard</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            background-color: #f4f4f9;
            padding: 20px;
        }
        .container {
            max-width: 800px;
            margin: 0 auto;
            background-color: white;
            padding: 20px;
            border-radius: 10px;
            box-shadow: 0 0 10px rgba(0, 0, 0, 0.1);
        }
        table {
            width: 100%;
            border-collapse: collapse;
        }
        table, th, td {
            border: 1px solid #ddd;
        }
        th, td {
            padding: 10px;
            text-align: left;
        }
        th {
            background-color: #f9f9f9;
        }
        .btn {
            display: inline-block;
            margin-top: 10px;
            padding: 10px 15px;
            background-color: #007BFF;
            color: white;
            text-decoration: none;
            border-radius: 5px;
        }
        .btn:hover {
            background-color: #0056b3;
        }
        .error {
            color: red;
            margin-bottom: 10px;
        }
        .success {
            color: green;
            margin-bottom: 10px;
        }
    </style>
</head>
<body>
<div class="container">
    <h1>Welcome, <?php echo $staffName; ?></h1>
    <a href="logout.php" class="btn">Logout</a>

    <h2>Your Classes</h2>
    <table>
        <tr>
            <th>Course ID</th>
            <th>Course Name</th>
            <th>Department</th>
            <th>Room No</th>
        </tr>
        <?php foreach ($classes as $class): ?>
            <tr>
                <td><?php echo htmlspecialchars($class['course_id']); ?></td>
                <td><?php echo htmlspecialchars($class['course_name']); ?></td>
                <td><?php echo htmlspecialchars($class['department_code']); ?></td>
                <td><?php echo htmlspecialchars($class['room_no']); ?></td>
            </tr>
        <?php endforeach; ?>
    </table>

    <h2>Search Students by Course</h2>
    <form method="POST">
        <input type="text" name="course_id" placeholder="Enter Course ID">
        <button type="submit" name="search_course" class="btn">Search</button>
    </form>

    <?php if (!empty($students)): ?>
        <form method="POST">
            <h3>Students</h3>
            <table>
                <tr>
                    <th>Student ID</th>
                    <th>Name</th>
                    <th>Current Grade</th>
                    <th>New Grade</th>
                </tr>
                <?php foreach ($students as $student): ?>
                    <tr>
                        <td>
                            <input type="hidden" name="records[][student_id]" value="<?php echo htmlspecialchars($student['student_id']); ?>">
                            <?php echo htmlspecialchars($student['student_id']); ?>
                        </td>
                        <td><?php echo htmlspecialchars($student['student_name']); ?></td>
                        <td><?php echo htmlspecialchars($student['grade'] ?? 'N/A'); ?></td>
                        <td>
                            <input type="text" name="records[][grade]" placeholder="Grade">
                            <input type="hidden" name="records[][course_id]" value="<?php echo htmlspecialchars($courseID); ?>">
                        </td>
                    </tr>
                <?php endforeach; ?>
            </table>
            <button type="submit" name="submit_grades" class="btn">Submit Grades</button>
        </form>
    <?php endif; ?>

    <h2>Search Academic Records</h2>
    <form method="POST">
        <input type="text" name="search_course_id" placeholder="Enter Course ID">
        <button type="submit" name="search_records" class="btn">Search</button>
    </form>

    <?php if (!empty($searchResults)): ?>
        <h3>Academic Records</h3>
        <table>
            <tr>
                <th>Student ID</th>
                <th>Name</th>
                <th>Grade</th>
            </tr>
            <?php foreach ($searchResults as $record): ?>
                <tr>
                    <td><?php echo htmlspecialchars($record['student_id']); ?></td>
                    <td><?php echo htmlspecialchars($record['student_name']); ?></td>
                    <td><?php echo htmlspecialchars($record['grade']); ?></td>
                </tr>
            <?php endforeach; ?>
        </table>
    <?php endif; ?>

    <?php if (!empty($errors)): ?>
        <div class="error">
            <ul>
                <?php foreach ($errors as $error): ?>
                    <li><?php echo $error; ?></li>
                <?php endforeach; ?>
            </ul>
        </div>
    <?php elseif (!empty($successMessage)): ?>
        <div class="success"><?php echo $successMessage; ?></div>
    <?php endif; ?>
</div>
</body>
</html>
