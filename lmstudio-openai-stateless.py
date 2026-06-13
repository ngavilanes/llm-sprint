from openai import OpenAI

client = OpenAI(base_url="http://localhost:1234/v1", api_key="lm-studio")

messages = []
while True:
    userInput = input("You: ")
    if userInput.lower() in ["quit", "exit"]:
        break

    messages.append({"role": "user", "content": userInput})

    stream = client.chat.completions.create(
        model="google/gemma-4-e4b",
        messages = messages,
        stream=True,
        temperature=0.7,
    )

    print("Assistant: ", end="", flush=True)
    
    response = ""
    for chunk in stream:
        delta = chunk.choices[0].delta.content
        if delta:
            print(delta, end="", flush=True)
            response += delta

    messages.append({"role": "assistant", "content": response})
    print()

