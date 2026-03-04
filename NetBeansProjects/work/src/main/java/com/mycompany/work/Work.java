/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 */

package com.mycompany.work;
import javax.swing.JOptionPane;

/**
 *
 * @author ahors
 */
public class Work {

    public static void main(String[] args) {
        
        //question 15
        
        float numCheck;
        float totalCharge;
        float amount;
        float less20=0.10f;
        float less40=0.08f;
        float less60=0.06f;
        float over60=0.04f;
        
    
       String read =JOptionPane.showInputDialog("Enter the number checks you have written the month: ");
       numCheck = Integer.parseInt(read);
       
       if (numCheck < 20) {
           amount = numCheck * less20;
           totalCharge = amount + 10;
           JOptionPane.showMessageDialog(null, "Your total Charge is :" + totalCharge);
       }
       else if (numCheck < 40 && numCheck > 19) {
           amount = numCheck * less40;
           totalCharge = amount + 10;
           JOptionPane.showMessageDialog(null, "Your total Charge is :" + totalCharge);
       }
       else if (numCheck < 60 && numCheck > 39) {
           amount = numCheck * less60;
           totalCharge = amount + 10;
           JOptionPane.showMessageDialog(null, "Your total Charge is :" + totalCharge);
       }
       else if (numCheck > 59) {
           amount = numCheck * over60;
           totalCharge = amount + 10;
           JOptionPane.showMessageDialog(null, "Your total Charge is :" + totalCharge);
       }
       else {
           JOptionPane.showMessageDialog(null, "Invalid number");
          
       }



       //question 5
       int angle1;
       int angle2;
       int angle3;
       int sum;

         String read1 =JOptionPane.showInputDialog("Enter the first angle of the triangle: ");
         angle1 = Integer.parseInt(read1);
         
         String read2 =JOptionPane.showInputDialog("Enter the second angle of the triangle: ");
         angle2 = Integer.parseInt(read2);
         
         String read3 =JOptionPane.showInputDialog("Enter the third angle of the triangle: ");
         angle3 = Integer.parseInt(read3);

            sum = angle1 + angle2 + angle3;
         
         if (sum == 180) {
             JOptionPane.showMessageDialog(null, "The triangle is valid");
         }
         else {
             JOptionPane.showMessageDialog(null, "The triangle is not valid");
         }
       
           
        
        
    }
}
