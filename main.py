import sys
operators = ["+", "-", "*", "**", "/"]
def attempts(v):
    result = 4 - v
    if result > 1:
        print(f"{result} attempts remaining")
    elif result == 1:
        print(f"{result} attempt remaining")
    else:
        sys.exit("You have been banned")


calculation = None
y = 0
i = 0
while True:
    try:
        num1 = float(input("Please enter the first number: "))
        operator = input("Please choose an operator(+ - / * **): ").strip()
        while operator not in operators:
            if i != 4:
                print("invalid operator")
            attempts(i)
            i += 1
            operator = input("Please choose an operator(+ - / * **): ").strip()
        num2 = float(input("Please enter the second number: "))
    except ValueError:
        if y != 4:
            print("You have failed to enter a valid number. Please try again\n"
                  "After several failures you will get banned")
        y += 1
        if y == 5:
            sys.exit("You have been banned")
    else:
        match operator:
            case "+":
                calculation = num1 + num2
            case "-":
                calculation = num1 - num2
            case "/":
                if num2 == 0:
                    sys.exit("Can't devide by zero!")
                calculation = num1 / num2
            case "*":
                calculation = num1 * num2
            case "**":
                calculation = num1 ** num2

        print(round(calculation, 8)) if not calculation.is_integer() else print(int(calculation))
        break
