/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 */

package com.mycompany.profit;
import java.util.Scanner;

/**
 *
 * @author ahors
 */
public class Profit {

    public static void main(String[] args) {
        float ns = 0, sp = 0, sc = 0, pp = 0, pc = 0;
        float profit;
        profit = calculate(ns, sp, sc, pp, pc);
        if (profit > 0) {
            System.out.println("You made a profit!");
            System.out.println("Total Profit: " + profit);
        } else if (profit < 0) {
            System.out.println("You made a loss.");
            System.out.println("Total Loss: " + Math.abs(profit));
        } else {
            System.out.println("You broke even.");
        }
        
    }

    public static float calculate(float ns,float sp, float sc, float pp, float pc) {
        System.out.println("Enter the number of sales:");
        Scanner scanner = new Scanner(System.in);
        ns = scanner.nextFloat();
        System.out.println("Enter the selling price:");
        sp = scanner.nextFloat();
        System.out.println("Enter the shipping cost:");
        sc = scanner.nextFloat();
        System.out.println("Enter the purchase price:");        
        pp = scanner.nextFloat();        
        System.out.println("Enter the purchase cost:");        
        pc = scanner.nextFloat();
        float revenue = ns * sp;
        float cost = sc + pp + pc;
        float profit = revenue - cost;
        System.out.println("Total Revenue: " + revenue);
        System.out.println("Total Cost: " + cost);

        return profit;

    }
}
