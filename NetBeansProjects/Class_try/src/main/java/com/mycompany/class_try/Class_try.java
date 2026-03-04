/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 */

package com.mycompany.class_try;

/**
 *
 * @author ahors
 */
public class Class_try {

    public static void main(String[] args) {
        String nam="ben";
        int age=19;
        trying1 t1 =new trying1(nam, age);       
        trying2 t2 =new trying2(nam, age,"6-06-2004",98.09);

        
        //t.setName("ben");
        
        System.out.println("your name is : "+t1.getName());
        t2.checker();
    }
    
}
