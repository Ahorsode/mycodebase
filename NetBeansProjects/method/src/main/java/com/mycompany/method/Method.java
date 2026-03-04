/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 */

package com.mycompany.method;
import java.util.Scanner;

/**
 *
 * @author ahors
 */
public class Method {

    static double man,boi,area;

    static Scanner sc= new Scanner(System.in);
    public static void main(String[] args) {
        
 
        man = getlengh();
        boi = getwidth();
        area = getarea(man,boi);
        displaydata(man,boi,area);
    }

    public static double getlengh(){
        System.out.println("enter the  length of the rectangle");
        man=sc.nextDouble();
        return man;
    }

    public static double getwidth(){
        System.out.println("enter the width the of the rectangle");
        boi=sc.nextDouble();
        return boi;
    }

    public static double getarea(double num1,double num2){
        area=num1*num2;
        return area;        
    }

    public static void displaydata(double num1, double num2, double num3){
        System.out.println("the length of the rectangle is: " + num1);
        System.out.println("the width of the rectangle is: " + num2);
        System.out.println("the area of the rectangle is: " + num3);
    }




}
