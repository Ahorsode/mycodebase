/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 * Click nbfs://nbhost/SystemFileSystem/Templates/Classes/Class.java to edit this template
 */
package com.todo;

import javax.swing.*;
import javax.swing.table.DefaultTableModel;
import java.awt.*;
import java.sql.*;
import java.time.DayOfWeek;
import java.time.LocalDate;
import java.time.temporal.TemporalAdjusters;

public class ToDoApp extends JFrame {

    public ToDoApp() {
        setTitle("Planner Pro - Java Ant");
        setSize(800, 600);
        setDefaultCloseOperation(EXIT_ON_CLOSE);
        setLocationRelativeTo(null);

        JTabbedPane tabs = new JTabbedPane();
        
        // Create the 3 interfaces (Requirement 1 & 5)
        tabs.addTab("Daily Goals", new ViewPanel("DAILY"));
        tabs.addTab("Weekly Goals", new ViewPanel("WEEKLY"));
        tabs.addTab("Monthly Goals", new ViewPanel("MONTHLY"));

        add(tabs);
    }

    public static void main(String[] args) {
        SwingUtilities.invokeLater(() -> new ToDoApp().setVisible(true));
    }

    // --- INNER CLASS: This is the reusable interface for Day/Week/Month ---
    class ViewPanel extends JPanel {
        private String viewType;
        private LocalDate currentDate; // Requirement 6: Tracks the date for this view
        
        private JLabel dateLabel = new JLabel();
        private JTable table;
        private DefaultTableModel model;

        public ViewPanel(String type) {
            this.viewType = type;
            this.currentDate = LocalDate.now(); // Start at real-time today

            setLayout(new BorderLayout());

            // 1. TOP BAR (Navigation)
            JPanel topPanel = new JPanel();
            JButton prevBtn = new JButton("<< Previous");
            JButton nextBtn = new JButton("Next >>");
            dateLabel.setFont(new Font("Arial", Font.BOLD, 16));
            
            topPanel.add(prevBtn);
            topPanel.add(dateLabel);
            topPanel.add(nextBtn);
            add(topPanel, BorderLayout.NORTH);

            // 2. CENTER (Table List)
            String[] cols = {"ID", "Title", "Status", "Comments"};
            model = new DefaultTableModel(cols, 0);
            table = new JTable(model);
            add(new JScrollPane(table), BorderLayout.CENTER);

            // 3. BOTTOM (CRUD Buttons)
            JPanel botPanel = new JPanel();
            JButton addBtn = new JButton("Add Goal");
            JButton editBtn = new JButton("Edit/Check Status");
            JButton delBtn = new JButton("Delete");
            
            botPanel.add(addBtn);
            botPanel.add(editBtn);
            botPanel.add(delBtn);
            add(botPanel, BorderLayout.SOUTH);

            // --- LISTENERS ---
            prevBtn.addActionListener(e -> changeDate(-1));
            nextBtn.addActionListener(e -> changeDate(1));
            
            addBtn.addActionListener(e -> openDialog(-1));
            
            editBtn.addActionListener(e -> {
                int row = table.getSelectedRow();
                if (row == -1) return;
                int id = Integer.parseInt(model.getValueAt(row, 0).toString());
                openDialog(id);
            });

            delBtn.addActionListener(e -> deleteGoal());

            // Initial Load
            updateLabel();
            loadData();
        }

        // Logic to jump days, weeks, or months (Requirement 6)
        private void changeDate(int amount) {
            if (viewType.equals("DAILY")) currentDate = currentDate.plusDays(amount);
            else if (viewType.equals("WEEKLY")) currentDate = currentDate.plusWeeks(amount);
            else if (viewType.equals("MONTHLY")) currentDate = currentDate.plusMonths(amount);
            updateLabel();
            loadData();
        }

        private void updateLabel() {
            if (viewType.equals("DAILY")) dateLabel.setText(currentDate.toString());
            else if (viewType.equals("WEEKLY")) {
                LocalDate start = currentDate.with(TemporalAdjusters.previousOrSame(DayOfWeek.MONDAY));
                LocalDate end = currentDate.with(TemporalAdjusters.nextOrSame(DayOfWeek.SUNDAY));
                dateLabel.setText("Week: " + start + " to " + end);
            }
            else dateLabel.setText(currentDate.getMonth() + " " + currentDate.getYear());
        }

        private void openDialog(int id) {
            // Determine the "target date" for the DB based on view type
            LocalDate target = currentDate;
            if(viewType.equals("WEEKLY")) target = currentDate.with(TemporalAdjusters.previousOrSame(DayOfWeek.MONDAY));
            if(viewType.equals("MONTHLY")) target = currentDate.withDayOfMonth(1);

            GoalDialog dialog = new GoalDialog((Frame) SwingUtilities.getWindowAncestor(this), viewType, target, id);
            dialog.setVisible(true);
            if (dialog.isSuccess()) loadData();
        }

        private void loadData() {
            model.setRowCount(0); // Clear table
            
            // Calculate date range for query
            LocalDate target = currentDate;
            if(viewType.equals("WEEKLY")) target = currentDate.with(TemporalAdjusters.previousOrSame(DayOfWeek.MONDAY));
            if(viewType.equals("MONTHLY")) target = currentDate.withDayOfMonth(1);

            String sql = "SELECT * FROM goals WHERE goal_type=? AND target_date=?";
            
            try (Connection conn = DBConnection.connect();
                 PreparedStatement stmt = conn.prepareStatement(sql)) {
                stmt.setString(1, viewType);
                stmt.setDate(2, Date.valueOf(target));
                
                ResultSet rs = stmt.executeQuery();
                while(rs.next()) {
                    model.addRow(new Object[]{
                        rs.getInt("id"),
                        rs.getString("title"),
                        rs.getString("status"),
                        rs.getString("comments")
                    });
                }
            } catch (Exception e) { e.printStackTrace(); }
        }

        private void deleteGoal() {
            int row = table.getSelectedRow();
            if (row == -1) {
                JOptionPane.showMessageDialog(this, "Select a goal to delete");
                return;
            }
            int id = Integer.parseInt(model.getValueAt(row, 0).toString());
            
            try (Connection conn = DBConnection.connect();
                 PreparedStatement stmt = conn.prepareStatement("DELETE FROM goals WHERE id=?")) {
                stmt.setInt(1, id);
                stmt.executeUpdate();
                loadData();
            } catch (SQLException e) { e.printStackTrace(); }
        }
    }
}