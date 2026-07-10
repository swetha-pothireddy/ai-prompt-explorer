from app.chat import ask_llm


def main():

    print("=" * 50)
    print("AI Prompt Explorer")
    print("=" * 50)

    prompt = input("\nEnter your prompt:\n\n")

    print("\nGenerating response...\n")

    answer = ask_llm(prompt)

    print("-" * 50)
    print(answer)
    print("-" * 50)


if __name__ == "__main__":
    main()

