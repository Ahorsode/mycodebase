/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 * Click nbfs://nbhost/SystemFileSystem/Templates/Classes/Class.java to edit this template
 */
package com.mycompany.employeedemo;

/**
 *
 * @author ahors
 */
public class employee {
    private String name;
    private int idNumber;
    private String department;
    private String postion;

    public employee() 
    {
        name = "";
        idNumber = 0;
        department = "";
        postion = "";
    
    }
    
    
    public employee( String n, int id, String dept, String pos) 
    {
        name = n;
        idNumber = id;
        department = dept;
        postion = pos;
    
    }
    
    public employee(String n, int id ){
        name=n;
        idNumber =id;
        
    }
            
    
    
    public void setName(String n){
        name=n;
    }
    
    public void setIdNumber(int num){
        idNumber = num;
    }
    
    public void setDepartment(String dept){
        department=dept;
    }
    
    
    public void setPostion(String pos){
        postion=pos;
    }
    
    public String getName(){
        return name;
    }
    
    public int getid(){
        return idNumber;
    }
    
    public String getDepartment(){
        return department;
    }
    
    public String getPostion(){
        return postion;
    }
}