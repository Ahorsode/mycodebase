<?php
session_start();

// Ensure staff is logged in
if (!isset($_SESSION['user_id']) || $_SESSION['user_type'] !== 'staff') {
    header("Location: login.php?type=staff");
    exit();
}

$servername = "localhost";
$username = "root";
$password = "";
$dbname = "school_management";

// Create connection
$conn = new mysqli($servername, $username, $password, $dbname);

// Check connection
if ($conn->connect_error) {
    die("Connection failed: " . $conn->connect_error);
}

$staffID = $_SESSION['user_id'];

// Fetch classes assigned to the staff
$classesSql = "SELECT * FROM classes WHERE lecturer_id = '$staffID'";
$classesResult = $conn->query($classesSql);

// Handle academic record submission
if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    $records = $_POST['records'];
    $errors = [];

    foreach ($records as $index => $record) {
        $studentID = $record['student_id'];
        $courseID = $record['course_id'];
        $grade = $record['grade'];

        // Check if student and course exist
        $studentCheck = $conn->query("SELECT * FROM students WHERE student_id = '$studentID'");
        $courseCheck = $conn->query("SELECT * FROM classes WHERE course_id = '$courseID'");

        if ($studentCheck->num_rows === 0) {
            $errors[] = "Student ID '$studentID' does not exist.";
        } elseif ($courseCheck->num_rows === 0) {
            $errors[] = "Course ID '$courseID' does not exist.";
        } else {
            // Insert academic record
            $insertSql = "INSERT INTO academic_records (student_id, course_id, grade, department_code) 
                          VALUES ('$studentID', '$courseID', '$grade', 
                          (SELECT department_code FROM classes WHERE course_id = '$courseID'))";
            if (!$conn->query($insertSql)) {
                $errors[] = "Error inserting record for Student ID '$studentID' and Course ID '$courseID': " . $conn->error;
            }
        }
    }

    if (empty($errors)) {
        $successMessage = "Academic records added successfully!";
    }
}


// Handle academic record search
if (isset($_POST['search_records'])) {
    $courseID = $_POST['search_course_id'];
    $searchQuery = "
        SELECT ar.student_id, s.name AS student_name, ar.grade 
        FROM academic_records ar 
        LEFT JOIN students s ON ar.student_id = s.student_id 
        WHERE ar.course_id = '$courseID'";
    $searchResult = $conn->query($searchQuery);

    if ($searchResult->num_rows > 0) {
        while ($row = $searchResult->fetch_assoc()) {
            $searchResults[] = $row;
        }
    } else {
        $errors[] = "No academic records found for Course ID '$courseID'.";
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
        .classes-table, .academic-form {
            margin-bottom: 20px;
        }
        table {
            width: 100%;
            border-collapse: collapse;
            margin-bottom: 20px;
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
        .error {
            color: red;
        }
        .success {
            color: green;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>Welcome, Staff</h1>
        <a href="logout.php" class="nav-link">Logout</a>

        <!-- Display Classes -->
        <div class="classes-table">
            <h2>Your Classes</h2>
            <table>
                <tr>
                    <th>Course ID</th>
                    <th>Course Name</th>
                    <th>Department</th>
                    <th>Day/Time</th>
                    <th>Room No</th>
                </tr>
                <?php while ($class = $classesResult->fetch_assoc()): ?>
                    <tr>
                        <td><?php echo $class['course_id']; ?></td>
                        <td><?php echo $class['course_name']; ?></td>
                        <td><?php echo $class['department_code']; ?></td>
                        <td><?php echo $class['day_time']; ?></td>
                        <td><?php echo $class['room_no']; ?></td>
                    </tr>
                <?php endwhile; ?>
            </table>
        </div>

        <!-- Input Academic Records -->
        <div class="academic-form">
            <h2>Input Academic Records</h2>
            <?php if (!empty($errors)): ?>
                <div class="error">
                    <ul>
                        <?php foreach ($errors as $error): ?>
                            <li><?php echo $error; ?></li>
                        <?php endforeach; ?>
                    </ul>
                </div>
            <?php elseif (isset($successMessage)): ?>
                <div class="success"><?php echo $successMessage; ?></div>
            <?php endif; ?>

            <form method="POST">
                <table>
                    <tr>
                        <th>Student ID</th>
                        <th>Course ID</th>
                        <th>Grade</th>
                    </tr>
                    <?php for ($i = 0; $i < 10; $i++): ?>
                        <tr>
                            <td><input type="text" name="records[<?php echo $i; ?>][student_id]" placeholder="Student ID"></td>
                            <td><input type="text" name="records[<?php echo $i; ?>][course_id]" placeholder="Course ID"></td>
                            <td><input type="text" name="records[<?php echo $i; ?>][grade]" placeholder="Grade"></td>
                        </tr>
                    <?php endfor; ?>
                </table>
                <button type="submit" class="nav-link">Submit Records</button>
            </form>
        </div>
        <h2>Search Academic Records</h2>
        <form method="POST">
            <input type="text" name="search_course_id" placeholder="Enter Course ID">
            <button type="submit" name="search_records" class="nav-link">Search</button>
        </form>

        <?php if (!empty($searchResults)): ?>
            <table>
                <tr>
                    <th>Student ID</th>
                    <th>Student Name</th>
                    <th>Grade</th>
                </tr>
                <?php foreach ($searchResults as $record): ?>
                    <tr>
                        <td><?php echo $record['student_id']; ?></td>
                        <td><?php echo $record['student_name']; ?></td>
                        <td><?php echo $record['grade']; ?></td>
                    </tr>
                <?php endforeach; ?>
            </table>
        <?php endif; ?>

        <?php if (!empty($errors)): ?>
            <div class="error">
                <?php foreach ($errors as $error): ?>
                    <p><?php echo $error; ?></p>
                <?php endforeach; ?>
            </div>
        <?php endif; ?>

        <?php if (!empty($successMessage)): ?>
            <div class="success"><?php echo $successMessage; ?></div>
        <?php endif; ?>


    
    </div>
</body>
</html>
