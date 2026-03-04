/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 */

package com.mycompany.fileor;
import java.io.*;

/**
 *
 * @author ahors
 */
public class FileOR {

    public static void main(String[] args)  throws IOException {
        int s=5;
        int a=7;
        int who=7;
        float hu;
        double ma;
        int read;

        hu=(s+a+who)/3;
        ma = (s+a+who)/3;
        System.out.println(hu);
        System.out.println(ma);
        
        FileWriter boi = new FileWriter("myfile.txt");
        boi.write("who is this boy I am the one who is here");
        boi.close();

        // FileReader koo = new FileReader("myfile.txt");
        // while ((read = koo.read()) != -1) {
        //     System.out.print((char) read);
        // }
        // koo.close();
        FileReader koo = new FileReader("myfile.txt");
        BufferedReader man = new BufferedReader(koo);  
        String line;
        while ((line = man.readLine()) != null) {
            System.out.println(line);
        }
        man.close();

    }
}
