/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 */

package com.mycompany.mavenprojectama;
import java.util.Scanner;
/**
 *
 * @author ahors
 */
public class Mavenprojectama {

    public static void main(String[] args) {
        System.out.println(" Membership Name :FLORENCE ANKOMAH \n Registeration Fee :500 \n Registeration Date:13-09-2025 \n Expiry Date:15-11-2025");
   
        
        System.out.println("\n\nQuestion 10\n");
        
        Scanner input = new Scanner(System.in);
        float EuropeanEggs;
        float AfricanEggs;
        float AvgEggs;
        
        System.out.print("Enter the number of eggs produced the European honey bee in a week :");
        EuropeanEggs=input.nextFloat();
        
        System.out.print("Enter the number of eggs produced the African honey bee in a week :");
        AfricanEggs=input.nextFloat();
        
        AvgEggs=(EuropeanEggs + AfricanEggs)/2;
        
        System.out.println("The average number of eggs produced by honey bee in a week  is :"+AvgEggs);
       
       
       
       
       
    }
    
}
