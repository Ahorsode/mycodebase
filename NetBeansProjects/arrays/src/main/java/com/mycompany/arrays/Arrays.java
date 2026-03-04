/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 */

package com.mycompany.arrays;
import java.util.Scanner;

/**
 *
 * @author ahors
 */
public class Arrays {

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        final int ro = 3;
        final int co = 4;
        int[][] array = new int[ro][co];
        int sum_odd = 0;

        // for (int i = 0; i < ro; i++) {
        //     for (int j = 0; j < co; j++) {
        //         System.out.print("Enter a number for position " + i + "," + j + ": ");
        //         array[i][j] = sc.nextInt();
        //     }
        // }
        int r = 0;
        int c = 0;
        while(r < ro) {
            
            while(c < co) {
                System.out.print("Enter a number for position " + r + "," + c + ": ");
                array[r][c] = sc.nextInt();
                c++;
            }
            r++;
        }

        for (int i = 0; i < ro; i++) {
            for (int j = 0; j < co; j++) {
                if (array[i][j] % 2 != 0) {
                    sum_odd += array[i][j];               
                }             
            }
        }
        System.out.println("The sum of odd numbers is: " + sum_odd);


        int pro = 1;
        for (int x = 0; x < co; x++) {
            pro = pro * array[1][x];
        }
        System.out.println("The product of the second row is: " + pro);


        int largest = array[0][0];
        for (int i = 0; i < ro; i++) {
            for (int j = 0; j < co; j++) {
                if (array[i][j] > largest) {
                    largest = array[i][j];
                }
            }
        }
        System.out.println("The largest number in the array is: " + largest);


        int smallest = array[0][0];
        for (int i = 0; i < ro; i++) {
            for (int j = 0; j < co; j++) {
                if (array[i][j] % 2 == 0) {
                    if (array[i][j] < smallest) {
                        smallest = array[i][j];
                    }
                }
            }
        }
        System.out.println("The smallest even number in the array is: " + smallest);

        sc.close();
    }
}
