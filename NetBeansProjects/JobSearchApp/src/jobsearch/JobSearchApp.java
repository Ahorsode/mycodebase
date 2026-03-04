package jobsearch;

import javax.swing.*;
import javax.swing.border.EmptyBorder;
import javax.swing.border.TitledBorder;
import java.awt.*;
import java.sql.*;
import java.util.ArrayList;

public class JobSearchApp extends JFrame {

    // --- Updated Modern Design System (High Contrast) ---
    // Darker Primary Blue for better white-text contrast
    public static final Color PRIMARY_COLOR = new Color(29, 78, 216); 
    public static final Color BG_COLOR = new Color(248, 250, 252);
    // Darker Black for main headers
    public static final Color TEXT_DARK = new Color(15, 23, 42);   
    // Significantly Darker Gray for secondary text (Company, Location)
    public static final Color TEXT_LIGHT = new Color(71, 85, 105); 
    // Darker Border color for visibility
    public static final Color BORDER_COLOR = new Color(148, 163, 184); 
    
    public static final Color WHITE = Color.WHITE;
    public static final Font FONT_HEADER = new Font("Segoe UI", Font.BOLD, 24);
    public static final Font FONT_BODY = new Font("Segoe UI", Font.PLAIN, 14);
    public static final Font FONT_SMALL = new Font("Segoe UI", Font.PLAIN, 13);

    // App State
    private CardLayout cardLayout = new CardLayout();
    private JPanel mainPanel = new JPanel(cardLayout);
    private User currentUser;

    public JobSearchApp() {
        setTitle("JobFinder - Java Edition");
        setSize(1000, 750); // Slightly taller
        setDefaultCloseOperation(JFrame.EXIT_ON_CLOSE);
        setLocationRelativeTo(null);

        // Initialize Panels
        mainPanel.add(createLoginPanel(), "LOGIN");
        mainPanel.add(createRegisterPanel(), "REGISTER");
        
        add(mainPanel);
        cardLayout.show(mainPanel, "LOGIN");
    }

    // --- UI HELPER METHODS ---
    
    private JButton createStyledButton(String text, boolean isPrimary) {
        JButton btn = new JButton(text);
        btn.setFont(new Font("Segoe UI", Font.BOLD, 14));
        btn.setFocusPainted(false);
        btn.setBorder(new EmptyBorder(10, 20, 10, 20));
        btn.setCursor(new Cursor(Cursor.HAND_CURSOR));
        
        if (isPrimary) {
            btn.setBackground(PRIMARY_COLOR);
            btn.setForeground(WHITE);
        } else {
            btn.setBackground(WHITE);
            btn.setForeground(TEXT_DARK);
            btn.setBorder(BorderFactory.createLineBorder(BORDER_COLOR));
        }
        return btn;
    }

    private JTextField createStyledField() {
        JTextField field = new JTextField();
        field.setFont(FONT_BODY);
        field.setForeground(TEXT_DARK);
        field.setCaretColor(TEXT_DARK);
        field.setBorder(BorderFactory.createCompoundBorder(
            BorderFactory.createLineBorder(BORDER_COLOR), 
            new EmptyBorder(8, 10, 8, 10)
        ));
        return field;
    }
    
    // Helper to create a titled border with visible text color
    private TitledBorder createVisibleTitledBorder(String title) {
        TitledBorder border = BorderFactory.createTitledBorder(
            BorderFactory.createLineBorder(BORDER_COLOR), title
        );
        border.setTitleColor(TEXT_DARK); // Force title to be dark/visible
        border.setTitleFont(new Font("Segoe UI", Font.BOLD, 12));
        return border;
    }

    // --- PANELS ---

