from openai import OpenAI

client = OpenAI(base_url="http://localhost:1234/v1", api_key="lm-studio")

messages = [
    {"role": "system", "content": "You are a career coach. Provide helpful advice and guidance."},
]

print("Assistant: Hello! How can I help you with your career?")

try:
    while True:
        
        userInput = input("You: ")
        if userInput.lower() in ["quit", "exit"]:
            break
        
        if userInput.lower().strip() == "":
            print("Assistant: It doesn't seem like you inputted anything. Please try again.")
            continue
        
        

        messages.append({"role": "user", "content": userInput})
        try:
            stream = client.chat.completions.create(
                model="google/gemma-4-e4b",
                messages = messages,
                stream=True,
                temperature=0.7,
            )
        except Exception as e: 
            print(f"\nAssistant: An error occurred: {e}")
            continue

        print("Assistant: ", end="", flush=True)
        
        response = ""
        for chunk in stream:
            delta = chunk.choices[0].delta.content
            if delta:
                print(delta, end="", flush=True)
                response += delta

        messages.append({"role": "assistant", "content": response})
        print()
        
except KeyboardInterrupt:
    print("\nAssistant: Goodbye!")

except Exception as e:
    print(f"\nAssistant: An error occurred: {e}")
