
import string
import getpass

print("================================")
print("     PASSWORD STRENGTH CHECKER")
print("================================")

def check_password(password):

    score = 0
    suggestions = []

    # Check password length
    if len(password) >= 8:
        score += 1
    else:
        suggestions.append("Use at least 8 characters.")

    # Check uppercase letters
    if any(char.isupper() for char in password):
        score += 1
    else:
        suggestions.append("Add an uppercase letter (A-Z).")

    # Check lowercase letters
    if any(char.islower() for char in password):
        score += 1
    else:
        suggestions.append("Add a lowercase letter (a-z).")

    # Check numbers
    if any(char.isdigit() for char in password):
        score += 1
    else:
        suggestions.append("Add a number (0-9).")

    # Check special characters
    if any(char in string.punctuation for char in password):
        score += 1
    else:
        suggestions.append("Add a special character (!, @, #, etc.).")

    # Determine password strength
    if len(password) < 8 or score <= 2:
        strength = "WEAK"
    elif score == 5 and len(password) >= 12:
        strength = "STRONG"
    elif score >= 3:
        strength = "MEDIUM"
    else:
        strength = "WEAK"

    return strength, suggestions, score


# Take password input
password = getpass.getpass("\nEnter your password: ")

# Check password
strength, suggestions, score = check_password(password)

# Display result
print("\n---------- RESULT ----------")
print("Password Strength:", strength)
print("Security Score:", score, "/ 5")

if suggestions:
    print("\nSuggestions to improve your password:")
    for suggestion in suggestions:
        print("-", suggestion)
else:
    print("\nExcellent! Your password meets all basic checks.")

print("\nThank you for using Password Strength Checker!")
