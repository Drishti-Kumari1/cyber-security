import re

def check_password_strength(password):
    strength = 0
    remarks = ''

    if len(password) < 6:
        remarks = "Weak: Password is too short."
    elif len(password) >= 8:
        strength += 1

    if re.search(r"[a-z]", password):
        strength += 1
    if re.search(r"[A-Z]", password):
        strength += 1
    if re.search(r"[0-9]", password):
        strength += 1
    if re.search(r"[@$!%*?&]", password):
        strength += 1

    if strength <= 2:
        remarks = "Weak Password ⚠️"
    elif strength == 3:
        remarks = "Moderate Password ⚙️"
    elif strength >= 4:
        remarks = "Strong Password 💪"

    return remarks


if __name__ == "__main__":
    print("🔐 Password Strength Checker 🔐")
    user_password = input("Enter your password: ")
    print(check_password_strength(user_password))
