///*
// * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
// * Click nbfs://nbhost/SystemFileSystem/Templates/Classes/Class.java to edit this template
// */
//package DBConnect; 
//
//import java.sql.Connection;
//import java.sql.DriverManager;
//import java.sql.ResultSet;
//import java.sql.Statement;
//import java.sql.PreparedStatement; // <--- NEW IMPORT NEEDED
//
///**
// *
// * @author ahors
// */
//public class java { 
//
//    public static void main(String[] args) {
//        // 1. DB Connection Setup
//        String url = "jdbc:mysql://localhost:3306/testdb"; 
//        String user = "root"; 
//        String password = ""; 
//
//        try {
//            // 2. Load the driver 
//            Class.forName("com.mysql.cj.jdbc.Driver");
//
//            // 3. Establish Connection
//            Connection connection = DriverManager.getConnection(url, user, password);
//            System.out.println("SUCCESS! Connected to the database.");
//
//            // ==========================================
//            // 4. WRITE DATA (INSERT)
//            // ==========================================
//            
//            // The '?' are placeholders. We fill them in the next lines.
//            String insertQuery = "INSERT INTO users (username, email) VALUES (?, ?)";
//            
//            PreparedStatement insertStmt = connection.prepareStatement(insertQuery);
//            
//            // Change these strings to add different people!
//            String nameToAdd = "Mike_Developer";
//            String emailToAdd = "mike@java.com";
//            
//            insertStmt.setString(1, nameToAdd);  // Fills the first ?
//            insertStmt.setString(2, emailToAdd); // Fills the second ?
//            
//            // executeUpdate() is used for INSERT, UPDATE, DELETE
//            int rowsAffected = insertStmt.executeUpdate(); 
//            
//            if(rowsAffected > 0){
//                System.out.println("Saved: A new user was added successfully!");
//            }
//
//            // ==========================================
//            // 5. READ DATA (SELECT)
//            // ==========================================
//            
//            Statement statement = connection.createStatement();
//            String sql = "SELECT * FROM users";
//            
//            // executeQuery() is used for SELECT (Reading)
//            ResultSet resultSet = statement.executeQuery(sql);
//
//            System.out.println("\n--- Updated User List ---");
//            while (resultSet.next()) {
//                int id = resultSet.getInt("id");
//                String name = resultSet.getString("username");
//                String email = resultSet.getString("email");
//
//                System.out.println("ID: " + id + " | User: " + name + " | Email: " + email);
//            }
//
//            // 6. Close connection
//            connection.close();
//
//        } catch (Exception e) {
//            e.printStackTrace();
//            System.out.println("ERROR: Could not connect to database.");
//        }
//    }
//}

package DBConnect;

import java.sql.Connection;
import java.sql.DriverManager;
import java.sql.PreparedStatement;
import java.sql.ResultSet;
import java.sql.SQLException;
import java.sql.Statement;

public class java {

    // Database credentials
    private static final String URL = "jdbc:mysql://localhost:3306/testdb";
    private static final String USER = "root";
    private static final String PASSWORD = "";

    public static void main(String[] args) {
        try {
            // 1. Connect once
            Connection conn = getConnection();
            System.out.println("--- Database Connected ---\n");

            // 2. SHOW ALL (Initial State)
            getAllUsers(conn);

            // 3. INSERT (Add a new user)
            insertUser(conn, "Alice_Wonder", "alice@wonderland.com");
            
            // 4. UPDATE (Change an existing user's email)
            // CHANGE THE ID '1' TO AN ID THAT ACTUALLY EXISTS IN YOUR DB
            updateUser(conn, 1, "new_email_for_john@test.com");

            // 5. DELETE (Remove a user)
            // CHANGE THE ID '2' TO AN ID YOU WANT TO REMOVE
            deleteUser(conn, 2);

            // 6. SHOW FINAL STATE
            System.out.println("\n--- Final Database State ---");
            getAllUsers(conn);

            // 7. Close the connection when done with everything
            conn.close();

        } catch (Exception e) {
            e.printStackTrace();
        }
    }

    // --- HELPER METHOD: GET CONNECTION ---
    public static Connection getConnection() throws SQLException, ClassNotFoundException {
        Class.forName("com.mysql.cj.jdbc.Driver");
        return DriverManager.getConnection(URL, USER, PASSWORD);
    }

    // --- READ (SELECT) ---
    public static void getAllUsers(Connection conn) throws SQLException {
        String sql = "SELECT * FROM users";
        Statement statement = conn.createStatement();
        ResultSet resultSet = statement.executeQuery(sql);

        System.out.println("Current Users List:");
        System.out.println("---------------------");
        while (resultSet.next()) {
            int id = resultSet.getInt("id");
            String name = resultSet.getString("username");
            String email = resultSet.getString("email");
            System.out.println("ID: " + id + " | " + name + " (" + email + ")");
        }
        System.out.println("---------------------\n");
    }

    // --- CREATE (INSERT) ---
    public static void insertUser(Connection conn, String name, String email) throws SQLException {
        String sql = "INSERT INTO users (username, email) VALUES (?, ?)";
        PreparedStatement pstmt = conn.prepareStatement(sql);
        pstmt.setString(1, name);
        pstmt.setString(2, email);
        
        int rows = pstmt.executeUpdate();
        if (rows > 0) {
            System.out.println(">> INSERT SUCCESS: Added user " + name);
        }
    }

    // --- UPDATE ---
    public static void updateUser(Connection conn, int id, String newEmail) throws SQLException {
        String sql = "UPDATE users SET email = ? WHERE id = ?";
        PreparedStatement pstmt = conn.prepareStatement(sql);
        pstmt.setString(1, newEmail);
        pstmt.setInt(2, id);

        int rows = pstmt.executeUpdate();
        if (rows > 0) {
            System.out.println(">> UPDATE SUCCESS: Updated email for ID " + id);
        } else {
            System.out.println(">> UPDATE FAILED: ID " + id + " not found.");
        }
    }

    // --- DELETE ---
    public static void deleteUser(Connection conn, int id) throws SQLException {
        String sql = "DELETE FROM users WHERE id = ?";
        PreparedStatement pstmt = conn.prepareStatement(sql);
        pstmt.setInt(1, id);

        int rows = pstmt.executeUpdate();
        if (rows > 0) {
            System.out.println(">> DELETE SUCCESS: Removed user with ID " + id);
        } else {
            System.out.println(">> DELETE FAILED: ID " + id + " not found.");
        }
    }
}