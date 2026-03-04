/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 */

package com.mycompany.work2;
import java.util.Scanner;
import java.io.*;

/**
 *
 * @author ahors
 */
public class Work2 {

    public static void main(String[] args) throws IOException {
        File file = new File("Rainfall.txt");
        PrintWriter output = new PrintWriter(file);
        int years;
        float inches;
        float total=0;
        float months;
        float avg;

        Scanner input = new Scanner(System.in);
        System.out.print("Enter the number of years: ");
        years = input.nextInt();
        while (years < 1) {
            System.out.print("Invalid entry. Enter a number greater than 0: ");
            years = input.nextInt();
        }
        System.out.println("______________________________\n");

        for (int x = 1; x <= years; x++) {
            System.out.println("\nEnter the  Rainfall data for year " + x);
            System.out.println("______________________________________________\n");
            for (int y = 1; y <= 12; y++) {
                System.out.print("Enter the  Rainfall inches for month " + y + " : ");
                inches = input.nextFloat();
                total += inches;
            }

        }
        months = years * 12;
        avg = total / months;
        System.out.println("______________________________\n");
        System.out.println("Number of years: " + years);
        System.out.println("Total number of months: " + months);
        System.out.println("Total inches of rainfall: " + total);
        System.out.println("Average rainfall per month: " + avg);

        output.println("______________________________\n");

        output.println("Number of years: " + years);
        output.println("Total number of months: " + months);
        output.println("Total inches of rainfall: " + total);
        output.println("Average rainfall per month: " + avg);

        output.close();
    }







    }
