/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 */

package com.mycompany.emplyeedemo2;

/**
 *
 * @author ahors
 */
public class Emplyeedemo2 {

    public static void main(String[] args) {
//production demo



        String shift;
        
        
        Production_worker pw = new Production_worker("John Smith", "123-A", "11-15-2005", Production_worker.DAY_SHIFT, 16.50);
        
        
        
        
        System.out.println("Here's the first production workers.");
        System.out.println(pw);
        
        
        Production_worker pw2 = new Production_worker();
        pw2.setName("Jonh Jones");
        pw2.setEmployeeNum("222-B");
        pw2.setHireDate("12-12-2005");
        pw2.setShift(Production_worker.NIGHT_SHIFT);
        pw2.setPayRate(12.43);
        
        
        System.out.println("\nHere's the second production workers.");
        System.out.println(pw2);

}
    }

