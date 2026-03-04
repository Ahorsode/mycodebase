/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 * Click nbfs://nbhost/SystemFileSystem/Templates/Classes/Class.java to edit this template
 */
package com.mycompany.class_try;

/**
 *
 * @author ahors
 */
public class trying1 {
    private String name;
    private int age;
    
    public trying1(String n, int a){
        name=n;
        age=a;
    }
    public trying1(){
        name="";
        age=0;
    }
    
    public void setName(String nn){
        name=nn;
    }
    public void setAge(int a){
        age=a;
    }
    public int getAge(){
        return age;
    }
    public String getName(){
        return name;
    }
    
    public void checker(){
        if (age>=18){
            System.out.println("the user can vote");
        }
        else{
             System.out.println("the user can not vote");
 
        }
    }
}
