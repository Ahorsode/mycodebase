/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 */

package com.mycompany.angled;
import java.util.Scanner;


/**
 *
 * @author ahors
 */
public class Angled {
    static Scanner sc=new Scanner(System.in);
    static double h, b, p;
    public static void main(String[] args) {
        triangle(h,b,p);
    }

    public static void triangle(double base, double height, double hypotenuse) {
        System.out.println("Enter hypotenuse, base and height of triangle:");
        System.out.print("Hypotenuse: ");
        double p = sc.nextDouble();
        System.out.print("Base: ");
        double b = sc.nextDouble();
        System.out.print("Height: ");
        double h = sc.nextDouble();
        if (p * p == (b * b) + (h * h)) {
            
            System.out.println("Your triangle is a right triangle");
        } else {
            System.out.println("Your triangle is not a right triangle");
    }

  



    }
}
