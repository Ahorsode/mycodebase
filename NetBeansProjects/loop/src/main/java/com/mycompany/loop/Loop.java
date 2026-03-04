/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 */

package com.mycompany.loop;
import java.io.*;
import java.util.Scanner;

/**
 *
 * @author ahors
 */
public class Loop {

    public static void main(String[] args) throws FileNotFoundException {
        int maperh;
        int hr;
        Scanner hmm = new Scanner(System.in);
        File myfile= new File("distance.txt");
        PrintWriter pw = new PrintWriter(myfile); 
        

        System.out.print("enter the speed of your vchicle");
        maperh = hmm.nextInt();
        if (maperh < 0) {
            System.out.println("do not enter a negative number");
            System.out.print("enter the speed of your vchicle");
            maperh = hmm.nextInt();

            if (maperh < 0) {
                System.out.println("go home");
                System.exit(0);
            }
        }

        System.out.print("enter the hour the vchicle have travels");
        hr = hmm.nextInt();
        
        for (int i = 1; i <= hr; i++) {
            System.out.println("hour " + i + " " + (maperh * i) + "km");
            pw.println("hour " + i + " " + (maperh * i) + "km");
        
            
        }

        pw.close();

    }
}
