/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 * Click nbfs://nbhost/SystemFileSystem/Templates/Classes/Class.java to edit this template
 */
package com.todo;

import javax.swing.*;
import java.awt.*;
import java.sql.*;
import java.time.LocalDate;

public class GoalDialog extends JDialog {
    private JTextField titleField = new JTextField(20);
    private JTextArea descField = new JTextArea(3, 20);
    private JComboBox<String> statusBox = new JComboBox<>(new String[]{"NOT_STARTED", "PARTIALLY_DONE", "COMPLETED", "NOT_ACHIEVED"});
    private JTextArea commentField = new JTextArea(3, 20);
    private JButton saveButton = new JButton("Save");
    
    private int goalId = -1; // -1 means New Goal
    private String type;
    private LocalDate date;
    private boolean success = false;

    public GoalDialog(Frame parent, String type, LocalDate date, int idToEdit) {
        super(parent, "Manage Goal", true);
        this.type = type;
        this.date = date;
        this.goalId = idToEdit;

        setLayout(new GridLayout(6, 2, 10, 10));
        
        add(new JLabel("Goal Title:")); add(titleField);
        add(new JLabel("Description:")); add(new JScrollPane(descField));
        
        // If editing, show status and comments. If new, these are hidden/default.
        add(new JLabel("Status:")); add(statusBox);
        add(new JLabel("Comments:")); add(new JScrollPane(commentField));

        add(new JLabel("")); add(saveButton);

        if (goalId != -1) loadGoalData(); // If ID exists, load data from DB

        saveButton.addActionListener(e -> saveGoal());
        
        pack();
        setLocationRelativeTo(parent);
    }

    private void loadGoalData() {
        try (Connection conn = DBConnection.connect();
             PreparedStatement stmt = conn.prepareStatement("SELECT * FROM goals WHERE id = ?")) {
            stmt.setInt(1, goalId);
            ResultSet rs = stmt.executeQuery();
            if (rs.next()) {
                titleField.setText(rs.getString("title"));
                descField.setText(rs.getString("description"));
                statusBox.setSelectedItem(rs.getString("status"));
                commentField.setText(rs.getString("comments"));
            }
        } catch (SQLException e) { e.printStackTrace(); }
    }

    private void saveGoal() {
        String sql;
        if (goalId == -1) {
            sql = "INSERT INTO goals (title, description, goal_type, target_date, status, comments) VALUES (?, ?, ?, ?, ?, ?)";
        } else {
            sql = "UPDATE goals SET title=?, description=?, goal_type=?, target_date=?, status=?, comments=? WHERE id=?";
        }

        try (Connection conn = DBConnection.connect();
             PreparedStatement stmt = conn.prepareStatement(sql)) {
            
            stmt.setString(1, titleField.getText());
            stmt.setString(2, descField.getText());
            stmt.setString(3, type);
            stmt.setDate(4, Date.valueOf(date));
            stmt.setString(5, (String) statusBox.getSelectedItem());
            stmt.setString(6, commentField.getText());
            
            if (goalId != -1) stmt.setInt(7, goalId);

            stmt.executeUpdate();
            success = true;
            dispose();
        } catch (SQLException e) {
            JOptionPane.showMessageDialog(this, "Error saving: " + e.getMessage());
        }
    }
    
    public boolean isSuccess() { return success; }
}
