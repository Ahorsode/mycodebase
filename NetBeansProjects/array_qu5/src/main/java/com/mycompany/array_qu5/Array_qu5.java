/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 */

package com.mycompany.array_qu5;
import java.util.Scanner;
import java.sql.Connection;
import java.sql.DriverManager;
import java.sql.SQLException;

/**
 *
 * @author ahors
 */
public class Array_qu5 {

    public static void main(String[] args) {
        man();
       
       

      
        
    }
    public static void who(){
         Scanner sc=new Scanner(System.in);
        int numItem;
        float totalPrice=0;
        
        System.out.print("Enter the number of item you purchases : ");
        numItem=sc.nextInt();
        float[] price=new float[numItem];
        
        for(int i=0; i<numItem; i++){
            do{ 
                System.out.print("Enter the price of item "+(i+1)+": ");
                price[i]=sc.nextFloat();
                if (price[i]<0){
                    System.out.println("Invaild!! do not enter the negative");
                
                }
            }while(price[i]<0);
            totalPrice += price[i];
            
        }
        
        System.out.println("The amount of the items you purchases is $:"+totalPrice);
        
    }
    
    public static void man(){


        String url = "jdbc:mysql://localhost:3306/ems";  // XAMPP default: localhost:3306
        String username = "root";
        String password = "";  // Default in XAMPP (set one in phpMyAdmin for security)

        try (Connection conn = DriverManager.getConnection(url, username, password)) {
            System.out.println("Connected to XAMPP MySQL!");
        } catch (SQLException e) {
            System.err.println("Error: " + e.getMessage());
        }
    }
}
        
        
    
    
    

