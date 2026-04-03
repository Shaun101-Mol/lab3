import nltk
from nltk.chat.util import Chat, reflections

pairs = [
    [
        r"I feel (.*)",
        ["Why do you feel %1?", "What is making you feel %1?"]
    ],
    [
        r"I am stressed",
        ["What is causing your stress?", "How do you deal with stress?"]
    ],
    [
        r"I need (.*)",
        ["Why do you need %1?", "Would getting %1 help you?"]
    ],
    [
        r"Because (.*)",
        ["Is that the real reason?", "What other reasons might there be?"]
    ],
    [
        r"Hello",
        ["Hi there!", "Hello! How can I help you today?"]
    ],
    [
        r"quit",
        ["Goodbye!"]
    ]
]

chatbot = Chat(pairs, reflections)

def get_eliza_response(user_input: str) -> str:
    return chatbot.respond(user_input)

if __name__ == "__main__":
    print("ELIZA Chatbot")
    print("Type 'quit' to stop.\n")
    chatbot.converse()