/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 * Click nbfs://nbhost/SystemFileSystem/Templates/Classes/Class.java to edit this template
 */
package com.mycompany.totalsalesdemo;

/**
 *
 * @author ahors
 */
public class TotalSales {
    private  double person1;
    private  double person2;
    
    public TotalSales(double p1, double p2 ){
        person1=p1; 
        person2=p2;
         
    }
    
    public void setperson1(double p1){
        person1=p1;
    }
     public void setperson2(double p2){
        person2=p2;
    }
     
    public double getperson1 (){
        return person1;
        
    }
    
    public double getperson2 (){
        return person2;    
    }
    
    public void print_sales(){
        if (person1>person2){
            System.out.println("the person 1 have a better sales");

        }
        else if (person1<person2){
            System.out.println("the person 2 have a better sales");

        }
        else {      
            System.out.println("the two seles person did well");
       
        }
        System.out.println("the sales for the week");
        System.out.println("the sales for person 1 is : "+person1); 
        System.out.println("the sales for person 2 is : "+person2);

     
        
    }
    
    
    
    
    
    

     
    
    
}
