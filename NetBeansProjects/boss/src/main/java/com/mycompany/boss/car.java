/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 * Click nbfs://nbhost/SystemFileSystem/Templates/Classes/Class.java to edit this template
 */
package com.mycompany.boss;

/**
 *
 * @author ahors
 */
public class car {
    private int yearModle;
    private String make;
    private int speed;

    public car (int ym, String mk){
        yearModle = ym;
        make = mk;
        speed = 0;
    }

    public int getYearModle() {
        return yearModle;
    }
    public String getMake() {
        return make;
    }
    public int getSpeed() {
        return speed;
    }


    public void accelerate(){
        speed += 5;
    }
    public void brake(){
        speed -= 5;
    }
    
    
}
