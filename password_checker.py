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