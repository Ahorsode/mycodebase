/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 */

package com.mycompany.grading;
import java.util.Scanner;

/**
 *
 * @author ahors
 */
public class Grading {

    public static void main(String[] args) {
        String grade;
        String meaning;
       /* int a=4;
        int b;
        b= a>10 ? 10:8;
        System.out.println("please provide your grade : " +b);*/
        
       
        Scanner more= new Scanner(System.in);
        System.out.print("please provide your grade : ");
        grade=more.nextLine();
        grade=grade.toUpperCase();
        
        switch (grade)
        {
            case "A":       
                meaning="Outstanding";
                break;
            case "B":
                meaning="Excellent";
                break;
                
            case "C":
                meaning="nice";
                break;
            case "D":
                meaning="good";
                break;
                
            case "E":
                meaning="pass";
                break;
            case "F":
                meaning="fail";
                break;
                
            default:
                meaning="your grade do not exist";
        }
        
        System.out.println("your grade "+grade+" means "+meaning);
      
       /* Scanner input = new Scanner(System.in);
        int num1;
        int num2;
        String hmm;

        System.out.print("enter the number 1 :");
        num1=input.nextInt();
        System.out.print("enter the number 2 :");
        num2=input.nextInt();

        hmm = num1 > num2 ? "man" : "boi";

        System.out.println(hmm);*/

        

      
        
        
    }
}