    private JPanel createLoginPanel() {
        JPanel panel = new JPanel(new GridBagLayout());
        panel.setBackground(BG_COLOR);
        GridBagConstraints gbc = new GridBagConstraints();
        gbc.insets = new Insets(10, 10, 10, 10);
        gbc.fill = GridBagConstraints.HORIZONTAL;

        JLabel title = new JLabel("Login to JobFinder");
        title.setFont(FONT_HEADER);
        title.setForeground(PRIMARY_COLOR);

        JTextField userField = createStyledField();
        JPasswordField passField = new JPasswordField();
        passField.setBorder(userField.getBorder());
        passField.setForeground(TEXT_DARK);

        JButton loginBtn = createStyledButton("Login", true);
        JButton regBtn = createStyledButton("Create Account", false);

        loginBtn.addActionListener(e -> {
            String user = userField.getText();
            String pass = new String(passField.getPassword());
            User u = DBConnection.login(user, pass);
            
            if (u == null) {
                JOptionPane.showMessageDialog(this, "Login failed. Please check your credentials.");
            } else {
                currentUser = u;
                loadDashboard();
            }
        });

        regBtn.addActionListener(e -> cardLayout.show(mainPanel, "REGISTER"));

        // Helper label for clarity
        JLabel userLbl = new JLabel("Username:"); userLbl.setForeground(TEXT_DARK);
        JLabel passLbl = new JLabel("Password:"); passLbl.setForeground(TEXT_DARK);

        gbc.gridx=0; gbc.gridy=0; panel.add(title, gbc);
        gbc.gridy++; panel.add(userLbl, gbc);
        gbc.gridy++; panel.add(userField, gbc);
        gbc.gridy++; panel.add(passLbl, gbc);
        gbc.gridy++; panel.add(passField, gbc);
        gbc.gridy++; panel.add(loginBtn, gbc);
        gbc.gridy++; panel.add(regBtn, gbc);

        return panel;
    }

    private JPanel createRegisterPanel() {
        JPanel panel = new JPanel(new GridBagLayout());
        panel.setBackground(BG_COLOR);
        GridBagConstraints gbc = new GridBagConstraints();
        gbc.insets = new Insets(10, 10, 10, 10);
        gbc.fill = GridBagConstraints.HORIZONTAL;

        JLabel title = new JLabel("Create Account");
        title.setFont(FONT_HEADER);
        title.setForeground(PRIMARY_COLOR);

        JTextField userField = createStyledField();
        JPasswordField passField = new JPasswordField();
        passField.setBorder(userField.getBorder());
        passField.setForeground(TEXT_DARK);
        
        String[] roles = {"jobseeker", "employer"};
        JComboBox<String> roleBox = new JComboBox<>(roles);
        roleBox.setBackground(WHITE);
        roleBox.setForeground(TEXT_DARK);
        
        JButton submitBtn = createStyledButton("Register", true);
        JButton backBtn = createStyledButton("Back to Login", false);

        submitBtn.addActionListener(e -> {
            try (Connection conn = DBConnection.connect()) {
                String sql = "INSERT INTO users (username, password, role) VALUES (?, ?, ?)";
                PreparedStatement pstmt = conn.prepareStatement(sql);
                pstmt.setString(1, userField.getText());
                // In production: use DBConnection.hashPassword() here
                pstmt.setString(2, new String(passField.getPassword())); 
                pstmt.setString(3, (String) roleBox.getSelectedItem());
                pstmt.executeUpdate();
                JOptionPane.showMessageDialog(this, "Registration Successful!");
                cardLayout.show(mainPanel, "LOGIN");
            } catch (Exception ex) {
                JOptionPane.showMessageDialog(this, "Error: " + ex.getMessage());
            }
        });

        backBtn.addActionListener(e -> cardLayout.show(mainPanel, "LOGIN"));
        
        JLabel userLbl = new JLabel("Username:"); userLbl.setForeground(TEXT_DARK);
        JLabel passLbl = new JLabel("Password:"); passLbl.setForeground(TEXT_DARK);
        JLabel roleLbl = new JLabel("Role:"); roleLbl.setForeground(TEXT_DARK);

        gbc.gridx=0; gbc.gridy=0; panel.add(title, gbc);
        gbc.gridy++; panel.add(userLbl, gbc);
        gbc.gridy++; panel.add(userField, gbc);
        gbc.gridy++; panel.add(passLbl, gbc);
        gbc.gridy++; panel.add(passField, gbc);
        gbc.gridy++; panel.add(roleLbl, gbc);
        gbc.gridy++; panel.add(roleBox, gbc);
        gbc.gridy++; panel.add(submitBtn, gbc);
        gbc.gridy++; panel.add(backBtn, gbc);

        return panel;
    }

    private void loadDashboard() {
        if (currentUser.role.equals("employer")) {
            mainPanel.add(createEmployerDashboard(), "DASHBOARD");
        } else {
            mainPanel.add(createJobSeekerDashboard(), "DASHBOARD");
        }
        cardLayout.show(mainPanel, "DASHBOARD");
    }

    // --- EMPLOYER VIEWS ---

