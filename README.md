# Simple Calculator 

A beginner-friendly command-line calculator written in Python. It supports basic arithmetic operations, input validation, and limited attempts for incorrect inputs.

---

## Features

- Basic operations:
  - Addition (+)
  - Subtraction (-)
  - Multiplication (*)
  - Division (/)
  - Power (**)

- Input validation using try/except  
- Operator validation with limited attempts  
- Ban system after repeated invalid inputs  
- Division by zero protection  
- Clean output formatting (integer or rounded decimal)

---

## How it works

The program repeatedly asks the user for:
1. First number  
2. Operator  
3. Second number  

It then performs the calculation and prints the result.

If the user enters invalid input too many times, the program exits.



## Notes

### Attempt system
Users have limited attempts for invalid operator input. After too many mistakes, the program exits.

### Error handling
- Handles invalid number input  
- Handles invalid operators  
- Prevents division by zero  

### Output formatting
- Whole numbers → printed as integers  
- Decimals → rounded to 8 places  

---

## Possible improvements
- Avoid `sys.exit()` for flow control  
- Allow continuous calculations

