/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 */

package com.mycompany.boss;

/**
 *
 * @author ahors
 */
public class Boss {

    public static void main(String[] args) {
        car mycar = new car(2020, "Toyota");
        
        System.out.println("Car Make: " + mycar.getMake());
        
        System.out.println("Car Year Model: " + mycar.getYearModle());
        System.out.println("Initial Speed: " + mycar.getSpeed() + " mph");
        
        for(int x=0; x<5; x++){
            int times=x+1;
        
            mycar.accelerate();
            System.out.println("New Speed: after acceleration "+times+": "+ mycar.getSpeed() + " mph");
        }
        for(int x=0; x<5; x++){
            int times=x+1;
            mycar.brake();
            System.out.println("New Speed: after braking "+times+": " + mycar.getSpeed() + " mph");
        }
        

    }
}