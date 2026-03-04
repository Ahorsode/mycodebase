<?php
session_start();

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

// Variables for messages
$message = "";
$allStudents = "";

// Register a new student
if ($_SERVER["REQUEST_METHOD"] == "POST" && isset($_POST['register_student'])) {
    $student_id = $_POST['student_id'];
    $name = $_POST['name'];
    $department = $_POST['department'];
    $gender = $_POST['gender'];
    $dob = $_POST['dob'];
    $admin_id = $_POST['admin_id']; // Admin inputs Admin ID

    // Check if student ID is unique
    $check_sql = "SELECT * FROM students WHERE student_id = '$student_id'";
    $check_result = $conn->query($check_sql);

    if ($check_result->num_rows > 0) {
        $message = "Student ID already exists. Please choose a unique ID.";
    } else {
        $sql = "INSERT INTO students (student_id, Name, Department, Gender, DateOfBirth, Admin_id) VALUES ('$student_id', '$name', '$department', '$gender', '$dob', '$admin_id')";
        if ($conn->query($sql) === TRUE) {
            $message = "Student registered successfully!";
        } else {
            $message = "Error: " . $conn->error;
        }
    }
}

// Search for a student
if ($_SERVER["REQUEST_METHOD"] == "GET" && isset($_GET['search_student'])) {
    $student_id = $_GET['student_id'];
    $sql = "SELECT * FROM students WHERE student_id = '$student_id'";
    $result = $conn->query($sql);

    if ($result->num_rows > 0) {
        $student = $result->fetch_assoc();
        $message = "Name: " . $student['Name'] . "<br>Department: " . $student['Department'] . "<br>Gender: " . $student['Gender'] . "<br>DOB: " . $student['DateOfBirth'] . "<br>Admin ID: " . $student['Admin_id'];
    } else {
        $message = "No student found with ID: $student_id";
    }
}

// Update an existing student record
if ($_SERVER["REQUEST_METHOD"] == "POST" && isset($_POST['update_student'])) {
    $student_id = $_POST['student_id'];
    $name = $_POST['name'];
    $department = $_POST['department'];
    $gender = $_POST['gender'];
    $dob = $_POST['dob'];

    $sql = "UPDATE students SET Name = '$name', Department = '$department', Gender = '$gender', DateOfBirth = '$dob' WHERE student_id = '$student_id'";
    if ($conn->query($sql) === TRUE) {
        $message = "Student updated successfully!";
    } else {
        $message = "Error: " . $conn->error;
    }
}

// View all students
if ($_SERVER["REQUEST_METHOD"] == "GET" && isset($_GET['view_all_students'])) {
    $sql = "SELECT * FROM students";
    $result = $conn->query($sql);

    if ($result->num_rows > 0) {
        $allStudents = "<table><tr><th>ID</th><th>Name</th><th>Department</th><th>Gender</th><th>DOB</th><th>Admin ID</th></tr>";
        while ($row = $result->fetch_assoc()) {
            $allStudents .= "<tr><td>" . $row['student_id'] . "</td><td>" . $row['Name'] . "</td><td>" . $row['Department'] . "</td><td>" . $row['Gender'] . "</td><td>" . $row['DateOfBirth'] . "</td><td>" . $row['Admin_id'] . "</td></tr>";
        }
        $allStudents .= "</table>";
    } else {
        $allStudents = "No student records found.";
    }
}
?>

<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Manage Students</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            background-color: #f4f4f4;
            margin: 0;
            padding: 0;
            height: 220vh;
        }
        .container {
            width: 100%;
            max-width: 1200px;
            margin: auto;
            padding: 20px;
            background: #fff;
            box-shadow: 0px 4px 6px rgba(0, 0, 0, 0.1);
            border-radius: 8px;
        }
        h1 {
            text-align: center;
        }
        .form-container {
            margin: 20px 0;
        }
        .form-container form {
            display: flex;
            flex-wrap: wrap;
            gap: 20px;
        }
        .form-container input, .form-container select {
            padding: 10px;
            width: calc(50% - 10px);
            margin-bottom: 10px;
        }
        .form-container button {
            padding: 10px 20px;
            background: #007bff;
            color: white;
            border: none;
            border-radius: 4px;
            cursor: pointer;
        }
        .form-container button:hover {
            background: #0056b3;
        }
        table {
            width: 100%;
            border-collapse: collapse;
            margin: 20px 0;
        }
        table th, table td {
            border: 1px solid #ddd;
            padding: 10px;
            text-align: left;
        }
        table th {
            background: #007bff;
            color: white;
        }
        .message {
            margin: 10px 0;
            padding: 10px;
            background: #f8d7da;
            color: #842029;
            border-radius: 4px;
        }
        .back-button {
            display: inline-block;
            margin-top: 20px;
            padding: 10px 20px;
            background: #007bff;
            color: white;
            text-decoration: none;
            border-radius: 4px;
        }
        .back-button:hover {
            background: #0056b3;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>Manage Students</h1>

        <div class="message"><?php echo $message; ?></div>

        <!-- Register Student -->
        <div class="form-container">
            <h2>Register New Student</h2>
            <form method="POST" action="">
                <input type="text" name="student_id" placeholder="Student ID" required>
                <input type="text" name="name" placeholder="Student Name" required>
                <input type="text" name="department" placeholder="Department" required>
                <select name="gender" required>
                    <option value="">Select Gender</option>
                    <option value="Male">Male</option>
                    <option value="Female">Female</option>
                </select>
                <input type="date" name="dob" placeholder="Date of Birth" required>
                <input type="text" name="admin_id" placeholder="Admin ID" required>
                <button type="submit" name="register_student">Register</button>
            </form>
        </div>

        <!-- Search Student -->
        <div class="form-container">
            <h2>Search Student</h2>
            <form method="GET" action="">
                <input type="text" name="student_id" placeholder="Student ID" required>
                <button type="submit" name="search_student">Search</button>
            </form>
        </div>

        <!-- Update Student -->
        <div class="form-container">
            <h2>Update Student Record</h2>
            <form method="POST" action="">
                <input type="text" name="student_id" placeholder="Student ID" required>
                <input type="text" name="name" placeholder="Updated Name" required>
                <input type="text" name="department" placeholder="Updated Department" required>
                <select name="gender" required>
                    <option value="">Select Gender</option>
                    <option value="Male">Male</option>
                    <option value="Female">Female</option>
                </select>
                <input type="date" name="dob" placeholder="Updated Date of Birth" required>
                <button type="submit" name="update_student">Update</button>
            </form>
        </div>

        <!-- View All Students -->
        <div class="form-container">
            <h2>View All Students</h2>
            <form method="GET" action="">
                <button type="submit" name="view_all_students">View All Students</button>
            </form>
            <?php echo $allStudents; ?>
        </div>

        <a href="allnew.php" class="back-button">Back to Dashboard</a>
    </div>
</body>
</html>
