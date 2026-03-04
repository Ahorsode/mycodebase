/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 */

package com.mycompany.mavenproject1;

/**
 *
 * @author ahors
 */
import java.util.Scanner;
public class Mavenproject1 {

    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);
        System.out.println("------Question 3------\nName of the member: Ahorsode Benjamin Delali \nMembership fees:    $5000  \nRegistration date:  10/9/2025 \nExpiry date:        10/9/2026");
        
        System.out.println("\n\n ------Question 10-------- ");
        
        float euroRate;
        float afriRate;
        float avgEgg;
        
        
        System.out.print("Enter the values of the European honey egg rate weekly: ");
        euroRate=input.nextFloat();
        System.out.print("Enter the values of the African honey egg rate weekly: ");
        afriRate=input.nextFloat();
        
        avgEgg=(euroRate+afriRate)/2;
        
        System.out.println("The average egg production per honey bee in a week is "+avgEgg);
      
    }
}
