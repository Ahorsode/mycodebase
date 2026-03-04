/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 * Click nbfs://nbhost/SystemFileSystem/Templates/Classes/Class.java to edit this template
 */
package com.mycompany.emplyeedemo2;

/**
 *
 * @author ahors
 */
public class employee {
   //employee


 private String name;
    private String employeeNum;
    private String hireDate;
    
    
    
    //constructors
    public employee(String n, String num, String date){
        name = n;
//        employeeNum = num;
        setEmployeeNum(num);
        hireDate = date;
        
    }
    
    public employee(){
        name = "";
        employeeNum = "";
        hireDate = "";
    }
    
    public void setName(String n){
        name = n;
    }
    
    
    public void setEmployeeNum(String e){
        if (isValidEmpNum(e))
            employeeNum = e;
        else
            employeeNum = "";
    }

    public void setHireDate(String h){
        hireDate = h;
    }    
    
    
    public String getName(){
        return name;
    }    
    
    public String getEmployeeNum(){
        return employeeNum;
    }    
    
    public String getHire(){
        return hireDate;
    }
    
    
    private boolean isValidEmpNum(String e){
        boolean status = true;
        if (e.length() != 5)
            status = false;
        else
            if((!Character.isDigit(e.charAt(0))) || (!Character.isDigit(e.charAt(1))) || (!Character.isDigit(e.charAt(2))) || (e.charAt(3) != '-') ||  (!Character.isLetter(e.charAt(4))) )
                status = false;
        return status;
                    
    }
    
    
    public String toString(){
        String str = "Name:" + name + "\nEmployee number: ";
        
        if (employeeNum == " "){
            str = "INVALID EMPLOYEE NUMBER";
        }
        else {
            str += employeeNum;
        }   
        
        str += ("\nHire Date: " + hireDate);
        return str;
    }

    
    
}
