/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 */

package com.mycompany.new_loop;
import java.util.Scanner;

/**
 *
 * @author ahors
 */
public class New_loop {

    public static void main(String[] args) {
        
       Scanner sc= new Scanner(System.in);
       int time;
        int dis;
        int speed;
        
       do{
       System.out.print("Enter the number on hours the car has travel :");
        time=sc.nextInt();
        
        
        System.out.print("Enter speed the car traveled : ");
        speed=sc.nextInt();
       if( speed<0){
          System.out.println("Do not the enter a number less then 0 for the Speed");
          }
        if(time<0 && speed<0){
          System.out.println("Do not the enter a number less then 0 for the time");
          }
          
       }while(time<0 && speed<0);
                System.out.println("Hours \t \t Distance Traveled :");
       System.out.println("____________________________________________________________");
        int x=1;
        while( x<=time){
          dis=speed*x;
          System.out.println(x+"hr\t\t"+dis+"km"); 
          x++;
      }

    }
}
