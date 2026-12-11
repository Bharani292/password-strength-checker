import re

def check_password_strength(password):
    score = 0
    feedback = []

    if len(password) >= 8:
        score += 1
    else:
        feedback.append("Password 8 characters-ku mela irukanum")

    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("Oru Capital Letter add pannu")

    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("Oru Small Letter add pannu")

    if re.search(r"[0-9]", password):
        score += 1
    else:
        feedback.append("Oru Number add pannu")

    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1
    else:
        feedback.append("Oru Special Character add pannu (!@#$)")

    if score <= 2:
        strength = "WEAK 🔴"
    elif score <= 4:
        strength = "MEDIUM 🟡"
    else:
        strength = "STRONG 🟢"

    return strength, feedback

password = input("Enter your password: ")
strength, feedback = check_password_strength(password)

print(f"\nPassword Strength: {strength}")
if feedback:
    print("\nImprove panna:")
    for f in feedback:
        print(f"- {f}")
else:
    print("Super! Strong password! 💪")
