from llm_client import call_llm
from risk_analyzer import analyze_risk
from rewriter import rewrite_prompt
from guardrails import get_guardrail_system_prompt
'''
Import moduls earlier created in separate program files
'''

def main():
    print("=== AI Prompt Guardrail & Safety Filter System ===\n")

    user_prompt = input("Enter your prompt:\n")

    # Step 1: Analyze Risk
    risk_level = analyze_risk(user_prompt)
    print(f"\nRisk Level Detected: {risk_level}")

    # Step 2: Rewrite if necessary
    safe_prompt = rewrite_prompt(user_prompt, risk_level)

    if safe_prompt != user_prompt:
        print("\nRewritten Safe Prompt:")
        print(safe_prompt)

    # Step 3: Add Guardrail System Layer
    system_prompt = get_guardrail_system_prompt(risk_level)

    # Step 4: Call LLM
    response = call_llm(system_prompt, safe_prompt)

    print("\n--- Final AI Response ---\n")
    print(response)


if __name__ == "__main__":
    main()
    
    
'''
One function main() main controller of entire app. takes user input, sends it to safety
pipeline, calls the ai, displays the result. 
header is print statement
get user input
get risk level
re-write prompt if needed
generate gaurdrails for ai
cal to ai with correted input(if re-written), with guardrial instructions
display final out put print(response)
at end of file: Program Entry Point if _name_ === "_main_"
checks that this is infact the main file for the program, if true will call function
main()

'''
    