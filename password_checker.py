import re

def check_password_strength(password):
    score = 0
    advice = []

    if len(password) >= 12:
        score += 2
    elif len(password) >= 8:
        score += 1
    else:
        advice.append("Use 12 or more characters")

    if re.search(r"[A-Z]", password):
        score += 1
    else:
        advice.append("Add uppercase letters (A-Z)")

    if re.search(r"[a-z]", password):
        score += 1
    else:
        advice.append("Add lowercase letters (a-z)")

    if re.search(r"[0-9]", password):
        score += 1
    else:
        advice.append("Add numbers (0-9)")

    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1
    else:
        advice.append("Add special characters (!@#$)")

    if score >= 6:
        strength = "Strong"
    elif score >= 4:
        strength = "Medium"
    else:
        strength = "Weak"

    return strength, advice

# Test passwords
test_passwords = ["123456", "password", "hello123", "MyPass123", "Strong@Pass123", "Test@12345"]

for pwd in test_passwords:
    strength, advice = check_password_strength(pwd)
    print(f"Password: {pwd} -> {strength}")
    if advice:
        print(f"  Advice: {advice}")

# User input
user_pwd = input("\nEnter your password to check: ")
strength, advice = check_password_strength(user_pwd)
print(f"\nYour password is: {strength}")
if advice:
    print(f"Advice: {advice}")
