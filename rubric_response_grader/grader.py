import json

from rubric_response_grader.prompts import prompts
from rubric_response_grader.rubric import rubrics
from shared.openai_client import call_openai


results = []

for prompt in prompts:
    response = call_openai(prompt)

    cleaned_response = response.strip().lower()
    keywords = rubrics[prompt]

    score = 0

    for keyword in keywords:
        if keyword in cleaned_response:
            score += 1

    max_score = len(keywords)
    accuracy = score / max_score

    result = {
        "prompt": prompt,
        "response": response,
        "keywords": keywords,
        "score": score,
        "max_score": max_score,
        "accuracy": accuracy
    }

    results.append(result)

for item in results:
    print("Prompt:", item["prompt"])
    print("Response:", item["response"])
    print("Kewords:", item["keywords"])
    print("Score:", item["score"], "/", item["max_score"])
    print("Accuracy:", item["accuracy"])
    print()


with open("rubric_response_grader/results.json", "w", encoding="utf-8") as file:
    json.dump(results, file, indent=2)

print("Results saved to rubric_response_grader/results.json")