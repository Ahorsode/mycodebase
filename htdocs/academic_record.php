<?php
// Start session and database connection
session_start();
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

$message = '';
$allRecords = '';

// Handle academic record update
if ($_SERVER["REQUEST_METHOD"] == "POST" && isset($_POST['update_record'])) {
    $recordID = $_POST['record_id'];
    $grade = $_POST['grade'];

    // Update academic record details
    $sql = "UPDATE academic_records SET grade='$grade' WHERE record_id='$recordID'";
    if ($conn->query($sql) === TRUE) {
        $message = "Academic record updated successfully!";
    } else {
        $message = "Error updating record: " . $conn->error;
    }
}

// Handle academic record search by student ID
if ($_SERVER["REQUEST_METHOD"] == "GET" && isset($_GET['search_student'])) {
    $studentID = $_GET['student_id'];

    // Retrieve academic records by student ID
    $sql = "SELECT * FROM academic_records WHERE student_id='$studentID'";
    $result = $conn->query($sql);

    if ($result->num_rows > 0) {
        $allRecords = "<table><tr><th>Record ID</th><th>Student ID</th><th>Course ID</th><th>Grade</th><th>Department Code</th></tr>";
        while ($row = $result->fetch_assoc()) {
            $allRecords .= "<tr><td>" . $row['record_id'] . "</td><td>" . $row['student_id'] . "</td><td>" . $row['course_id'] . 
                            "</td><td>" . $row['grade'] . "</td><td>" . $row['department_code'] . "</td></tr>";
        }
        $allRecords .= "</table>";
    } else {
        $allRecords = "No records found for Student ID: $studentID";
    }
}

// Handle academic record search by course ID
if ($_SERVER["REQUEST_METHOD"] == "GET" && isset($_GET['search_course'])) {
    $courseID = $_GET['course_id'];

    // Retrieve academic records by course ID
    $sql = "SELECT * FROM academic_records WHERE course_id='$courseID'";
    $result = $conn->query($sql);

    if ($result->num_rows > 0) {
        $allRecords = "<table><tr><th>Record ID</th><th>Student ID</th><th>Course ID</th><th>Grade</th><th>Department Code</th></tr>";
        while ($row = $result->fetch_assoc()) {
            $allRecords .= "<tr><td>" . $row['record_id'] . "</td><td>" . $row['student_id'] . "</td><td>" . $row['course_id'] . 
                            "</td><td>" . $row['grade'] . "</td><td>" . $row['department_code'] . "</td></tr>";
        }
        $allRecords .= "</table>";
    } else {
        $allRecords = "No records found for Course ID: $courseID";
    }
}

// View all staff
if ($_SERVER["REQUEST_METHOD"] == "GET" && isset($_GET['view_all_records'])) {
    $sql = "SELECT * FROM academic_records";
    $result = $conn->query($sql);

    if ($result->num_rows > 0) {
        $allRecords = "<table><tr><th>Record ID</th><th>Student ID</th><th>Course ID</th><th>Grade</th><th>Department Code</th></tr>";
        while ($row = $result->fetch_assoc()) {
            $allRecords .= "<tr><td>" . $row['record_id'] . "</td><td>" . $row['student_id'] . "</td><td>" . $row['course_id'] . 
                            "</td><td>" . $row['grade'] . "</td><td>" . $row['department_code'] . "</td></tr>";
        }
        $allRecords .= "</table>";
    } else {
        $allRecords = "No academic records found.";
    }
}
?>

<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Manage Academic Records</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            background-color: #f0f0f0;
            margin: 0;
            padding: 0;
            display: flex;
            justify-content: center;
            align-items: center;
            height: 200vh;
        }
        .container {
            background-color: #fff;
            padding: 20px;
            border-radius: 8px;
            box-shadow: 0 0 10px rgba(0,0,0,0.1);
            width: 80%;
            text-align: center;
        }
        .form-container {
            margin: 20px 0;
        }
        .form-container form {
            display: flex;
            flex-direction: column;
            align-items: center;
        }
        .form-container input {
            margin-bottom: 10px;
            padding: 10px;
            font-size: 16px;
            width: 100%;
            max-width: 300px;
            border: 1px solid #ccc;
            border-radius: 4px;
        }
        .form-container button {
            padding: 10px 20px;
            font-size: 16px;
            background-color: #007BFF;
            color: white;
            border: none;
            border-radius: 4px;
            cursor: pointer;
        }
        .form-container button:hover {
            background-color: #0056b3;
        }
        .message {
            margin: 20px 0;
            padding: 10px;
            background-color: #d4edda;
            color: #155724;
            border: 1px solid #c3e6cb;
            border-radius: 4px;
        }
        table {
            width: 100%;
            border-collapse: collapse;
            margin: 20px 0;
        }
        table, th, td {
            border: 1px solid #ddd;
        }
        th, td {
            padding: 10px;
            text-align: left;
        }
        th {
            background-color: #f2f2f2;
        }
        .nav-link {
            display: inline-block;
            margin-bottom: 20px;
            text-decoration: none;
            background-color: #28a745;
            color: white;
            padding: 10px 20px;
            border-radius: 4px;
        }
        .nav-link:hover {
            background-color: #218838;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>Manage Academic Records</h1>

        <a href="allnew.php" class="nav-link">Back to Admin Dashboard</a>

        <?php if ($message): ?>
            <div class="message"><?php echo $message; ?></div>
        <?php endif; ?>

        <div class="form-container">
            <h2>Update Academic Record</h2>
            <form method="POST" action="">
                <input type="text" name="record_id" placeholder="Record ID" required>
                <input type="text" name="grade" placeholder="New Grade" required>
                <button type="submit" name="update_record">Update Record</button>
            </form>
        </div>

        <div class="form-container">
            <h2>Search Academic Record by Student ID</h2>
            <form method="GET" action="">
                <input type="text" name="student_id" placeholder="Student ID" required>
                <button type="submit" name="search_student">Search</button>
            </form>
        </div>

        <div class="form-container">
            <h2>Search Academic Record by Course ID</h2>
            <form method="GET" action="">
                <input type="text" name="course_id" placeholder="Course ID" required>
                <button type="submit" name="search_course">Search</button>
            </form>
        </div>

        <div class="form-container">
            <h2>View All Academic Records</h2>
            <form method="GET" action="">
                <button type="submit" name="view_all_records">View All</button>
            </form>
            <?php if ($allRecords): ?>
                <?php echo $allRecords; ?>
            <?php endif; ?>
        </div>
    </div>
</body>
</html>
