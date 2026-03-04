<!-- admin_dashboard.php -->
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Admin Dashboard</title>
    <style>
       /* body {
            font-family: Arial, sans-serif;
            margin: 0;
            padding: 0;
            background-color: #4694c2;
            align-items: center;
            height: 200vh;
        }
        .dashboard {
            width: 100%;
            max-width: 1200px;
            margin: auto;
            padding: 20px;
            background: #fff;
            box-shadow: 0px 4px 6px rgba(0, 0, 0, 0.1);
            border-radius: 8px;
            align-items: center;
        }*/

        body { font-family: Arial, sans-serif; background-color: #f0f0f0; display: flex; justify-content: center; align-items: center; height: 100vh; }
        .dashboard { background-color: #439fbd; padding: 50px; border-radius: 360px; box-shadow: 0 0 80px rgba(0,0,0,0.1); text-align: center; }
        .dashboard h1 {
            text-align: center;
            color: #333;
        }
        .options {
            display: flex;
            flex-wrap: wrap;
            justify-content: center;
            gap: 20px;
            margin-top: 30px;
        }
        .options a {
            display: block;
            text-decoration: none;
            color: #fff;
            background-color: #007bff;
            padding: 15px 25px;
            border-radius: 6px;
            font-weight: bold;
            text-align: center;
            min-width: 150px;
            transition: background 0.3s ease;
        }
        .options a:hover {
            background-color: #0056b3;
        }
    </style>
</head>
<body>
    <div class="dashboard">
        <h1>Admin Dashboard</h1>
        <div class="options">
            <a href="student.php">Manage Students</a>
            <a href="staff.php">Manage Staff</a>
            <a href="finance.php">Finance Records</a>
            <a href="department.php">Departments</a>
            <a href="classes.php">Classes</a>
            <a href="academic_record.php">Academic Records</a>
        </div>
        <br>
        <h4>@Group 2 Schoool management system </h4>

    </div>
    
</body>

</html>
