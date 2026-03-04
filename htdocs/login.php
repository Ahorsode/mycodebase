<?php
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

// Process login form submission
if ($_SERVER["REQUEST_METHOD"] == "POST") {
    $user = trim($_POST['username']);
    $id = trim($_POST['id']);
    $type = isset($_GET['type']) ? $_GET['type'] : '';

    // Validate input
    if (empty($user) || empty($id) || empty($type)) {
        echo "All fields are required.";
        exit();
    }

    // Determine the table and ID column based on user type
    $table = '';
    $idColumn = '';

    if ($type == 'student') {
        $table = 'students';
        $idColumn = 'student_id';
    } elseif ($type == 'admin') {
        $table = 'adminS';
        $idColumn = 'AdminID';
    } elseif ($type == 'staff') {
        $table = 'staff';
        $idColumn = 'lecturer_id';
    } else {
        echo "Invalid user type.";
        exit();
    }

    // Use prepared statement to query the database
    $sql = "SELECT * FROM $table WHERE Name = ? AND $idColumn = ?";
    $stmt = $conn->prepare($sql);
    $stmt->bind_param("ss", $user, $id);
    $stmt->execute();
    $result = $stmt->get_result();

    if ($result->num_rows > 0) {
        // User exists, set session variables
        $userData = $result->fetch_assoc();
        $_SESSION['username'] = $userData['name'];
        $_SESSION['user_id'] = $userData[$idColumn];
        $_SESSION['user_type'] = $type;

        // Redirect based on user type
        if ($type == 'admin') {
            header("Location: allnew.php");
            exit();
        } elseif ($type == 'student') {
            header("Location: newwstudent.php");
            exit();
        } elseif ($type == 'staff') {
            header("Location: staff_dashboard.php");
            exit();
        }
    } else {
        // User does not exist
        echo "Invalid username or ID.";
    }

    $stmt->close();
}

$conn->close();
?>
