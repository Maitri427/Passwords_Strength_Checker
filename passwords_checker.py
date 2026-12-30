import getpass

print("\n====================================")
print(" Welcome to Password Strength Checker!")
print("====================================")
print("This program checks basic password requirements.")
print("Let's check your password strength.")
print()

"""
Project: Password Strength Checker

Description:
A beginner Python project that checks password
character requirements, calculates a strength score,
and provides suggestions for improvement.

Language: Python 3
"""

print("==============================")
print("  PASSWORD STRENGTH CHECKER")
print("==============================")

password = getpass.getpass("Enter a test password: ")

if password == "":
    print("Error: Password cannot be empty.")
    exit()

print("Password received!")
print("Let's analyse it.")

#Check password length

if len(password) >= 8:
    print("\nPassword length: Sufficient")
else:
    print("Password length: Too short")

# Check password character type

has_upper = False
has_lower = False
has_digit = False
has_special = False

for char in password:
    if char.isupper():
        has_upper = True

    elif char.islower():
        has_lower = True

    elif char.isdigit():
        has_digit = True

    else:
        has_special = True

# Display the results

print("\n========== PASSWORD ANALYSIS ==========")

print("Length sufficient:", len(password) >= 8)
print("Contains uppercase:", has_upper)
print("Contains lowercase:", has_lower)
print("Contains number:", has_digit)
print("Contains special character:", has_special)

print("=======================================")

# Calculate password score

score = 0

if len(password) >= 8:
    score += 1

if has_upper:
    score += 1

if has_lower:
    score += 1

if has_digit:
    score += 1

if has_special:
    score += 1

# Display password strength

def show_result(score):

    print("\nPassword Score:", score, "/ 5")

    if score <= 2:
        print("Password Strength: Weak")

    elif score <= 4:
        print("Password Strength: Medium")

    else:
        print("Password Strength: Strong")

show_result(score)

#Display Suggestions for Improvement

print("\n========== SUGGESTIONS ==========")

if len(password) < 8:
    print("- Use a longer password.")

if not has_upper:
    print("- Add an uppercase letter (A-Z).")

if not has_lower:
    print("- Add a lowercase letter (a-z).")

if not has_digit:
    print("- Add a number (0-9).")

if not has_special:
    print("- Add a special character (such as @ or # or _).")

if score == 5:
    print("Good! All five checks passed.")

print("================================")

print("\n===================================")
print(" Thank you for using Password Strength Checker!")
print(" Keep your passwords safe!")
print("===================================")