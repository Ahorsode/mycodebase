import java.util.Scanner;

public class hmm {
    public static void main(String[] args) {

        Scanner input = new Scanner(System.in);
        int num1;
        int num2;
        String hmm;

        System.out.print("enter the number 1 :");
        num1=input.nextInt();
        System.out.print("enter the number 2 :");
        num2=input.nextInt();

        hmm = num1 > num2 ? "man" : "boi";

        System.out.println(hmm);

        input.close();

    }
}
