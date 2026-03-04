/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 * Click nbfs://nbhost/SystemFileSystem/Templates/Classes/Class.java to edit this template
 */
package com.mycompany.array_class;

/**
 *
 * @author ahors
 */
public class DriverExam {
    private char[] corrAns ={'B','D','A','A','C','A','B','A','C','D','B','C','D','A','D','C','C','B','D','A'};
    private char[] studAns=new char[20];
    
    public DriverExam(char[] SA){
        studAns=SA;
        
    }
    
    public int toatalCorrect(){
        int marks=0;
        for (int i=0; i<20; i++){
            if(studAns[i]==corrAns[i]){
                marks++;
            }
        }
        return marks;
        
    }
    
    public boolean passed(){
        int marks =toatalCorrect();
        
        if(marks>=15){
            return true;
        }
        else{
            return false;
        }
    }
    
    
    
    public int toatalIncorrect(){
        int marks=toatalCorrect();
       
        
       int Wmarks=20-marks;
        
        return Wmarks;
        
    }
    
    public int[] questionsMissed(){
        int c=toatalIncorrect();
        int[] missed = new int[c];
        int x=0;
        
        
        for (int i=0; i<20; i++){
            if(studAns[i] != corrAns[i] ){
                
                    missed[x]=(i+1);
                    x++;
                }            
            }
      
        return missed;
    }
    
   
}
