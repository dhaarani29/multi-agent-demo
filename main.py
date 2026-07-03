from ollama import chat

# Start a conversation loop
while True: 

    # user's input
    question = input("Ask me anything: ")

    # Define the prompt for the AI assistant
    prompt = """
                    You are an AI assistant.

                    Available tools

                    weather
                    calculator
                    time
                    quote

                    Always return JSON.

                    Weather

                    {
                    "tool":"weather",
                    "city":"..."
                    }

                    Calculator

                    {
                    "tool":"calculator",
                    "expression":"..."
                    }

                    Time

                    {
                    "tool":"time"
                    }

                    Quote

                    {
                    "tool":"quote",
                    "response":"..."
                    }

                    Normal Question

                    {
                    "tool":"none",
                    "response":"..."
                    }
                    """

    # Get the response from the AI assistant
    response = chat(
        model="llama3.2",
        messages=[
            {"role": "system", "content": prompt},
            {"role": "user", "content": question}
        ]
    )

    # answer from agent
    answer = response;

    # print final answer
    print()
    print("FINAL ANSWER:")
    print(answer.message["content"])

    # Exit the loop if the user types "exit" or "quit"
    if question.lower() in ("exit", "quit"):
        break


