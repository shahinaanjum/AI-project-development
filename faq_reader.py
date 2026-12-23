print("===== COLLEGE FAQ CHATBOT =====")
print("Ask me anything about the college!")
print("Type 'bye' to exit.\n")

# Read FAQ file
faq = {}

with open("faq.md", "r") as file:
    for line in file:
        if ":" in line:
            key, value = line.strip().split(":", 1)
            faq[key.lower()] = value.strip()

# Chatbot
while True:

    question = input("You: ").lower()

    if question == "bye":
        print("Bot: Thank you! Have a nice day.")
        break

    found = False

    for key in faq:
        if key in question:
            print("Bot:", faq[key])
            found = True
            break

    if not found:
        print("Bot: Sorry, I don't have an answer. Please contact the college office.")