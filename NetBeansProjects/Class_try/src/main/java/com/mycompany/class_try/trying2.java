/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 * Click nbfs://nbhost/SystemFileSystem/Templates/Classes/Class.java to edit this template
 */
package com.mycompany.class_try;

/**
 *
 * @author ahors
 */
public class trying2 extends trying1 {
    private String dob;
    private double height;
    
    public trying2( String n, int a,String d, double h){
        super(n,a);
        dob=d;
        height=h;
    }
    public trying2(){
        //super();
        dob="";
        height=0.0;
    }
    
    public void setDate(String d){
        dob=d;
    }
    
    public void setHeight(double h){
        height=h;
    }
    
    public String getDate(){
        return dob;
    }
    
    public double getHeight(){
        return height;
    }
    
    
    
    
}
