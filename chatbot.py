import re

FAQS = [
    {
        "patterns": [r"\bhours?\b", r"\bopen\b", r"\bworking hours?\b"],
        "answer": "We operate Monday through Friday from 9:00 AM to 6:00 PM IST.",
    },
    {
        "patterns": [r"\bsubmit\b", r"\bsubmission\b", r"\bproject\b"],
        "answer": (
            "You can submit your public GitHub repository link "
            "through your Student Workspace."
        ),
    },
    {
        "patterns": [r"\bcertificate\b", r"\bcertification\b"],
        "answer": (
            "Certificates are reviewed and issued within 3–5 business days "
            "after your code review."
        ),
    },
]

GREETINGS = [r"\bhello\b", r"\bhi\b", r"\bhey\b", r"\bgood morning\b",
             r"\bgood afternoon\b", r"\bgood evening\b"]
EXIT_COMMANDS = {"bye", "exit", "quit"}


def normalize(text):
    """Lowercase the message and remove extra spaces."""
    return re.sub(r"\s+", " ", text.lower().strip())


def get_responses(message):
    """Return every response whose keyword pattern matches the message."""
    responses = []

    if any(re.search(pattern, message) for pattern in GREETINGS):
        responses.append("Hello! How can I help you today?")

    for faq in FAQS:
        if any(re.search(pattern, message) for pattern in faq["patterns"]):
            responses.append(faq["answer"])

    return responses


def main():
    print("Support Bot: Hello! Ask me about business hours, projects, or certificates.")
    print("Support Bot: Type 'bye', 'exit', or 'quit' to end the chat.")

    while True:
        try:
            user_input = input("\nYou: ")
        except (EOFError, KeyboardInterrupt):
            print("\nSupport Bot: Goodbye!")
            break

        message = normalize(user_input)

        if not message:
            print("Support Bot: Please type a question.")
            continue

        if message in EXIT_COMMANDS:
            print("Support Bot: Goodbye! Have a great day.")
            break

        responses = get_responses(message)

        if responses:
            # A single message can match more than one intent.
            for response in responses:
                print(f"Support Bot: {response}")
        else:
            print(
                "Support Bot: I'm not sure how to help with that. "
                "Try asking about business hours, project submission, "
                "or certificates."
            )


if __name__ == "__main__":
    main()