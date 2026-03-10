import json

from prompt_regression_tracker.prompts import prompt_v1, prompt_v2
from prompt_regression_tracker.tests import tests
from shared.openai_client import call_openai

results = []

for item in tests:
    question = item["question"]
    expected = item["expected"]

    full_prompt_v1 = prompt_v1 + "" + question
    full_prompt_v2 = prompt_v2 + "" + question

    response_v1 = call_openai(full_prompt_v1)
    response_v2 = call_openai(full_prompt_v2)

    cleaned_expected = expected.strip().lower()
    cleaned_v1 = response_v1.strip().lower()
    cleaned_v2 = response_v2.strip().lower()

    if cleaned_expected in cleaned_v1:
        v1_correct = True
    else:
        v1_correct = False
    if cleaned_expected in cleaned_v2:
        v2_correct = True
    else:
        v2_correct = False
    if v2_correct and not v1_correct:
        status = "improved"
    elif v1_correct and not v2_correct:
        status = "regressed"
    else:
        status = "unchanged"

    result = {
        "question": question,
        "expected": expected,
        "prompt_v1": prompt_v1,
        "prompt_v2": prompt_v2,
        "response_v1": response_v1,
        "response_v2": response_v2,
        "v1_correct": v1_correct,
        "v2_correct": v2_correct,
        "status": status

    }

    results.append(result)

for item in results:
    print("Question:", item["question"])
    print("Expected:", item["expected"])
    print("V1 Response", item["response_v1"])
    print("V2 Response", item["response_v2"])
    print("V1 Correct", item["v1_correct"])
    print("V2 Correct", item["v2_correct"])
    print("Status", item["status"])
    print()

with open("prompt_regression_tracker/results.json", "w", encoding="utf-8") as file:
    json.dump(results, file, indent=2)

print("Results saved to prompt_regression_tracker/results.json")