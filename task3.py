import re

def assess_password_strength(password):
    """
    Assesses a password based on length, case, numbers, and special characters.
    Returns a dictionary with strength status and detailed feedback.
    """
    score = 0
    feedback = []

    # --- Criteria Checks ---

    # 1. Length Check: Must be 8 characters or more
    min_length = 8
    if len(password) >= min_length:
        score += 1
    else:
        feedback.append(f"❌ Length: Must be at least {min_length} characters.")

    # 2. Uppercase Check (A-Z)
    if re.search(r'[A-Z]', password):
        score += 1
    else:
        feedback.append("❌ Uppercase: Must contain at least one uppercase letter (A-Z).")

    # 3. Lowercase Check (a-z)
    if re.search(r'[a-z]', password):
        score += 1
    else:
        feedback.append("❌ Lowercase: Must contain at least one lowercase letter (a-z).")

    # 4. Number Check (0-9)
    if re.search(r'[0-9]', password):
        score += 1
    else:
        feedback.append("❌ Number: Must contain at least one number (0-9).")

    # 5. Special Character Check: Matches common special characters
    if re.search(r'[!@#$%^&*()_+=\-\[\]{}|;:,.<>?/~]', password):
        score += 1
    else:
        feedback.append("❌ Special Char: Must contain at least one special character.")

    # --- Determine Overall Strength ---
    
    # 5/5 criteria met
    if score == 5:
        strength = "💪 Strong"
        feedback.insert(0, "✅ Excellent! All security criteria met.")
    # 3 or 4 criteria met
    elif score >= 3:
        strength = "🟠 Medium"
    # Less than 3 criteria met
    else:
        strength = "🔴 Weak"

    return {
        "strength": strength,
        "score": score,
        "feedback": feedback
    }

# --- Example Usage ---
if __name__ == "__main__":
    
    print("--- Task 03: Password Strength Assessor ---")
    
    # Loop to allow user to test multiple passwords
    while True:
        password = input("\nEnter a password to assess its strength (type 'exit' to quit): ")
        
        if password.lower() == 'exit':
            break
            
        if not password:
            print("Please enter a password.")
            continue
            
        assessment = assess_password_strength(password)
        
        print("\n--- Assessment Report ---")
        print(f"Strength Status: {assessment['strength']}")
        print(f"Total Criteria Met: {assessment['score']} / 5")
        print("-" * 35)
        
        for line in assessment['feedback']:
            print(line)
        print("-" * 35)
