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

// Fetch staff name
$staffNameQuery = "SELECT Name FROM staff WHERE lecturer_id= '$staffID'";
$staffNameResult = $conn->query($staffNameQuery);
$staffName = ($staffNameResult->num_rows > 0) ? $staffNameResult->fetch_assoc()['Name'] : "Unknown";

// Fetch classes assigned to the staff
$classesSql = "SELECT * FROM classes WHERE lecturer_id = '$staffID'";
$classesResult = $conn->query($classesSql);

// Variables for messages and searched data
$successMessage = "";
$errors = [];
$students = [];
$searchResults = [];

// Handle course search
if (isset($_POST['search_course'])) {
    $courseID = $_POST['course_id'];

    // Fetch students who selected the course
    $studentsQuery = "
        SELECT cs.student_id, s.name AS student_name, ar.grade 
        FROM course_selector cs 
        LEFT JOIN students s ON cs.student_id = s.student_id 
        LEFT JOIN academic_records ar ON cs.student_id = ar.student_id AND cs.course_id = ar.course_id 
        WHERE cs.course_id = '$courseID'";
    $studentsResult = $conn->query($studentsQuery);

    if ($studentsResult->num_rows > 0) {
        while ($row = $studentsResult->fetch_assoc()) {
            $students[] = $row;
        }
    } else {
        $errors[] = "No students found for Course ID '$courseID'.";
    }
}

// Handle academic record submission
if (isset($_POST['submit_grades'])) {
    $records = $_POST['records'];
    foreach ($records as $record) {
        $recordID = $record['record_id'];

        $studentID = $record['student_id'];
        $courseID = $record['course_id'];
        $grade = $record['grade'];

        // Check if the record already exists
        $checkRecordQuery = "SELECT * FROM academic_records WHERE student_id = '$studentID' AND course_id = '$courseID'";
        $checkRecordResult = $conn->query($checkRecordQuery);

        if ($checkRecordResult->num_rows > 0) {
            // Update the grade if record exists
            $updateQuery = "UPDATE academic_records SET grade = '$grade' WHERE student_id = '$studentID' AND course_id = '$courseID'";
            if (!$conn->query($updateQuery)) {
                $errors[] = "Failed to update grade for Student ID '$studentID' and Course ID '$courseID': " . $conn->error;
            }
        } else {
            // Insert new record
            $insertQuery = "INSERT INTO academic_records (record_id,student_id, course_id, grade) VALUES ('recordID','$studentID', '$courseID', '$grade')";
            if (!$conn->query($insertQuery)) {
                $errors[] = "Failed to insert grade for Student ID '$studentID' and Course ID '$courseID': " . $conn->error;
            }
        }
    }

    if (empty($errors)) {
        $successMessage = "Grades submitted successfully!";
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
        table {
            width: 100%;
            border-collapse: collapse;
        }
        table, th, td {
            border: 1px solid #ddd;
            padding: 8px;
        }
        th {
            background-color: #f4f4f4;
        }
        .nav-link {
            display: inline-block;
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
        <h1>Welcome, <?php echo $staffName; ?></h1>
        <a href="logout.php" class="nav-link">Logout</a>

        <h2>Your Classes</h2>
        <table>
            <tr>
                <th>Course ID</th>
                <th>Course Name</th>
                <th>Department</th>
                <th>Room No</th>
            </tr>
            <?php while ($class = $classesResult->fetch_assoc()): ?>
                <tr>
                    <td><?php echo $class['course_id']; ?></td>
                    <td><?php echo $class['course_name']; ?></td>
                    <td><?php echo $class['department_code']; ?></td>
                    <td><?php echo $class['room_no']; ?></td>
                </tr>
            <?php endwhile; ?>
        </table>

        <h2>Search for Students by Course</h2>
        <form method="POST">
            <input type="text" name="course_id" placeholder="Enter Course ID">
            <button type="submit" name="search_course" class="nav-link">Search</button>
        </form>

        <?php if (!empty($students)): ?>
            <form method="POST">
                <table>
                    <tr>
                        <th>Student ID</th>
                        <th>Student Name</th>
                        <th>Current Grade</th>
                        <th>New Grade</th>
                    </tr>
                    <?php foreach ($students as $student): ?>
                        <tr>
                            <td><input type="hidden" name="records[][student_id]" value="<?php echo $student['student_id']; ?>"><?php echo $student['student_id']; ?></td>
                            <td><?php echo $student['student_name']; ?></td>
                            <td><?php echo $student['grade'] ?? 'N/A'; ?></td>
                        
                            <td><input type="text" name="records[][grade]" placeholder="Enter Grade"></td>

                            <td><input type="text" name="records[][record_id]" placeholder="Enter Record ID"></td>
                            <input type="text" name="records[][course_id]" value="<?php echo $_POST['course_id']; ?>">
                        </tr>
                    <?php endforeach; ?>
                </table>
                <button type="submit" name="submit_grades" class="nav-link">Submit Grades</button>
            </form>
        <?php endif; ?>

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
