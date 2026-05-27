import anthropic
import pandas as pd
from prompts import PROMPTS
from dotenv import load_dotenv

load_dotenv()

client = anthropic.Anthropic()

def run_prompt(prompt: dict, user_text: str) -> str:
    """Run a single prompt against user text and return Claude's response."""
    message = client.messages.create(
        model="claude-haiku-4-5",
        max_tokens=1024,
        system=prompt["system"],
        messages=[
            {
                "role": "user",
                "content": prompt["user_template"].format(text=user_text)
            }
        ]
    )
    return message.content[0].text


def evaluate_prompt(prompt: dict, user_text: str, expected_keywords: list) -> dict:
    """
    Run a prompt and score it based on expected keywords.
    
    Scoring:
    - Each expected keyword found in the response = 1 point
    - Score = (keywords found / total keywords) * 100
    """
    response = run_prompt(prompt, user_text)
    
    # Count how many expected keywords appear in the response
    response_lower = response.lower()
    keywords_found = [kw for kw in expected_keywords if kw.lower() in response_lower]
    score = round((len(keywords_found) / len(expected_keywords)) * 100)

    return {
        "Prompt Name": prompt["name"],
        "Response": response,
        "Keywords Found": ", ".join(keywords_found),
        "Keywords Missed": ", ".join([kw for kw in expected_keywords if kw not in keywords_found]),
        "Score (%)": score
    }


def evaluate_all(user_text: str, expected_keywords: list) -> pd.DataFrame:
    """Run all prompts and return results as a DataFrame."""
    results = []
    for prompt in PROMPTS:
        result = evaluate_prompt(prompt, user_text, expected_keywords)
        results.append(result)
    return pd.DataFrame(results) 
