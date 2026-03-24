# AI Prompt Guardrail & Safety Filter System

Beginner-level AI project using Python and the OpenAI API. It takes user input and detects unsafe / biased / vague prompts, classifies prompt risk level and automatically rewrites them safely,
adding guardrails dynamically.

## Project Overview

What This Project Does:

Accepts a user prompt.
Analyzes it for risk (unsafe, vague, manipulative, etc.).
Classify the risk level (Low / Medium / High).

If risky:
Rewrites it safely.
Adds protective system guardrails.
Sends safe prompt to the LLM.

Display:
The original prompt,
the risk score,
the rewritten version,
and finally the LLM response.

This simulates how real AI companies implement guardrails.

## Installation

* Install the OpenAI Library & python-dotenv: Open your terminal or command prompt, navigate to your project folder, and run the following 
Use the package manager [pip] to install openai & python-dotenv.

```bash
pip install openai python-dotenv
```
## Usage

```python
import os
from openai import OpenAI
from dotenv import load_dotenv
```

* Run from the terminal: 
Navigate to project folder first. 
```bash
  python3 app.py
```

* Interact: Follow the prompts in the terminal to enter your user prompt. 

## Full Execution Flow

1. Program starts
2. main() runs
3. User enters prompt
4. analyze_risk() → classify risk
5. rewrite_prompt() → fix input if needed
6. get_guardrail_system_prompt() → set AI behavior
7. call_llm() → send to AI
8. Print final response

## Example Interaction
<img src="ai_guardrail_system_example.jpg"  width="600" alt="Example Interaction AI Guardrail System">





