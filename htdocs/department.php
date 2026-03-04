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
$allDepartments = "";

// Register a new departments
if ($_SERVER["REQUEST_METHOD"] == "POST" && isset($_POST['register_department'])) {
    $DepartmentCode = $_POST['DepartmentCode'];
    $Departmentname = $_POST['Departmentname'];
    $HOD = $_POST['HOD'];
    $Programs = $_POST['Programs'];

    // Check if departments code is unique
    $check_sql = "SELECT * FROM departments WHERE DepartmentCode = '$DepartmentCode'";
    $check_result = $conn->query($check_sql);

    if ($check_result->num_rows > 0) {
        $message = "Department code already exists. Please choose a unique code.";
    } else {
        $sql = "INSERT INTO departments (DepartmentCode, Departmentname, HOD, Programs) 
                VALUES ('$DepartmentCode', '$Departmentname', '$HOD', '$Programs')";
        if ($conn->query($sql) === TRUE) {
            $message = "Department registered successfully!";
        } else {
            $message = "Error: " . $conn->error;
        }
    }
}

// Search for a departments
if ($_SERVER["REQUEST_METHOD"] == "GET" && isset($_GET['search_department'])) {
    $DepartmentCode = $_GET['DepartmentCode'];
    $sql = "SELECT * FROM departments WHERE DepartmentCode = '$DepartmentCode'";
    $result = $conn->query($sql);

    if ($result->num_rows > 0) {
        $departments = $result->fetch_assoc();
        $message = "Department Name: " . $departments['Departmentname'] . "<br>HOD: " . $departments['HOD'] . "<br>Programs: " . $departments['Programs'];
    } else {
        $message = "No departments found with code: $DepartmentCode";
    }
}

// Update an existing departments record
if ($_SERVER["REQUEST_METHOD"] == "POST" && isset($_POST['update_department'])) {
    $DepartmentCode = $_POST['DepartmentCode'];
    $Departmentname = $_POST['Departmentname'];
    $HOD = $_POST['HOD'];
    $Programs = $_POST['Programs'];

    $sql = "UPDATE departments 
            SET Departmentname = '$Departmentname', HOD = '$HOD', Programs = '$Programs' 
            WHERE DepartmentCode = '$DepartmentCode'";
    if ($conn->query($sql) === TRUE) {
        $message = "Department updated successfully!";
    } else {
        $message = "Error: " . $conn->error;
    }
}

// View all departments
if ($_SERVER["REQUEST_METHOD"] == "GET" && isset($_GET['view_all_departments'])) {
    $sql = "SELECT * FROM departments";
    $result = $conn->query($sql);

    if ($result->num_rows > 0) {
        $allDepartments = "<table><tr><th>Code</th><th>Name</th><th>HOD</th><th>Programs</th></tr>";
        while ($row = $result->fetch_assoc()) {
            $allDepartments .= "<tr><td>" . $row['DepartmentCode'] . "</td><td>" . $row['Departmentname'] . "</td><td>" . $row['HOD'] . "</td><td>" . $row['Programs'] . "</td></tr>";
        }
        $allDepartments .= "</table>";
    } else {
        $allDepartments = "No departments records found.";
    }
}
?>

<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Manage Departments</title>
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
            padding:
            10px;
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
        <h1>Manage Departments</h1>

        <a href="allnew.php" class="nav-link">Back to Admin Dashboard</a>

        <?php if ($message): ?>
            <div class="message"><?php echo $message; ?></div>
        <?php endif; ?>

        <div class="form-container">
            <h2>Register New Department</h2>
            <form metHOD="POST" action="">
                <input type="text" name="DepartmentCode" placeholder="Department Code" required>
                <input type="text" name="Departmentname" placeholder="Department Name" required>
                <input type="text" name="HOD" placeholder="Head of Department (HOD)" required>
                <input type="text" name="Programs" placeholder="Programs" required>
                <button type="submit" name="register_department">Register</button>
            </form>
        </div>

        <div class="form-container">
            <h2>Search Department</h2>
            <form metHOD="GET" action="">
                <input type="text" name="DepartmentCode" placeholder="Department Code" required>
                <button type="submit" name="search_department">Search</button>
            </form>
        </div>

        <div class="form-container">
            <h2>Update Department</h2>
            <form metHOD="POST" action="">
                <input type="text" name="DepartmentCode" placeholder="Department Code" required>
                <input type="text" name="Departmentname" placeholder="New Department Name" required>
                <input type="text" name="HOD" placeholder="New HOD" required>
                <input type="text" name="Programs" placeholder="New Programs" required>
                <button type="submit" name="update_department">Update</button>
            </form>
        </div>

        <div class="form-container">
            <h2>View All Departments</h2>
            <form metHOD="GET" action="">
                <button type="submit" name="view_all_departments">View All</button>
            </form>
            <?php if ($allDepartments): ?>
                <?php echo $allDepartments; ?>
            <?php endif; ?>
        </div>

        <a href="allnew.php" class="back-button">Back to Dashboard</a>
    </div>
</body>
</html>
