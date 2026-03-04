/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 */

package com.mycompany.newloop;
import java.util.Scanner;

/**
 *
 * @author ahors
 */
public class Newloop {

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
       
        for(int x=1; x<=time; x++){
          dis=speed*x;
          System.out.println(x+"hr\t\t"+dis+"km");   
      }

//        float occRate;
//        float numRoomOcc=0;
//        float totalroom=0;
//        float rooms;
//        float roomsOcc;
//        int floor;
//        
//        do{
//            System.out.print("Enter the number of  floors : ");
//            floor=sc.nextInt();
//            if (floor<1){
//                System.out.println("Do not the enter a number less then 1 for the number on floor");  
//            }
//         
//        }while(floor<2);
//        
//        for(int x=1; x<=floor; x++){
//            do {
//            System.out.print("Enter the total number of  rooms on floor "+x+" :");
//            rooms=sc.nextFloat();
//             if (rooms< 10){
//                System.out.println("Do not the enter a number less then 10 for the number on romms");  
//            }
//            }while(rooms<10);
//            do{
//             System.out.print("Enter the total number of  rooms on floor "+x+" that are occupied :");
//            roomsOcc=sc.nextFloat();
//            
//            if (roomsOcc > rooms){
//                 System.out.println("The number of rooms occupid should'nt be more then the number of rooms on the floor");   
//            }
//
//            }while(roomsOcc >= rooms);
//            
//            totalroom += rooms;
//            numRoomOcc += roomsOcc;
//            
//        }
//        
//        occRate=(numRoomOcc/totalroom);
//        
//        System.out.println("the total number of  rooms are :"+ totalroom);
//        System.out.println("the total number of  rooms  occupied are :"+ numRoomOcc);
//        System.out.println("the occupancy rate is :"+ occRate);
//         
//           
        
    }
}
 