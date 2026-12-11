import re
import getpass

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

test_cases = [
    ("Only numbers, short", "123456"),
    ("Only lowercase, common", "password"),
    ("Lowercase + numbers", "hello123"),
    ("Upper + Lower + numbers", "MyPass123"),
    ("Strong - all types + long", "Strong@Pass123"),
    ("Medium - all types, short", "Test@123"),
]

print("Password Strength Test Results:")
for label, pwd in test_cases:
    strength, advice = check_password_strength(pwd)
    print(f"{label} -> {strength}")
    if advice:
        print(f"  Advice: {advice}")

print("\n--- Check Your Password Securely ---")
user_pwd = getpass.getpass("Enter your password to check (hidden): ")
strength, advice = check_password_strength(user_pwd)
print(f"\nYour password is: {strength}")
if advice:
    print(f"Advice: {advice}")
