
import re
import random
from datetime import datetime

RULES = [
    (r'\b(hi|hello|hey)\b',         ["Hey!", "Hello!", "Hi there!"]),
    (r'\b(bye|goodbye)\b',          ["Bye!", "See ya!", "Take care!"]),
    (r'thank',                       ["You're welcome!", "Happy to help!"]),
    (r'how are you',                 ["I'm good, thanks!", "Doing great!"]),
    (r'your name|who are you',       ["I'm RuleBot!", "Call me RuleBot."]),
    (r'joke',                        ["Why do programmers prefer dark mode? Light attracts bugs!"]),
    (r'\btime\b',                    [f"It's {datetime.now().strftime('%I:%M %p')}."]),
    (r'date|today',                  [f"Today is {datetime.now().strftime('%A, %B %d %Y')}."]),
    (r'help|what can you do',        ["I can chat, tell jokes, and share the time — using simple rules!"]),
]

FALLBACKS = ["Hmm, not sure about that.", "Try asking something else!", "I didn't catch that."]

def get_response(user_input):
    text = user_input.lower()
    for pattern, responses in RULES:
        if re.search(pattern, text):
            return random.choice(responses)
    return random.choice(FALLBACKS)

print("RuleBot: Hi! Type 'quit' to exit.\n")
while True:
    user = input("You: ").strip()
    if not user:
        continue
    if user.lower() in ('quit', 'exit'):
        print("RuleBot: Bye!")
        break
    print(f"RuleBot: {get_response(user)}\n")
