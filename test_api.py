from shared.openai_client import call_openai


def main() -> None:
    prompt = "Say hello in one short sentence."
    try:
        result = call_openai(prompt)
        print(result)
    except Exception as e:
        print("Something went wrong")
        print(e)


if __name__ == "__main__":
    main()