    private JPanel createEmployerDashboard() {
        JPanel panel = new JPanel(new BorderLayout());
        panel.setBackground(BG_COLOR);

        // Header
        JPanel header = createHeaderPanel("Employer Dashboard");
        panel.add(header, BorderLayout.NORTH);

        // Content
        JPanel content = new JPanel(new BorderLayout());
        content.setBackground(BG_COLOR);
        content.setBorder(new EmptyBorder(20, 20, 20, 20));

        // Add Job Form
        JPanel addJobPanel = new JPanel(new GridLayout(5, 1, 10, 10));
        addJobPanel.setBorder(createVisibleTitledBorder("Post a New Job"));
        addJobPanel.setBackground(WHITE);
        
        JTextField titleF = createStyledField(); 
        titleF.setBorder(createVisibleTitledBorder("Title"));
        
        JTextField compF = createStyledField(); 
        compF.setBorder(createVisibleTitledBorder("Company"));
        
        JTextField locF = createStyledField(); 
        locF.setBorder(createVisibleTitledBorder("Location"));
        
        JTextArea descF = new JTextArea(3, 20); 
        descF.setBorder(createVisibleTitledBorder("Description"));
        descF.setFont(FONT_BODY);
        descF.setForeground(TEXT_DARK);
        
        JButton postBtn = createStyledButton("Post Job", true);

        addJobPanel.add(titleF); addJobPanel.add(compF); addJobPanel.add(locF); addJobPanel.add(new JScrollPane(descF)); addJobPanel.add(postBtn);

        postBtn.addActionListener(e -> {
            try (Connection conn = DBConnection.connect()) {
                String sql = "INSERT INTO jobs (title, company, location, description, employer_id) VALUES (?, ?, ?, ?, ?)";
                PreparedStatement pstmt = conn.prepareStatement(sql);
                pstmt.setString(1, titleF.getText());
                pstmt.setString(2, compF.getText());
                pstmt.setString(3, locF.getText());
                pstmt.setString(4, descF.getText());
                pstmt.setInt(5, currentUser.id);
                pstmt.executeUpdate();
                JOptionPane.showMessageDialog(this, "Job Posted!");
                loadDashboard(); // Refresh
            } catch (SQLException ex) {
                ex.printStackTrace();
            }
        });

        // Job List (Center)
        JPanel jobList = new JPanel();
        jobList.setLayout(new BoxLayout(jobList, BoxLayout.Y_AXIS));
        jobList.setBackground(BG_COLOR);

        try (Connection conn = DBConnection.connect()) {
            String sql = "SELECT j.*, COUNT(a.id) as app_count FROM jobs j LEFT JOIN applications a ON j.id = a.job_id WHERE j.employer_id = ? GROUP BY j.id";
            PreparedStatement pstmt = conn.prepareStatement(sql);
            pstmt.setInt(1, currentUser.id);
            ResultSet rs = pstmt.executeQuery();

            while (rs.next()) {
                Job job = new Job(rs.getInt("id"), rs.getString("title"), rs.getString("company"), rs.getString("location"), "", currentUser.id);
                job.applicantCount = rs.getInt("app_count");
                jobList.add(createJobCardEmployer(job));
                jobList.add(Box.createRigidArea(new Dimension(0, 10)));
            }
        } catch (SQLException e) { e.printStackTrace(); }

        content.add(addJobPanel, BorderLayout.NORTH);
        content.add(new JScrollPane(jobList), BorderLayout.CENTER);

        panel.add(content, BorderLayout.CENTER);
        return panel;
    }

    private JPanel createJobCardEmployer(Job job) {
        JPanel card = new JPanel(new BorderLayout());
        card.setBackground(WHITE);
        card.setBorder(BorderFactory.createCompoundBorder(
            BorderFactory.createLineBorder(BORDER_COLOR),
            new EmptyBorder(15, 15, 15, 15)
        ));
        card.setMaximumSize(new Dimension(Integer.MAX_VALUE, 100));

        JLabel title = new JLabel(job.title + " (" + job.applicantCount + " Applicants)");
        title.setFont(new Font("Segoe UI", Font.BOLD, 16));
        title.setForeground(TEXT_DARK);
        
        JPanel actions = new JPanel(new FlowLayout(FlowLayout.RIGHT));
        actions.setBackground(WHITE);
        
        JButton viewBtn = createStyledButton("View Applicants", false);
        JButton delBtn = new JButton("Delete");
        delBtn.setBackground(new Color(220, 38, 38)); // Darker Red for visibility
        delBtn.setForeground(WHITE);
        delBtn.setFont(new Font("Segoe UI", Font.BOLD, 14));
        delBtn.setFocusPainted(false);

        viewBtn.addActionListener(e -> showApplicants(job.id));
        delBtn.addActionListener(e -> deleteJob(job.id));

        actions.add(viewBtn);
        actions.add(delBtn);

        card.add(title, BorderLayout.CENTER);
        card.add(actions, BorderLayout.EAST);
        return card;
    }

