/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 * Click nbfs://nbhost/SystemFileSystem/Templates/Classes/Class.java to edit this template
 */
package com.mycompany.emplyeedemo2;

/**
 *
 * @author ahors
 */
public class Production_worker extends employee {
    

    // production_work extend employee



   
    public static final int DAY_SHIFT = 1;
    public static final int NIGHT_SHIFT = 2;
    
    private int shift;
    private double PayRate;
    
    
    
    public Production_worker(String n, String num, String date, int sh, double rate){
        super(n,num,date);
        shift = sh;
        PayRate = rate;
    }
    
    
    public Production_worker(){
        super();
        shift = DAY_SHIFT;
        PayRate = 0.0;
    }
    
    public void setShift(int s){
        shift = s;
    }
    
    
    public void setPayRate(double p){
        PayRate = p;
    }    
    
    public int getShift(){
        return shift;
    }   
    
    public double getPat(){
        return PayRate;
    }
    
    
    
    
    public String toString(){
        String str = super.toString();
        
        str += "\nShift:";
        if (shift == DAY_SHIFT){
            str += "Day";
        }
        else if (shift == NIGHT_SHIFT){
            str += "Night";
        }
        else {
            str += "INVALID SHIFT NUMBER";
        }
        
        str += String.format("\nHourlt pay rate: $%,.2f", PayRate);
      return str;
    }


}
