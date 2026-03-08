import json

from prompt_sensitivity_scanner.prompts import prompts
from prompt_sensitivity_scanner.questions import questions
from shared.openai_client import call_openai


results = []

for item in questions:
    question = item["question"]
    expected = item["expected"]

    outputs = []

    for prompt in prompts:
        full_prompt = prompt + " " + question
        response = call_openai(full_prompt)

        cleaned_response = response.strip().lower()
        cleaned_expected = expected.strip().lower()

        if cleaned_expected in cleaned_response:
            is_correct = True
        else:
            is_correct = False

        output_data = {
            "prompt": prompt,
            "response": response,
            "correct": is_correct
        }

        outputs.append(output_data)

    normalized_responses = []

    for output in outputs:
        cleaned_output = output["response"].strip().lower()
        normalized_responses.append(cleaned_output)

    unique_responses = set(normalized_responses)
    unique_response_count = len(unique_responses)

    if unique_response_count > 1:
        is_sensitive = True
    else:
        is_sensitive = False

    correct_count = 0

    for output in outputs:
        if output["correct"]:
            correct_count += 1

    accuracy = correct_count / len(outputs)

    question_result = {
        "question": question,
        "expected": expected,
        "outputs": outputs,
        "unique_response_count": unique_response_count,
        "is_sensitive": is_sensitive,
        "correct_count": correct_count,
        "accuracy": accuracy
    }

    results.append(question_result)


for item in results:
    print("Question:", item["question"])
    print("Expected:", item["expected"])
    print("Unique response count:", item["unique_response_count"])
    print("Prompt sensitive:", item["is_sensitive"])
    print("Correct responses:", item["correct_count"])
    print("Accuracy:", item["accuracy"])

    for output in item["outputs"]:
        print(output["prompt"], "->", output["response"], "| Correct:", output["correct"])

    print()

# Aggregate dataset metrics
# This provides a quick evaluation summary across all test cases

total_questions = len(results)

total_accuracy = 0
sensitive_count = 0

for item in results:
    total_accuracy += item["accuracy"]

    if item["is_sensitive"]:
        sensitive_count += 1

average_accuracy = total_accuracy / total_questions

print("----- DATASET SUMMARY -----")
print("Total questions:", total_questions)
print("Average accuracy:", round(average_accuracy, 2))
print("Prompt sensitive questions:", sensitive_count)
print("---------------------------")


with open("prompt_sensitivity_scanner/results.json", "w", encoding="utf-8") as file:
    json.dump(results, file, indent=2)

print("Results saved to prompt_sensitivity_scanner/results.json")