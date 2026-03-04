/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 */

package com.mycompany.totalsalesdemo;
import java.util.Scanner;

/**
 *
 * @author ahors
 */
public class TotalSalesDemo {

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        
        double p1,p2;
        
        System.out.print(" Enter the sales of person 1 : ");
        p1=sc.nextDouble();
        
        System.out.print(" Enter the sales of person 2 : ");
        p2=sc.nextDouble();
        
        TotalSales ts =new TotalSales(p1,p2);
        
        ts.print_sales();
        
        
                    
    }
}
