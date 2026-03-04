/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 */

package com.mycompany.array;

import java.util.Scanner;

/**
 *
 * @author ahors
 */
public class ARRAY {

    public static void main(String[] args) {
        Scanner sc= new Scanner(System.in);
        int[] age=new int[7];
//        for (int i=0; i<7; i++){
//            System.out.print("Enter the age for index "+(i+1)+" : ");
//            age[i]=sc.nextInt();
//            
//        }
//        
//        for(int x=0; x<7; x++){
//            System.out.print(age[x]+" ");
//        }

//        for (int i=0; i<age.length; i++){
//            System.out.print("Enter the age for index "+(i+1)+" : ");
//            age[i]=sc.nextInt();
//            
//        }
//        
//        for(int x=0; x<age.length; x++){
//            System.out.print(age[x]+" ");
//        }
//        

//        int c=0;
//        while ( c<age.length){
//            System.out.print("Enter the age for index "+(c+1)+" : ");
//            age[c]=sc.nextInt();
//            c++;     
//        }
//        int x=0;
//        while(x<age.length){
//            System.out.print(age[x]+" ");
//            x++;
//        }
          int[][] hmm=new int[3][3];

          for (int x=0; x<3; x++){
              for (int i=0; i<3; i++){
                  System.out.print("Enter value index "+(x+1)+", "+(i+1)+" : ");
                   hmm[x][i]=sc.nextInt();
                  
              }
                  
          }
          System.out.println("____________________");
          for(int x=0; x<3; x++){
              
               for (int i=0; i<3; i++){
                  System.out.print(hmm[x][i]+"\t");
                  
                  
              }
             System.out.println("\n____________________");
           
        }

        sc.close();
        
        
        
        
    }
    
    
}
