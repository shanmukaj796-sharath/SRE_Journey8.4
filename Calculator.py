#Mini calculator(completion of chapter 1-5)

while True:
 num1=float(input("Enter the first number:"))
 oper=input("Enter an operator(+,-,*,/,):")
 num2=float(input("Enter the second number:"))
 if oper == '+':
  result=num1+num2
 elif oper == '-':
  result=num1-num2
 elif oper == '*':
   result=num1*num2
 elif oper == '/':
    if num2==0:
      result="Error! Cannot divide by zero."
    else:
      result=num1/num2
 else:
   result="Error! Invalid operator."

 print(f"The result is: {result}")

 again=input("Do you want to do another calculator ?(Yes/No):" )
 if again.lower()=='no':
    print("Goodbye !")
    break


while True:
    try:
        num1 = float(input("Enter the first number: "))
        oper = input("Enter an operator (+, -, *, /): ")
        num2 = float(input("Enter the second number: "))

        if oper == '+':
            result = num1 + num2
        elif oper == '-':
            result = num1 - num2
        elif oper == '*':
            result = num1 * num2
        elif oper == '/':
            if num2 == 0:
                result = "Error! Cannot divide by zero."
            else:
                result = num1 / num2
        else:
            result = "Error! Invalid operator."

        # This is now unindented to run after every calculation
        print(f"The result is: {result}")

    except ValueError:
        print("Invalid input! Please enter a number.")

    # Ask the user if they want to continue
    again = input("Do another calculation? (yes/no): ")
    if again.lower() != 'yes':
        print("Goodbye!")
        break


