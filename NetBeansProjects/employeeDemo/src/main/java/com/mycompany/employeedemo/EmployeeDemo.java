/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 */

package com.mycompany.employeedemo;

/**
 *
 * @author ahors
 */
public class EmployeeDemo {
    
    

    public EmployeeDemo() {
        employee emp = new employee();
        emp.setName("Suan Meyers");
        emp.setIdNumber(24398);
        emp.setDepartment("Accounting");
        emp.setPostion("Vice President");
    }

    public static void main(String[] args) {
        EmployeeDemo demo = new EmployeeDemo();
        System.out.println("Hello World!");
    }
}
