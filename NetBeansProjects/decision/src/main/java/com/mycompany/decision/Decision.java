/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 */

package com.mycompany.decision;
import javax.swing.JOptionPane;

/**
 *
 * @author ahors
 */
public class Decision {

    public static void main(String[] args) {
        
       /* int age;
        String nation;
        
       String read =JOptionPane.showInputDialog("enter your age");
       age = Integer.parseInt(read);
       nation =JOptionPane.showInputDialog("enter your nation");
        
        
        
       
       
       
       
       
       
       
       
       
       
       
       
       
       
       
       
       
       if (age>= 18 && age<39)
           JOptionPane.showMessageDialog(null,"you can vote");
       else
           if(age<18)
           JOptionPane.showMessageDialog(null,"you can't vote");
       else
            if(age>=39 && age<90)
            JOptionPane.showMessageDialog(null,"you can't vote masa masa");
       else
           
            JOptionPane.showMessageDialog(null,"you can't vote go and die");*/
       
       int day;
       int hr;
       int min;
       int sec;
       
       String read =JOptionPane.showInputDialog("enter the number sec ");
       sec = Integer.parseInt(read);
       
       if (sec>59 && sec<3600)
           min=sec/60;
           JOptionPane.showMessageDialog(null,"the number of min is" +min);
       
       else
           if(sec<3600 && sec<860000)
           hr=sec/3600;
       else
           if(sec<85999 )
           day=sec/86000;
       
       
             
        
    }
}