    private void showApplicants(int jobId) {
        JPanel panel = new JPanel(new BorderLayout());
        panel.add(createHeaderPanel("Applicants"), BorderLayout.NORTH);
        
        JPanel list = new JPanel();
        list.setLayout(new BoxLayout(list, BoxLayout.Y_AXIS));
        
        try (Connection conn = DBConnection.connect()) {
            String sql = "SELECT a.id, u.full_name, u.resume_path, a.status FROM applications a JOIN users u ON a.user_id = u.id WHERE a.job_id = ?";
            PreparedStatement pstmt = conn.prepareStatement(sql);
            pstmt.setInt(1, jobId);
            ResultSet rs = pstmt.executeQuery();
            
            boolean found = false;
            while(rs.next()) {
                found = true;
                Application app = new Application(rs.getInt("id"), rs.getString("full_name"), rs.getString("resume_path"), rs.getString("status"));
                list.add(createApplicantCard(app));
            }
            if(!found) {
                JLabel noData = new JLabel("No applicants yet.");
                noData.setForeground(TEXT_DARK);
                list.add(noData);
            }
            
        } catch (SQLException e) { e.printStackTrace(); }
        
        panel.add(new JScrollPane(list), BorderLayout.CENTER);
        JButton back = createStyledButton("Back", false);
        back.addActionListener(e -> loadDashboard());
        panel.add(back, BorderLayout.SOUTH);
        
        mainPanel.add(panel, "APPLICANTS");
        cardLayout.show(mainPanel, "APPLICANTS");
    }

    private JPanel createApplicantCard(Application app) {
        JPanel card = new JPanel(new FlowLayout(FlowLayout.LEFT, 20, 10));
        card.setBackground(WHITE);
        card.setBorder(BorderFactory.createLineBorder(BORDER_COLOR));
        
        JLabel nameLbl = new JLabel("Name: " + app.applicantName);
        nameLbl.setForeground(TEXT_DARK);
        card.add(nameLbl);
        
        String[] statuses = {"Applied", "Reviewed", "Hired", "Rejected"};
        JComboBox<String> statusBox = new JComboBox<>(statuses);
        statusBox.setSelectedItem(app.status);
        
        statusBox.addActionListener(e -> updateStatus(app.id, (String)statusBox.getSelectedItem()));
        
        JLabel statusLbl = new JLabel("Status:");
        statusLbl.setForeground(TEXT_DARK);
        card.add(statusLbl);
        card.add(statusBox);
        
        if(app.applicantResume != null && !app.applicantResume.isEmpty()) {
            JLabel resLbl = new JLabel("Resume: " + app.applicantResume);
            resLbl.setForeground(TEXT_LIGHT);
            card.add(resLbl);
        }
        
        return card;
    }

    private void updateStatus(int appId, String status) {
        try (Connection conn = DBConnection.connect()) {
            PreparedStatement pstmt = conn.prepareStatement("UPDATE applications SET status = ? WHERE id = ?");
            pstmt.setString(1, status);
            pstmt.setInt(2, appId);
            pstmt.executeUpdate();
        } catch (SQLException e) { e.printStackTrace(); }
    }

    private void deleteJob(int jobId) {
        int confirm = JOptionPane.showConfirmDialog(this, "Delete this job and all applications?");
        if (confirm == JOptionPane.YES_OPTION) {
            try (Connection conn = DBConnection.connect()) {
                conn.setAutoCommit(false);
                PreparedStatement p1 = conn.prepareStatement("DELETE FROM applications WHERE job_id=?");
                p1.setInt(1, jobId);
                p1.executeUpdate();
                
                PreparedStatement p2 = conn.prepareStatement("DELETE FROM jobs WHERE id=?");
                p2.setInt(1, jobId);
                p2.executeUpdate();
                
                conn.commit();
                loadDashboard();
            } catch (SQLException e) { e.printStackTrace(); }
        }
    }

