/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 */

package com.mycompany.personal_infodemo;

/**
 *
 * @author ahors
 */
public class Personal_InfoDemo {

    public static void main(String[] args) {
        Personal_Info myinfo = new Personal_Info("Benjamin Offori","accra",27,"0287574");
        System.out.println("My Personal Information");
        System.out.println("Name " + myinfo.getname());
        System.out.println("Address " + myinfo.getaddress());
        System.out.println("Age " + myinfo.getage());
        System.out.println("Phone " + myinfo.getphone());
        
            Personal_Info fen = new Personal_Info("Kwaku Mensah","accra",26,"02234344");
        System.out.println("\n\nMy Freind's Information");
        System.out.println("Name " + fen.getname());
        System.out.println("Address " + fen.getaddress());
        System.out.println("Age " + fen.getage());
        System.out.println("Phone " + fen.getphone());
        
        Personal_Info fam = new Personal_Info("Kofi Kranteng","Kwawu",43,"025637473");
        System.out.println("\n\nMy Family's Memnber Information");
        System.out.println("Name " + fam.getname());
        System.out.println("Address " + fam.getaddress());
        System.out.println("Age " + fam.getage());
        System.out.println("Phone " + fam.getphone());
        
  }
}
