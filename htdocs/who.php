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

// Create a database connection
$conn = new mysqli($servername, $username, $password, $dbname);

// Check connection
if ($conn->connect_error) {
    die("Connection failed: " . $conn->connect_error);
}

$staffID = $_SESSION['user_id'];

// Fetch staff name
$staffNameQuery = $conn->prepare("SELECT Name FROM staff WHERE lecturer_id = ?");
$staffNameQuery->bind_param("s", $staffID);
$staffNameQuery->execute();
$staffNameResult = $staffNameQuery->get_result();
$staffName = ($staffNameResult->num_rows > 0) ? $staffNameResult->fetch_assoc()['Name'] : "Unknown";

// Fetch classes assigned to the staff
$classesQuery = $conn->prepare("SELECT * FROM classes WHERE lecturer_id = ?");
$classesQuery->bind_param("s", $staffID);
$classesQuery->execute();
$classesResult = $classesQuery->get_result();

$successMessage = "";
$errors = [];

// Handle academic record submission
if ($_SERVER['REQUEST_METHOD'] === 'POST') {
    $recordID = trim($_POST['record_id']);
    $studentID = trim($_POST['student_id']);
    $courseID = trim($_POST['course_id']);
    $grade = trim($_POST['grade']);

    // Validate inputs
    if (empty($recordID) || empty($studentID) || empty($courseID) || empty($grade)) {
        $errors[] = "All fields are required.";
    } elseif (!is_numeric($recordID)) {
        $errors[] = "Record ID must be a number.";
    } elseif (!is_numeric($grade) || $grade < 0 || $grade > 100) {
        $errors[] = "Grade must be a number between 0 and 100.";
    } else {
        // Check if the record already exists
        $checkQuery = $conn->prepare("SELECT * FROM academic_records WHERE record_id = ?");
        $checkQuery->bind_param("i", $recordID);
        $checkQuery->execute();
        $checkResult = $checkQuery->get_result();

        if ($checkResult->num_rows > 0) {
            // Update existing record
            $updateQuery = $conn->prepare("UPDATE academic_records SET student_id = ?, course_id = ?, grade = ? WHERE record_id = ?");
            $updateQuery->bind_param("ssdi", $studentID, $courseID, $grade, $recordID);
            if ($updateQuery->execute()) {
                $successMessage = "Record updated successfully!";
            } else {
                $errors[] = "Failed to update record: " . $conn->error;
            }
        } else {
            // Insert new record
            $insertQuery = $conn->prepare("INSERT INTO academic_records (record_id, student_id, course_id, grade) VALUES (?, ?, ?, ?)");
            $insertQuery->bind_param("issd", $recordID, $studentID, $courseID, $grade);
            if ($insertQuery->execute()) {
                $successMessage = "Record inserted successfully!";
            } else {
                $errors[] = "Failed to insert record: " . $conn->error;
            }
        }
    }
}

$conn->close();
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
        <h1>Welcome, <?php echo htmlspecialchars($staffName); ?></h1>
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
                    <td><?php echo htmlspecialchars($class['course_id']); ?></td>
                    <td><?php echo htmlspecialchars($class['course_name']); ?></td>
                    <td><?php echo htmlspecialchars($class['department_code']); ?></td>
                    <td><?php echo htmlspecialchars($class['room_no']); ?></td>
                </tr>
            <?php endwhile; ?>
        </table>

        <h2>Record Academic Grades</h2>
        <form method="POST">
            <label for="record_id">Record ID:</label>
            <input type="text" name="record_id" id="record_id" required><br><br>
            <label for="student_id">Student ID:</label>
            <input type="text" name="student_id" id="student_id" required><br><br>
            <label for="course_id">Course ID:</label>
            <input type="text" name="course_id" id="course_id" required><br><br>
            <label for="grade">Grade:</label>
            <input type="text" name="grade" id="grade" required><br><br>
            <button type="submit" class="nav-link">Submit</button>
        </form>

        <?php if (!empty($errors)): ?>
            <div class="error">
                <?php foreach ($errors as $error): ?>
                    <p><?php echo htmlspecialchars($error); ?></p>
                <?php endforeach; ?>
            </div>
        <?php endif; ?>

        <?php if (!empty($successMessage)): ?>
            <div class="success"><?php echo htmlspecialchars($successMessage); ?></div>
        <?php endif; ?>
    </div>
</body>
</html>
