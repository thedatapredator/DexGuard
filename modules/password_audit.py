import math
import re
import getpass

def calculate_entropy(password):
    """Estimate password entropy based on character pool size."""

    pool_size = 0

    if re.search(r"[a-z]", password):
        pool_size += 26

    if re.search(r"[A-Z]", password):
        pool_size += 26

    if re.search(r"\d", password):
        pool_size += 10

    if re.search(r"[^A-Za-z0-9]", password):
        pool_size += 32

    if pool_size == 0:
        return 0

    return len(password) * math.log2(pool_size)

def password_audit():
    print("\n" + "=" * 55)
    print(" DEXGUARD :: PASSWORD AUDIT")
    print("=" * 55)

    print("\nPassword is processed locally and is not stored.")

    password = getpass.getpass("\nEnter password to audit: ")

    if not password:
        print("\n[!] No password entered.")
        return

    length = len(password)

    uppercase = bool(re.search(r"[A-Z]", password))
    lowercase = bool(re.search(r"[a-z]", password))
    numbers = bool(re.search(r"\d", password))
    symbols = bool(re.search(r"[^A-Za-z0-9]", password))

    entropy = calculate_entropy(password)

    score = 0
    recommendations = []

    if length >= 16:
        score += 40
    elif length >= 12:
        score += 30
        recommendations.append("Consider using 16 or more characters.")
    elif length >= 8:
        score += 15
        recommendations.append("Increase password length to at least 12-16 characters.")
    else:
        recommendations.append("Password is too short. Use at least 12-16 characters.")

    if uppercase:
        score += 10
    else:
        recommendations.append("Add uppercase characters.")

    if lowercase:
        score += 10
    else:
        recommendations.append("Add lowercase characters.")

    if numbers:
        score += 10
    else:
        recommendations.append("Add numbers.")

    if symbols:
        score += 10
    else:
        recommendations.append("Add symbols.")

    if entropy >= 80:
        score += 20
    elif entropy >= 60:
        score += 15
    elif entropy >= 40:
        score += 10
    else:
        recommendations.append(
            "Increase password length or complexity to improve entropy."
        )

    score = min(score, 100)

    if score >= 90:
        assessment = "VERY STRONG"
    elif score >= 75:
        assessment = "STRONG"
    elif score >= 60:
        assessment = "MODERATE"
    elif score >= 40:
        assessment = "WEAK"
    else:
        assessment = "VERY WEAK"

    print("\n" + "-" * 55)
    print(" ANALYSIS")
    print("-" * 55)

    print(f"Length              : {length}")
    print(f"Uppercase           : {'YES' if uppercase else 'NO'}")
    print(f"Lowercase           : {'YES' if lowercase else 'NO'}")
    print(f"Numbers             : {'YES' if numbers else 'NO'}")
    print(f"Symbols             : {'YES' if symbols else 'NO'}")
    print(f"Estimated Entropy   : {entropy:.1f} bits")

    print("\n" + "-" * 55)
    print(" RESULT")
    print("-" * 55)

    print(f"Security Score      : {score}/100")
    print(f"Assessment          : {assessment}")

    filled = score
    empty = 20 - filled

    print(f"\n[{'#' * filled}{'-' * empty}] {score}%")

    print("\nRecommendations:")

    if recommendations:
        for recommendation in recommendations:
            print(f"  [!] {recommendation}")
    else:
        print("  [+] Password meets all DexCustos checks.")

    print("\nGeneral Security:")
    print("  [+] Use a unique password for every account.")
    print("  [+] Enable MFA where available.")
    print("  [+] Consider storing passwords in a password manager.")

    print("\n" + "=" * 55)
