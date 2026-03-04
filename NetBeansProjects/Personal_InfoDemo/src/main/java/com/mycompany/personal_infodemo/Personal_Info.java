/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 * Click nbfs://nbhost/SystemFileSystem/Templates/Classes/Class.java to edit this template
 */
package com.mycompany.personal_infodemo;

/**
 *
 * @author ahors
 */
public class Personal_Info {
    private String name;
    private String address;
    private int age;
    private String phone;
    
    public Personal_Info(String n, String a, int ag, String ph){
        name = n;
        address = a;
        age = ag;
        phone = ph;
    }
    
   
    
    
    public void setname(String n){
        name=n;
    }
    public void setaddress(String a){
        address=a;
    }public void setage(int ag){
        age=ag;
    }public void setphone(String ph){
        phone=ph;
    }
    
    public String getname(){
        return name;
    }
    
    public String getaddress(){
        return address;
    }
    public int getage(){
        return age;
    }
    public String getphone(){
        return phone;
    }
    
    
}