    // --- JOB SEEKER VIEWS ---

    private JPanel createJobSeekerDashboard() {
        JPanel panel = new JPanel(new BorderLayout());
        
        // Header
        JPanel header = createHeaderPanel("Find Your Next Opportunity");
        
        // Search Bar
        JPanel searchPanel = new JPanel();
        searchPanel.setBackground(BG_COLOR); // Ensure background matches
        
        JTextField searchField = new JTextField(20);
        searchField.setBorder(BorderFactory.createLineBorder(BORDER_COLOR));
        
        JButton searchBtn = createStyledButton("Search", true);
        JButton myAppsBtn = createStyledButton("My Applications", false);
        JButton profileBtn = createStyledButton("My Profile", false);

        searchPanel.add(searchField);
        searchPanel.add(searchBtn);
        searchPanel.add(myAppsBtn);
        searchPanel.add(profileBtn);

        header.add(searchPanel);
        panel.add(header, BorderLayout.NORTH);

        // Results Area
        JPanel resultsPanel = new JPanel();
        resultsPanel.setLayout(new BoxLayout(resultsPanel, BoxLayout.Y_AXIS));
        JScrollPane scroll = new JScrollPane(resultsPanel);
        
        Runnable performSearch = () -> {
            resultsPanel.removeAll();
            String query = "%" + searchField.getText() + "%";
            try (Connection conn = DBConnection.connect()) {
                // Get applied jobs to disable button
                ArrayList<Integer> appliedIds = new ArrayList<>();
                PreparedStatement p1 = conn.prepareStatement("SELECT job_id FROM applications WHERE user_id=?");
                p1.setInt(1, currentUser.id);
                ResultSet rs1 = p1.executeQuery();
                while(rs1.next()) appliedIds.add(rs1.getInt(1));

                // Search jobs
                PreparedStatement p2 = conn.prepareStatement("SELECT * FROM jobs WHERE title LIKE ? OR company LIKE ? OR location LIKE ?");
                p2.setString(1, query); p2.setString(2, query); p2.setString(3, query);
                ResultSet rs = p2.executeQuery();
                
                while(rs.next()) {
                    Job job = new Job(rs.getInt("id"), rs.getString("title"), rs.getString("company"), rs.getString("location"), rs.getString("description"), rs.getInt("employer_id"));
                    boolean hasApplied = appliedIds.contains(job.id);
                    resultsPanel.add(createJobCardSeeker(job, hasApplied));
                    resultsPanel.add(Box.createRigidArea(new Dimension(0, 10)));
                }
                resultsPanel.revalidate();
                resultsPanel.repaint();
            } catch (SQLException e) { e.printStackTrace(); }
        };

        searchBtn.addActionListener(e -> performSearch.run());
        
        myAppsBtn.addActionListener(e -> showMyApplications());
        
        profileBtn.addActionListener(e -> {
            String name = JOptionPane.showInputDialog(this, "Update Full Name:", currentUser.fullName);
            if(name != null) {
                try(Connection conn = DBConnection.connect()) {
                    PreparedStatement ps = conn.prepareStatement("UPDATE users SET full_name=? WHERE id=?");
                    ps.setString(1, name); ps.setInt(2, currentUser.id);
                    ps.executeUpdate();
                    currentUser.fullName = name;
                } catch(Exception ex) { ex.printStackTrace(); }
            }
        });

        // Load initial data
        performSearch.run();

        panel.add(scroll, BorderLayout.CENTER);
        return panel;
    }

