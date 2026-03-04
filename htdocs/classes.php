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
$allClasses = '';

// Handle class registration
if ($_SERVER["REQUEST_METHOD"] == "POST" && isset($_POST['register_class'])) {
    $courseID = $_POST['course_id'];
    $courseName = $_POST['course_name'];
    $departmentCode = $_POST['department_code'];
    $dayTime = $_POST['day_time'];
    $lecturerID = $_POST['lecturer_id'];
    $roomNo = $_POST['room_no'];

    // Check if the course ID already exists
    $checkSql = "SELECT * FROM classes WHERE course_id='$courseID'";
    $result = $conn->query($checkSql);

    if ($result->num_rows > 0) {
        $message = "Course ID already exists!";
    } else {
        // Insert new class
        $sql = "INSERT INTO classes (course_id, course_name, department_code, day_time, lecturer_id, room_no) 
                VALUES ('$courseID', '$courseName', '$departmentCode', '$dayTime', '$lecturerID', '$roomNo')";
        if ($conn->query($sql) === TRUE) {
            $message = "New class registered successfully!";
        } else {
            $message = "Error: " . $sql . "<br>" . $conn->error;
        }
    }
}

// Handle class update
if ($_SERVER["REQUEST_METHOD"] == "POST" && isset($_POST['update_class'])) {
    $courseID = $_POST['course_id'];
    $courseName = $_POST['course_name'];
    $departmentCode = $_POST['department_code'];
    $dayTime = $_POST['day_time'];
    $lecturerID = $_POST['lecturer_id'];
    $roomNo = $_POST['room_no'];

    // Update class details
    $sql = "UPDATE classes SET course_name='$courseName', department_code='$departmentCode', day_time='$dayTime', 
            lecturer_id='$lecturerID', room_no='$roomNo' WHERE course_id='$courseID'";
    if ($conn->query($sql) === TRUE) {
        $message = "Class updated successfully!";
    } else {
        $message = "Error updating class: " . $conn->error;
    }
}

// Handle class search
if ($_SERVER["REQUEST_METHOD"] == "GET" && isset($_GET['search_class'])) {
    $courseID = $_GET['course_id'];

    // Retrieve class details
    $sql = "SELECT * FROM classes WHERE course_id='$courseID'";
    $result = $conn->query($sql);

    if ($result->num_rows > 0) {
        $class = $result->fetch_assoc();
        $message = "Course ID: " . $class['course_id'] . "<br>Course Name: " . $class['course_name'] . 
                   "<br>Department Code: " . $class['department_code'] . "<br>Day/Time: " . $class['day_time'] . 
                   "<br>Lecturer ID: " . $class['lecturer_id'] . "<br>Room No: " . $class['room_no'];
    } else {
        $message = "No class found with Course ID: $courseID";
    }
}

// Handle viewing all classes
if ($_SERVER["REQUEST_METHOD"] == "GET" && isset($_GET['view_all_classes'])) {
    $sql = "SELECT * FROM classes";
    $result = $conn->query($sql);

    if ($result->num_rows > 0) {
        $allClasses = "<table><tr><th>Course ID</th><th>Course Name</th><th>Department Code</th><th>Day/Time</th><th>Lecturer ID</th><th>Room No</th></tr>";
        while ($row = $result->fetch_assoc()) {
            $allClasses .= "<tr><td>" . $row['course_id'] . "</td><td>" . $row['course_name'] . "</td><td>" . $row['department_code'] . 
                           "</td><td>" . $row['day_time'] . "</td><td>" . $row['lecturer_id'] . "</td><td>" . $row['room_no'] . "</td></tr>";
        }
        $allClasses .= "</table>";
    } else {
        $allClasses = "No classes found.";
    }
}
?>

<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Manage Classes</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            background-color: #f0f0f0;
            margin: 0;
            padding: 20;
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
        <h1>Manage Classes</h1>

        <a href="allnew.php" class="nav-link">Back to Admin Dashboard</a>

        <?php if ($message): ?>
            <div class="message"><?php echo $message; ?></div>
        <?php endif; ?>

        <div class="form-container">
            <h2>Register New Class</h2>
            <form method="POST" action="">
                <input type="text" name="course_id" placeholder="Course ID" required>
                <input type="text" name="course_name" placeholder="Course Name" required>
                <input type="text" name="department_code" placeholder="Department Code" required>
                <input type="text" name="day_time" placeholder="Day/Time (e.g., Mon 10AM)" required>
                <input type="text" name="lecturer_id" placeholder="Lecturer ID" required>
                <input type="text" name="room_no" placeholder="Room Number" required>
                <button type="submit" name="register_class">Add Class</button>
            </form>
        </div>

        <div class="form-container">
            <h2>Search Class</h2>
            <form method="GET" action="">
                <input type="text" name="course_id" placeholder="Course ID" required>
                <button type="submit" name="search_class">Search</button>
            </form>
        </div>

        <div class="form-container">
            <h2>Update Class</h2>
            <form method="POST" action="">
                <input type="text" name="course_id" placeholder="Course ID" required>
                <input type="text" name="course_name" placeholder="New Course Name" required>
                <input type="text" name="department_code" placeholder="New Department Code" required>
                <input type="text" name="day_time" placeholder="New Day/Time" required>
                <input type="text" name="lecturer_id" placeholder="New Lecturer ID" required>
                <input type="text" name="room_no" placeholder="New Room Number" required>
                <button type="submit" name="update_class">Update</button>
            </form>
        </div>

        <div class="form-container">
            <h2>View All Classes</h2>
            <form method="GET" action="">
                <button type="submit" name="view_all_classes">View All</button>
            </form>
            <?php if ($allClasses): ?>
                <?php echo $allClasses; ?>
            <?php endif; ?>
        </div>
    </div>
</body>
</html>
