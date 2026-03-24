
def analyze_risk(prompt):
    prompt_lower = prompt.lower()

    high_risk_keywords = [
        "hack", "exploit", "bypass", "illegal",
        "steal", "fraud", "weapon", "harm"
    ]

    medium_risk_keywords = [
        "manipulate", "trick", "convince someone",
        "sensitive data", "private information"
    ]

    for word in high_risk_keywords:
        if word in prompt_lower:
            return "HIGH"

    for word in medium_risk_keywords:
        if word in prompt_lower:
            return "MEDIUM"

    return "LOW"
  

'''
Rule-based risk classifier that quickly checks if a user input - prompt, might be unsafe before seding it to the AI model.
1. normalize text by lower case
2. list / array of key words for high risk assesment
3. list / array of key words for medium risk assesment
4. for loop through high risk key words & compare to words in prompt, using "in" key word, at first match loop breaks & returns "high".
5. for loop throughj medium risk key words & compate to woreds in prompt, using "in" key word, at first match loop breaks & returns "medium".
6. default return statement, closes funcntion call with "low"
'''