    private JPanel createJobCardSeeker(Job job, boolean hasApplied) {
        JPanel card = new JPanel(new BorderLayout());
        card.setBackground(WHITE);
        card.setBorder(BorderFactory.createCompoundBorder(
            BorderFactory.createLineBorder(BORDER_COLOR),
            new EmptyBorder(15, 15, 15, 15)
        ));
        card.setMaximumSize(new Dimension(Integer.MAX_VALUE, 120));

        JPanel info = new JPanel(new GridLayout(3, 1));
        info.setBackground(WHITE);
        
        // Title (Dark)
        JLabel title = new JLabel(job.title); 
        title.setFont(new Font("Segoe UI", Font.BOLD, 16));
        title.setForeground(TEXT_DARK);
        
        // Company & Location (Dark Gray - Increased Visibility)
        JLabel subInfo = new JLabel(job.company + " - " + job.location);
        subInfo.setFont(FONT_BODY);
        subInfo.setForeground(TEXT_LIGHT); // Using the new darker gray
        
        // Description (Italicized, readable gray)
        JLabel desc = new JLabel("<html><i>"+job.description+"</i></html>");
        desc.setFont(FONT_SMALL);
        desc.setForeground(TEXT_LIGHT); // Using the new darker gray

        info.add(title);
        info.add(subInfo);
        info.add(desc);

        JButton applyBtn = createStyledButton(hasApplied ? "Applied" : "Apply", !hasApplied);
        applyBtn.setEnabled(!hasApplied);
        
        applyBtn.addActionListener(e -> {
            try(Connection conn = DBConnection.connect()) {
                PreparedStatement ps = conn.prepareStatement("INSERT INTO applications (user_id, job_id) VALUES (?, ?)");
                ps.setInt(1, currentUser.id);
                ps.setInt(2, job.id);
                ps.executeUpdate();
                JOptionPane.showMessageDialog(this, "Application Submitted!");
                applyBtn.setText("Applied");
                applyBtn.setEnabled(false);
            } catch(SQLException ex) { ex.printStackTrace(); }
        });

        card.add(info, BorderLayout.CENTER);
        card.add(applyBtn, BorderLayout.EAST);
        return card;
    }

    private void showMyApplications() {
        JPanel panel = new JPanel(new BorderLayout());
        panel.add(createHeaderPanel("My Applications"), BorderLayout.NORTH);
        
        JPanel list = new JPanel();
        list.setLayout(new BoxLayout(list, BoxLayout.Y_AXIS));
        
        try(Connection conn = DBConnection.connect()) {
            String sql = "SELECT j.title, j.company, j.location, a.status FROM applications a JOIN jobs j ON a.job_id = j.id WHERE a.user_id = ?";
            PreparedStatement ps = conn.prepareStatement(sql);
            ps.setInt(1, currentUser.id);
            ResultSet rs = ps.executeQuery();
            
            while(rs.next()) {
                JPanel card = new JPanel(new GridLayout(2, 1));
                card.setBackground(WHITE);
                card.setBorder(BorderFactory.createLineBorder(BORDER_COLOR));
                card.setMaximumSize(new Dimension(Integer.MAX_VALUE, 80));
                
                JLabel roleLbl = new JLabel("Role: " + rs.getString("title") + " at " + rs.getString("company"));
                roleLbl.setForeground(TEXT_DARK);
                roleLbl.setBorder(new EmptyBorder(5, 10, 0, 0));
                
                JLabel statusLbl = new JLabel("Status: " + rs.getString("status"));
                statusLbl.setForeground(PRIMARY_COLOR);
                statusLbl.setBorder(new EmptyBorder(0, 10, 5, 0));
                
                card.add(roleLbl);
                card.add(statusLbl);
                
                list.add(card);
                list.add(Box.createRigidArea(new Dimension(0, 5)));
            }
        } catch(Exception e) { e.printStackTrace(); }

        panel.add(new JScrollPane(list), BorderLayout.CENTER);
        JButton back = createStyledButton("Back", false);
        back.addActionListener(e -> loadDashboard());
        panel.add(back, BorderLayout.SOUTH);
        
        mainPanel.add(panel, "MY_APPS");
        cardLayout.show(mainPanel, "MY_APPS");
    }

    // --- SHARED COMPONENTS ---

    private JPanel createHeaderPanel(String titleText) {
        JPanel header = new JPanel(new GridLayout(2, 1));
        header.setBackground(PRIMARY_COLOR);
        header.setBorder(new EmptyBorder(20, 20, 20, 20));

        JLabel title = new JLabel(titleText);
        title.setFont(FONT_HEADER);
        title.setForeground(WHITE);
        
        JPanel topBar = new JPanel(new BorderLayout());
        topBar.setOpaque(false);
        topBar.add(title, BorderLayout.WEST);
        
        JButton logout = new JButton("Logout");
        logout.addActionListener(e -> {
            currentUser = null;
            cardLayout.show(mainPanel, "LOGIN");
        });
        topBar.add(logout, BorderLayout.EAST);

        header.add(topBar);
        return header;
    }

    public static void main(String[] args) {
        try { UIManager.setLookAndFeel(UIManager.getSystemLookAndFeelClassName()); } 
        catch (Exception e) {}

        SwingUtilities.invokeLater(() -> {
            new JobSearchApp().setVisible(true);
        });
    }
}