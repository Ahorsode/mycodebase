<?php
session_start();

$servername = "localhost";
$username = "root";
$password = "";
$dbname = "school_man";

// Create connection
$conn = new mysqli($servername, $username, $password, $dbname);

// Check connection
if ($conn->connect_error) {
    die("Connection failed: " . $conn->connect_error);
}

// Variables to store messages and counts
$studentDetails = '';
$allStudents = '';
$staffDetails = '';
$allStaff = '';
$studentCount = 0;
$staffCount = 0;

// Get the total number of students
$studentCountQuery = "SELECT COUNT(*) AS total_students FROM students";
$result = $conn->query($studentCountQuery);
if ($result && $row = $result->fetch_assoc()) {
    $studentCount = $row['total_students'];
}

// Get the total number of staff
$staffCountQuery = "SELECT COUNT(*) AS total_staff FROM staff";
$result = $conn->query($staffCountQuery);
if ($result && $row = $result->fetch_assoc()) {
    $staffCount = $row['total_staff'];
}

// Handle admin login
if ($_SERVER["REQUEST_METHOD"] == "POST" && isset($_POST['login'])) {
    $user = $_POST['username'];
    $id = $_POST['id'];

    $sql = "SELECT * FROM admins WHERE username='$user' AND user_id='$id'";
    $result = $conn->query($sql);

    if ($result->num_rows > 0) {
        $_SESSION['username'] = $user;
        $_SESSION['admin_id'] = $id; // Store admin ID for future use
        header("Location: " . $_SERVER['PHP_SELF']);
        exit();
    } else {
        echo "Invalid admin username or ID.";
    }
}

// Handle student registration
if ($_SERVER["REQUEST_METHOD"] == "POST" && isset($_POST['register_student'])) {
    $newStudentName = $_POST['studentName'];
    $newStudentID = $_POST['studentID'];
    $department = $_POST['department'];
    $gender = $_POST['gender'];
    $dob = $_POST['dob'];
    $adminID = $_SESSION['admin_id']; // Get admin ID from session

    $checkSql = "SELECT * FROM students WHERE id='$newStudentID'";
    $result = $conn->query($checkSql);

    if ($result->num_rows > 0) {
        $studentDetails = "Student with ID already exists!";
    } else {
        $sql = "INSERT INTO students (sname, id, department, gender, dob, admin_id) 
                VALUES ('$newStudentName', '$newStudentID', '$department', '$gender', '$dob', '$adminID')";
        if ($conn->query($sql) === TRUE) {
            $studentDetails = "New student registered successfully!";
        } else {
            $studentDetails = "Error: " . $sql . "<br>" . $conn->error;
        }
    }
}

// Handle adding new staff
if ($_SERVER["REQUEST_METHOD"] == "POST" && isset($_POST['add_staff'])) {
    $staffName = $_POST['staffName'];
    $staffID = $_POST['staffID'];
    $staffRole = $_POST['staffRole'];

    $checkSql = "SELECT * FROM staff WHERE staff_id='$staffID'";
    $result = $conn->query($checkSql);

    if ($result->num_rows > 0) {
        $staffDetails = "Staff with ID already exists!";
    } else {
        $sql = "INSERT INTO staff (name, staff_id, role) 
                VALUES ('$staffName', '$staffID', '$staffRole')";
        if ($conn->query($sql) === TRUE) {
            $staffDetails = "New staff added successfully!";
        } else {
            $staffDetails = "Error: " . $sql . "<br>" . $conn->error;
        }
    }
}

// Handle viewing all students
if ($_SERVER["REQUEST_METHOD"] == "GET" && isset($_GET['view_all_students'])) {
    $sql = "SELECT * FROM students";
    $result = $conn->query($sql);

    if ($result->num_rows > 0) {
        $allStudents = "<table><tr><th>Student Name</th><th>Student ID</th><th>Department</th><th>Gender</th><th>Date of Birth</th><th>Registered By (Admin ID)</th></tr>";
        while ($row = $result->fetch_assoc()) {
            $allStudents .= "<tr><td>" . $row['sname'] . "</td><td>" . $row['id'] . "</td><td>" . $row['department'] . "</td><td>" . $row['gender'] . "</td><td>" . $row['dob'] . "</td><td>" . $row['admin_id'] . "</td></tr>";
        }
        $allStudents .= "</table>";
    } else {
        $allStudents = "No students found.";
    }
}

// Handle viewing all staff
if ($_SERVER["REQUEST_METHOD"] == "GET" && isset($_GET['view_all_staff'])) {
    $sql = "SELECT * FROM staff";
    $result = $conn->query($sql);

    if ($result->num_rows > 0) {
        $allStaff = "<table><tr><th>Staff Name</th><th>Staff ID</th><th>Role</th></tr>";
        while ($row = $result->fetch_assoc()) {
            $allStaff .= "<tr><td>" . $row['name'] . "</td><td>" . $row['staff_id'] . "</td><td>" . $row['role'] . "</td></tr>";
        }
        $allStaff .= "</table>";
    } else {
        $allStaff = "No staff found.";
    }
}

// Handle logout
if (isset($_GET['logout'])) {
    session_destroy();
    header("Location: " . $_SERVER['PHP_SELF']);
    exit();
}
?>



<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>School Management System</title>
    <style>
        /* Add your styling here */
    </style>
</head>
<body>
    <!-- Top Buttons -->
    <div class="top-button">
        <button onclick="alert('Total Students: <?php echo $studentCount; ?>')">Total Students</button>
        <button onclick="alert('Total Staff: <?php echo $staffCount; ?>')">Total Staff</button>
    </div>

    <?php if (!isset($_SESSION['username'])): ?>
        <div class="dashboard">
            <h1>Admin Login</h1>
            <form method="POST">
                <input type="text" name="username" placeholder="Username" required>
                <input type="text" name="id" placeholder="Admin ID" required>
                <button type="submit" name="login">Login</button>
            </form>
        </div>
    <?php else: ?>
        <div class="dashboard">
            <h1>Welcome, <?php echo htmlspecialchars($_SESSION['username']); ?></h1>
            <div class="options">
                <a href="?view_all_students=true">View All Students</a> |
                <a href="?view_all_staff=true">View All Staff</a> |
                <a href="?logout=true">Logout</a>
            </div>

            <!-- Student Registration Form -->
            <h2>Register Student</h2>
            <form method="POST">
                <input type="text" name="studentName" placeholder="Student Name" required>
                <input type="text" name="studentID" placeholder="Student ID" required>
                <input type="text" name="department" placeholder="Department" required>
                <select name="gender" required>
                    <option value="" disabled selected>Gender</option>
                    <option value="Male">Male</option>
                    <option value="Female">Female</option>
                </select>
                <input type="date" name="dob" placeholder="Date of Birth" required>
                <button type="submit" name="register_student">Register</button>
            </form>
            <h2><?php echo $studentDetails; ?></h2>

            <!-- Staff Registration Form -->
            <h2>Add Staff</h2>
            <form method="POST">
                <input type="text" name="staffName" placeholder="Staff Name" required>
                <input type="text" name="staffID" placeholder="Staff ID" required>
                <input type="text" name="staffRole" placeholder="Role" required>
                <button type="submit" name="add_staff">Add Staff</button>
            </form>
            <h2><?php echo $staffDetails; ?></h2>

            <!-- Tables -->
            <div><?php echo $allStudents; ?></div>
            <div><?php echo $allStaff; ?></div>
        </div>
    <?php endif; ?>
</body>
</html>

