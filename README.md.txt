# Password Strength Checker 🔐

## Project Overview
The Password Strength Checker is a Python-based cybersecurity project that evaluates the strength of a password based on various security parameters.

## Features
- Checks password length
- Detects uppercase letters
- Detects lowercase letters
- Detects numbers
- Detects special characters
- Classifies passwords as Weak, Medium, or Strong

## Technologies Used
- Python 3
- VS Code

## How It Works
The program analyzes the entered password and checks for:
1. Minimum length requirement
2. Presence of uppercase letters
3. Presence of lowercase letters
4. Presence of numbers
5. Presence of special symbols

Based on these checks, the password strength is displayed.

## Source Code

```python
password = input("Enter Password: ")

has_upper = any(char.isupper() for char in password)
has_lower = any(char.islower() for char in password)
has_digit = any(char.isdigit() for char in password)
has_symbol = any(not char.isalnum() for char in password)

if len(password) < 8:
    print("Weak Password")
elif has_upper and has_lower and has_digit and has_symbol:
    print("Strong Password")
else:
    print("Medium Password")
```

## Sample Output

### Weak Password
```
Enter Password: abc123
Weak Password
```

### Medium Password
```
Enter Password: password123
Medium Password
```

### Strong Password
```
Enter Password: Pass@123
Strong Password
```

## Learning Outcomes
- Python Programming
- String Handling
- Conditional Statements
- Cybersecurity Fundamentals
- Password Validation Techniques

## Author
Vedheshwaran K

## Internship
Cyber Security Industrial Training Program
DecodeLabs - Project 1