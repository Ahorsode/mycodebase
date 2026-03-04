/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 */

package com.mycompany.mavenproject1;

/**
 *
 * @author ahors
 */
import java.util.Scanner;
public class veework {

    public static void main(String[] args) {
        Scanner input = new Scanner(System.in);
        int numOfcok;
        int numOfcal;
        
        System.out.println("------Question 8------\n");
        System.out.print("Enter the number of cookies you have eaten: ");
        numOfcok=input.nextInt();
        numOfcal=numOfcok*75;
        System.out.println("The amount of calories you have consumed is: "+numOfcal);
        
        System.out.println("\n\n ------Question 17-------- ");
        
        double sugerPcok=1.5/48;
        double butterPcok=1.0/48;        
        double flourPcok=2.75;
        double sugerNeed;
        double butterNeed;
        double flourNeed;
        double numcok;
        
        System.out.print("Enter the number of cookies you want to make: ");
        numcok=input.nextDouble();
        
        sugerNeed=sugerPcok*numcok;
        butterNeed=butterPcok*numcok;
        flourNeed=flourPcok*numcok;
        
        System.out.println("The cups of suger you need is : " +sugerNeed);
        System.out.println("The cups of butter you need is : " +butterNeed);
        System.out.println("The cups of flour you need is : " +flourNeed);
        
       
        
        
        
        
        
        
        
    }
}
