<?php
session_start();

if (!isset($_SESSION['username'])) {
    echo "Access denied.";
    exit();
}
?>

<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Admin Dashboard</title>
    <style>
        body { font-family: Arial, sans-serif; background-color: #f0f0f0; display: flex; justify-content: center; align-items: center; height: 100vh; }
        .dashboard { background-color: #fff; padding: 20px; border-radius: 8px; box-shadow: 0 0 10px rgba(0,0,0,0.1); text-align: center; }
        .options { display: flex; justify-content: space-around; margin-bottom: 20px; }
        .options a { text-decoration: none; color: white; background-color: #007BFF; padding: 10px 20px; border-radius: 5px; }
        .options a:hover { background-color: #0056b3; }
        .form-container { display: none; }
        .form-container.active { display: block; }
        .form-container form { display: flex; flex-direction: column; align-items: center; }
        .form-container input { margin-bottom: 10px; padding: 10px; width: 80%; max-width: 300px; }
        .form-container button { padding: 10px 20px; background-color: #007BFF; color: white; border: none; border-radius: 5px; cursor: pointer; }
    </style>
</head>
<body>
    <div class="dashboard">
        <h1>Admin Dashboard</h1>
        <div class="options">
            <a href="#register" onclick="showForm('register')">Register Student</a>
            <a href="#search" onclick="showForm('search')">Search Student</a>
        </div>
        <div id="register" class="form-container">
            <h2>Register New Student</h2>
            <form method="POST" action="register.php">
                <input type="text" id="studentName" name="studentName" placeholder="Enter student's name" required>
                <input type="text" id="studentID" name="studentID" placeholder="Enter student's ID" required>
                <button type="submit">Register</button>
            </form>
        </div>
        <div id="search" class="form-container">
            <h2>Search Student Details</h2>
            <form method="GET" action="search_student.php">
                <input type="text" id="searchID" name="studentID" placeholder="Enter student's ID" required>
                <button type="submit">Search</button>
            </form>
        </div>
    </div>

    <script>
        function showForm(formId) {
            document.querySelectorAll('.form-container').forEach(container => {
                container.classList.remove('active');
            });
            document.getElementById(formId).classList.add('active');
        }
    </script>
</body>
</html>
