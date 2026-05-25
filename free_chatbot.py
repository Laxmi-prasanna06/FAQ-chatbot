from sentence_transformers import SentenceTransformer, util

# Load AI model
model = SentenceTransformer('all-MiniLM-L6-v2')

# FAQ data
faqs = [
    ("What is your name?", "I am an AI chatbot."),
    ("How can I track my order?", "Use tracking ID on website."),
    ("What is return policy?", "Return within 7 days."),
    ("How to contact support?", "Email or call support team."),
    ("What are your working hours?", "We are available 24/7.")
]

questions = [q for q, a in faqs]
answers = [a for q, a in faqs]

# Convert questions to embeddings
question_embeddings = model.encode(questions, convert_to_tensor=True)

print("AI FAQ Chatbot Ready! Type 'exit' to stop.\n")

while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        break

    user_embedding = model.encode(user_input, convert_to_tensor=True)

    scores = util.cos_sim(user_embedding, question_embeddings)

    index = scores.argmax()

    print("Bot:", answers[index])