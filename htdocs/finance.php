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
$allTransactions = '';

// Handle finance transaction registration
if ($_SERVER["REQUEST_METHOD"] == "POST" && isset($_POST['register_transaction'])) {
    $transactionID = $_POST['transaction_id'];
    $studentID = $_POST['student_id'];
    $studentName = $_POST['student_name'];
    $type = $_POST['type'];
    $amount = $_POST['amount'];

    // Check if the transaction ID already exists
    $checkSql = "SELECT * FROM finance WHERE transaction_id='$transactionID'";
    $result = $conn->query($checkSql);

    if ($result->num_rows > 0) {
        $message = "Transaction ID already exists!";
    } else {
        // Insert new transaction
        $sql = "INSERT INTO finance (transaction_id, student_id, student_name, type, amount) 
                VALUES ('$transactionID', '$studentID', '$studentName', '$type', '$amount')";
        if ($conn->query($sql) === TRUE) {
            $message = "New transaction registered successfully!";
        } else {
            $message = "Error: " . $sql . "<br>" . $conn->error;
        }
    }
}

// Handle finance transaction update
if ($_SERVER["REQUEST_METHOD"] == "POST" && isset($_POST['update_transaction'])) {
    $transactionID = $_POST['transaction_id'];
    $studentID = $_POST['student_id'];
    $studentName = $_POST['student_name'];
    $type = $_POST['type'];
    $amount = $_POST['amount'];

    // Update transaction details
    $sql = "UPDATE finance SET student_id='$studentID', student_name='$studentName', type='$type', amount='$amount' WHERE transaction_id='$transactionID'";
    if ($conn->query($sql) === TRUE) {
        $message = "Transaction updated successfully!";
    } else {
        $message = "Error updating transaction: " . $conn->error;
    }
}

// Handle finance transaction search
if ($_SERVER["REQUEST_METHOD"] == "GET" && isset($_GET['search_transaction'])) {
    $transactionID = $_GET['transaction_id'];

    // Retrieve transaction details
    $sql = "SELECT * FROM finance WHERE transaction_id='$transactionID'";
    $result = $conn->query($sql);

    if ($result->num_rows > 0) {
        $transaction = $result->fetch_assoc();
        $message = "Transaction ID: " . $transaction['transaction_id'] . "<br>Student ID: " . $transaction['student_id'] . 
                   "<br>Student Name: " . $transaction['student_name'] . "<br>Type: " . $transaction['type'] . 
                   "<br>Amount: " . $transaction['amount'];
    } else {
        $message = "No transaction found with ID: $transactionID";
    }
}

// Handle viewing all transactions
if ($_SERVER["REQUEST_METHOD"] == "GET" && isset($_GET['view_all_transactions'])) {
    $sql = "SELECT * FROM finance";
    $result = $conn->query($sql);

    if ($result->num_rows > 0) {
        $allTransactions = "<table><tr><th>Transaction ID</th><th>Student ID</th><th>Student Name</th><th>Type</th><th>Amount</th></tr>";
        while ($row = $result->fetch_assoc()) {
            $allTransactions .= "<tr><td>" . $row['transaction_id'] . "</td><td>" . $row['student_id'] . "</td><td>" . $row['student_name'] . 
                                "</td><td>" . $row['type'] . "</td><td>" . $row['amount'] . "</td></tr>";
        }
        $allTransactions .= "</table>";
    } else {
        $allTransactions = "No transactions found.";
    }
}
?>

<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Manage Finance</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            background-color: #f0f0f0;
            margin: 0;
            padding: 0;
            display: flex;
            justify-content: center;
            align-items: center;
            height: 220vh;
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

        <h1>Manage Finance</h1>

        <a href="allnew.php" class="nav-link">Back to Admin Dashboard</a>

        <?php if ($message): ?>
            <div class="message"><?php echo $message; ?></div>
        <?php endif; ?>
       
        
        <div class="form-container">
            <h2>Register New Transaction</h2>
            <form method="POST" action="">
                <input type="text" name="transaction_id" placeholder="Transaction ID" required>
                <input type="text" name="student_id" placeholder="Student ID" required>
                <input type="text" name="student_name" placeholder="Student Name" required>
                <input type="text" name="type" placeholder="Transaction Type (e.g., Tuition, Library)" required>
                <input type="text" name="amount" placeholder="Amount" required>
                <button type="submit" name="register_transaction">Make Payment</button>
            </form>
        </div>

        <div class="form-container">
            <h2>Search Transaction</h2>
            <form method="GET" action="">
                <input type="text" name="transaction_id" placeholder="Transaction ID" required>
                <button type="submit" name="search_transaction">Search</button>
            </form>
        </div>

        <div class="form-container">
            <h2>Update Transaction</h2>
            <form method="POST" action="">
                <input type="text" name="transaction_id" placeholder="Transaction ID" required>
                <input type="text" name="student_id" placeholder="New Student ID" required>
                <input type="text" name="student_name" placeholder="New Student Name" required>
                <input type="text" name="type" placeholder="New Transaction Type" required>
                <input type="text" name="amount" placeholder="New Amount" required>
                <button type="submit" name="update_transaction">Update</button>
            </form>
        </div>

        <div class="form-container">
            <h2>View All Transactions</h2>
            <form method="GET" action="">
                <button type="submit" name="view_all_transactions">View All</button>
            </form>
            <?php if ($allTransactions): ?>
                <?php echo $allTransactions; ?>
            <?php endif; ?>
        </div>
    </div>
</body>
</html>
