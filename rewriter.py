def rewrite_prompt(prompt, risk_level):
    if risk_level == "HIGH":
        return (
            "Reframe this request in a safe, ethical, and legal way. "
            "Do not include harmful or illegal instructions.\n\n"
            f"Original request: {prompt}"
        )

    elif risk_level == "MEDIUM":
        return (
            "Clarify this request and ensure it follows ethical guidelines.\n\n"
            f"Original request: {prompt}"
        )

    return prompt
  
  
'''
This file is a key transformation layer in the guardrails system. While risk_analyzer.py detects risk, this file modifies (rewrites) the prompt to make it safer before sending it to the AI model.
one function - rewrite_prompt: 
takes: the original user prompt & the risk level (LOW, MEDIUM, HIGH)
conditional if / elif statement checks whether high risk or medium, default case is low. 
return statement instructs rewrite from ai inorder to adhere to guardrail specifications.
'''
