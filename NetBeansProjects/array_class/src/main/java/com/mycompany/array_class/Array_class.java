/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 */

package com.mycompany.array_class;
import java.util.Scanner;

/**
 *
 * @author ahors
 */
public class Array_class {

    public static void main(String[] args) {
        Scanner input=new Scanner(System.in);
        char[] answ=new char[20];
        for (int i=0; i<20; i++){
            do{
                System.out.print("Enter the answer for Question "+(i+1)+": ");
                answ[i]=input.next().toUpperCase().charAt(0);
                
                if(answ[i] !='A' && answ[i]!= 'B' && answ[i]!= 'C' && answ[i]!= 'D'){
                    System.out.println("Invalid! Plase Enter only A, B, C and D only ");  
                }
                        
                
            }while(answ[i] !='A' && answ[i]!= 'B' && answ[i]!= 'C' && answ[i]!= 'D' );
            
        }
        DriverExam cla = new DriverExam(answ);
        System.out.println("Did the student Pass?? :"+ cla.passed());
        System.out.println("the total correct is : "+cla.toatalCorrect());
        System.out.println("the total incorrect is : "+cla.toatalIncorrect());
        int[] miss=cla.questionsMissed();
        
        System.out.print("the questions missed are : ");
        for(int i=0; i<miss.length; i++){
            System.out.print(miss[i]+", ");
            
        }

        


        
        
    }
}
