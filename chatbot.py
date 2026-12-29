import requests

print("Chatbot: Hi! Ask me about any topic.")
print("chatbot: Type 'bye' to exit.")

while True:
    message = input("You: ").lower().strip()

    if message == "hello":
        print("Chatbot: Hi!")

    elif message == "how are you":
        print("Chatbot: I'm fine, thanks!")

    elif message == "bye":
        print("Chatbot: Goodbye!")
        break

    else:
        try:
            url = "https://en.wikipedia.org/w/api.php"

            params = {
                "action": "query",
                "titles": message,
                "prop": "extracts",
                "exintro": 1,
                "explaintext": 1,
                "exsentences": 1,
                "redirects": 1,
                "format": "json"
            }

            response = requests.get(
                url,
                params=params,
                headers={"User-Agent": "StudentChatbot/1.0"},
                timeout=10
            )
            response.raise_for_status()

            pages = response.json()["query"]["pages"]
            page = next(iter(pages.values()))

            print("Chatbot:", page.get("extract") or "Topic not found.")

        except (requests.RequestException, ValueError, KeyError):
            print("Chatbot: Could not retrieve Wikipedia information.")