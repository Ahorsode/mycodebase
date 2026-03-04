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
$allStaff = "";

// Register a new staff
if ($_SERVER["REQUEST_METHOD"] == "POST" && isset($_POST['register_staff'])) {
    $staff_id = $_POST['staff_id'];
    $name = $_POST['name'];
    $Email = $_POST['Email'];
    $Subject = $_POST['Subject'];
    $AdminID = $_POST['AdminID']; // Admin inputs Admin ID

    // Check if staff ID is unique
    $check_sql = "SELECT * FROM staff WHERE lecturer_id = '$staff_id'";
    $check_result = $conn->query($check_sql);

    if ($check_result->num_rows > 0) {
        $message = "Staff ID already exists. Please choose a unique ID.";
    } else {
        $sql = "INSERT INTO staff (lecturer_id, Name, Email, Subject, AdminID) VALUES ('$staff_id', '$name', '$Email', '$Subject', '$AdminID')";
        if ($conn->query($sql) === TRUE) {
            $message = "Staff registered successfully!";
        } else {
            $message = "Error: " . $conn->error;
        }
    }
}

// Search for a staff member
if ($_SERVER["REQUEST_METHOD"] == "GET" && isset($_GET['search_staff'])) {
    $staff_id = $_GET['staff_id'];
    $sql = "SELECT * FROM staff WHERE lecturer_id = '$staff_id'";
    $result = $conn->query($sql);

    if ($result->num_rows > 0) {
        $staff = $result->fetch_assoc();
        $message = "Name: " . $staff['name'] . "<br>Email: " . $staff['Email'] . "<br>Subject: " . $staff['Subject'] . "<br>Admin ID: " . $staff['AdminID'];
    } else {
        $message = "No staff found with ID: $staff_id";
    }
}

// Update an existing staff record
if ($_SERVER["REQUEST_METHOD"] == "POST" && isset($_POST['update_staff'])) {
    $staff_id = $_POST['staff_id'];
    $name = $_POST['name'];
    $Email = $_POST['Email'];
    $Subject = $_POST['Subject'];

    $sql = "UPDATE staff SET name = '$name', Email = '$Email', Subject = '$Subject' WHERE lecturer_id = '$staff_id'";
    if ($conn->query($sql) === TRUE) {
        $message = "Staff updated successfully!";
    } else {
        $message = "Error: " . $conn->error;
    }
}

// View all staff
if ($_SERVER["REQUEST_METHOD"] == "GET" && isset($_GET['view_all_staff'])) {
    $sql = "SELECT * FROM staff";
    $result = $conn->query($sql);

    if ($result->num_rows > 0) {
        $allStaff = "<table><tr><th>ID</th><th>Name</th><th>Email</th><th>Subject</th><th>Admin ID</th></tr>";
        while ($row = $result->fetch_assoc()) {
            $allStaff .= "<tr><td>" . $row['lecturer_id'] . "</td><td>" . $row['Name'] . "</td><td>" . $row['Email'] . "</td><td>" . $row['Subject'] . "</td><td>" . $row['AdminID'] . "</td></tr>";
        }
        $allStaff .= "</table>";
    } else {
        $allStaff = "No staff records found.";
    }
}
?>

<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Manage Staff</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            background-color: #f4f4f4;
            margin: 0;
            padding: 0;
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
        <h1>Manage Staff</h1>

        <div class="message"><?php echo $message; ?></div>

        <!-- Register Staff -->
        <div class="form-container">
            <h2>Register New Staff</h2>
            <form method="POST" action="">
                <input type="text" name="staff_id" placeholder="Staff ID" required>
                <input type="text" name="name" placeholder="Staff Name" required>
                <input type="Email" name="Email" placeholder="Staff Email" required>
                <input type="text" name="Subject" placeholder="Subject" required>
                <input type="text" name="AdminID" placeholder="Admin ID" required>
                <button type="submit" name="register_staff">Register</button>
            </form>
        </div>

        <!-- Search Staff -->
        <div class="form-container">
            <h2>Search Staff</h2>
            <form method="GET" action="">
                <input type="text" name="staff_id" placeholder="Staff ID" required>
                <button type="submit" name="search_staff">Search</button>
            </form>
        </div>

        <!-- Update Staff -->
        <div class="form-container">
            <h2>Update Staff Record</h2>
            <form method="POST" action="">
                <input type="text" name="staff_id" placeholder="Staff ID" required>
                <input type="text" name="name" placeholder="Updated Name" required>
                <input type="Email" name="Email" placeholder="Updated Email" required>
                <input type="text" name="Subject" placeholder="Updated Subject" required>
                <button type="submit" name="update_staff">Update</button>
            </form>
        </div>

        <!-- View All Staff -->
        <div class="form-container">
            <h2>View All Staff</h2>
            <form method="GET" action="">
                <button type="submit" name="view_all_staff">View All Staff</button>
            </form>
            <?php echo $allStaff; ?>
        </div>

        <a href="allnew.php" class="back-button">Back to Dashboard</a>

        <br>
        <br>
        <br>

        <h4>@Group 2 Schoool management system </h4>
    </div>
</body>
</html>





















