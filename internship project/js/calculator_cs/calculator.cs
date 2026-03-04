using System;

class Calculator
{
    static void Main(string[] args)
    {
        while (true)
        {
            Console.WriteLine("\nSimple Console Calculator");
            Console.WriteLine("------------------------");
            Console.WriteLine("1. Addition (+)");
            Console.WriteLine("2. Subtraction (-)");
            Console.WriteLine("3. Multiplication (*)");
            Console.WriteLine("4. Division (/)");
            Console.WriteLine("5. Exit");
            Console.WriteLine("------------------------");

            Console.Write("Select an operation (1-5): ");
            string? choice = Console.ReadLine();

            if (choice == "5")
            {
                Console.WriteLine("Exiting calculator...");
                break;
            }

            if (choice != "1" && choice != "2" && choice != "3" && choice != "4")
            {
                Console.WriteLine("Invalid choice! Please select a number between 1 and 5.");
                continue;
            }

            Console.Write("Enter first number: ");
            if (!double.TryParse(Console.ReadLine(), out double num1))
            {
                Console.WriteLine("Invalid number! Please try again.");
                continue;
            }

            Console.Write("Enter second number: ");
            if (!double.TryParse(Console.ReadLine(), out double num2))
            {
                Console.WriteLine("Invalid number! Please try again.");
                continue;
            }

            double result = 0;
            string operation = "";

            switch (choice)
            {
                case "1":
                    result = num1 + num2;
                    operation = "+";
                    break;
                case "2":
                    result = num1 - num2;
                    operation = "-";
                    break;
                case "3":
                    result = num1 * num2;
                    operation = "*";
                    break;
                case "4":
                    if (num2 == 0)
                    {
                        Console.WriteLine("Error: Cannot divide by zero!");
                        continue;
                    }
                    result = num1 / num2;
                    operation = "/";
                    break;
            }

            Console.WriteLine($"\nResult: {num1} {operation} {num2} = {result}");
        }
    }
}