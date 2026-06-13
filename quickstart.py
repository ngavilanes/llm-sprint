import requests
import json

url = "http://localhost:1234/api/v1/chat"

data = {
    "model": "google/gemma-4-e4b",
    "stream": True,
    "temperature": 0.7,
    "max_output_tokens": 1024
}
messages = []

while True:
    prompt = input("You: ")
    print(f"input: {prompt}")
    
    if prompt == "exit":
        break
    messages.append({"text": prompt})
    data["input"] = messages
    response = requests.post(url, json=data, stream=True)
    for line in response.iter_lines():
        if not line:
            continue

        line = line.decode("utf-8")

        if line.startswith("data:"):
            payload = line[len("data:"):].strip()
            try:
                event = json.loads(payload)
            except json.JSONDecodeError:
                continue

            event_type = event.get("type")

            if event_type == "message.delta":
                print(event.get("content", ""), end="", flush=True)
            elif event_type == "message.end":
                print()  # newline when message finishes
            elif event_type == "error":
                print(f"\nError: {event.get('message')}")
            elif event_type == "chat.end":
                stats = event.get("stats", {})
                print(f"\n[{stats.get('total_output_tokens')} tokens @ {stats.get('tokens_per_second', 0):.1f} tok/s]")
