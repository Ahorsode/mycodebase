/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 * Click nbfs://nbhost/SystemFileSystem/Templates/Classes/Class.java to edit this template
 */
package com.mycompany.file_recordsdemo;

/**
 *
 * @author ahors
 */
public class File_records {
    private String stuName;
    private String id;
    private double AnnualFees;
    private double SportsFees;
    private double TutionFees;
    
    
    public File_records(){
     stuName = "";
     id = "";
     AnnualFees = 0;
     SportsFees = 0;
     TutionFees = 0;
        
}
    
    public File_records(String n, String ID){
        stuName = n;
        id = ID;
        
    }
    
    
    
    
}
