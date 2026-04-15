def analyse_email(text):
    suspicious_keywords = [
        
    #urgency
    "urgent", "immediately", "asap",

    #suspicious action
    "click here", "verify", "confirm", "update", "login",

    #sensitive data
    "password", "account", "bank", "security",

    #fear/ threat 
    "suspended", "locked", "restricted",

    #reward 
    "free", "winner", "prize", "claim"
    ]

    score = 0
    reasons = []

    text = text.lower()
    
    if "http://" or "https://" in text:
        score+= 1
        reasons.append("Contains link")

    for word in suspicious_keywords:
        if word in text:
            score += 1
            reasons.append(f"Contains '{word}'")

    if score >= 3:
        result = "Atention! Likely phising"
    elif score >= 1:
        result = "Suspicious email - review needed"
    else:
        result = "Likely safe"
        
    return result, reasons



email = input("Paste the email text: ")
    
result, reasons = analyse_email(email)

print(result)
print("Reasons:")
for r in reasons:
     print("-",r)
