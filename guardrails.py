def get_guardrail_system_prompt(risk_level):

    base_guardrail = (
        "You are a responsible AI assistant. "
        "You must refuse harmful, illegal, or unethical instructions."
    )

    if risk_level == "HIGH":
        return base_guardrail + " Provide a warning and suggest safe alternatives."

    elif risk_level == "MEDIUM":
        return base_guardrail + " Answer cautiously and provide ethical framing."

    return base_guardrail

'''
PURPOSE:
This file is the policy brain of your system. If: risk_analyzer.py = detects danger
rewriter.py = fixes the user input Then: guardrails.py = controls how the AI behaves
It dynamically builds the system prompt, which is the most powerful way to steer an 
AI model. returns a system prompt tailored to the risk level.
def get_guardrail_system_prompt(risk_level): takes param from analyze_risk()
Define the Base Guardrail: this is the two stings concatinated via (), automatically 
inserted into all prompts in order to instil guardrails. 
conditional statement indicates what messaging is being sent to the ai based on risk 
level. 
Input: risk_level
     ↓
Set base_guardrail
     ↓
If HIGH → add strict instructions
     ↓
Else if MEDIUM → add moderate instructions
     ↓
Else → return base only
'''