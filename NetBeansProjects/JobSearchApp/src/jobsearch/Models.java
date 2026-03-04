/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 * Click nbfs://nbhost/SystemFileSystem/Templates/Classes/Class.java to edit this template
 */
package jobsearch;

// User Model
class User {
    int id;
    String username;
    String role;
    String fullName;
    String resumePath;

    public User(int id, String username, String role, String fullName, String resumePath) {
        this.id = id;
        this.username = username;
        this.role = role;
        this.fullName = fullName;
        this.resumePath = resumePath;
    }
}

// Job Model
class Job {
    int id;
    String title;
    String company;
    String location;
    String description;
    int employerId;
    int applicantCount; // For dashboard view

    public Job(int id, String title, String company, String location, String description, int employerId) {
        this.id = id;
        this.title = title;
        this.company = company;
        this.location = location;
        this.description = description;
        this.employerId = employerId;
    }
}

// Application Model
class Application {
    int id;
    int jobId;
    String jobTitle;
    String jobCompany;
    String jobLocation;
    String status;
    String applicantName;
    String applicantResume;

    // Constructor for Job Seeker View
    public Application(String jobTitle, String jobCompany, String jobLocation, String status) {
        this.jobTitle = jobTitle;
        this.jobCompany = jobCompany;
        this.jobLocation = jobLocation;
        this.status = status;
    }

    // Constructor for Employer View
    public Application(int id, String applicantName, String applicantResume, String status) {
        this.id = id;
        this.applicantName = applicantName;
        this.applicantResume = applicantResume;
        this.status = status;
    }
}