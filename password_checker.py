# password checker program
# password must be at least 12 characters
# password must contain uppercase, lowercase, numbers and symbols
# password must avoid common patterns

def password_strength_checker(password):


    has_upper = any(c.isupper() for c in password)
    has_lower = any(c.islower() for c in password)
    has_digit = any(c.isdigit() for c in password)
    has_symbol = any(not c.isalnum() for c in password)

    # Returns True if all four conditions are met, otherwise False
    return has_upper and has_lower and has_digit and has_symbol

#----- USER INPUT ------#

print("Password Requirements: Uppercase, Lowercase, Number, Symbol")

while True:
    # Ask for user input and save it to a variable
    user_attempt = input("Create a password: ")

    # Pass variable to the function
    is_valid = password_strength_checker(user_attempt)

    # 3. Check the result
    if is_valid:
        print("Success! Your password was accepted.")
        break
    else:
        print("Weak password. Please try again.\n")