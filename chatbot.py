import json
import nltk
import string
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

import tkinter as tk
from tkinter import scrolledtext

# Download required NLTK data
nltk.download('punkt')
nltk.download('stopwords')

# -----------------------------
# Load FAQ Data
# -----------------------------
with open('faq_data.json', 'r') as file:
    faq_data = json.load(file)

questions = [item['question'] for item in faq_data]
answers = [item['answer'] for item in faq_data]

# -----------------------------
# Text Preprocessing
# -----------------------------
stop_words = set(stopwords.words('english'))

def preprocess(text):
    text = text.lower()

    tokens = word_tokenize(text)

    tokens = [
        word for word in tokens
        if word not in stop_words
        and word not in string.punctuation
    ]

    return " ".join(tokens)

processed_questions = [preprocess(q) for q in questions]

# TF-IDF Vectorization
vectorizer = TfidfVectorizer()
faq_vectors = vectorizer.fit_transform(processed_questions)

# -----------------------------
# Response Function
# -----------------------------
def get_response(user_query):

    processed_query = preprocess(user_query)

    query_vector = vectorizer.transform([processed_query])

    similarity = cosine_similarity(
        query_vector,
        faq_vectors
    )

    best_match_index = similarity.argmax()

    best_score = similarity[0][best_match_index]

    if best_score > 0.3:
        return answers[best_match_index]
    else:
        return "Sorry, I couldn't find a matching answer."

# -----------------------------
# GUI Functions
# -----------------------------
def send_message():

    user_message = entry.get()

    if not user_message.strip():
        return

    chat_area.insert(tk.END, f"\nYou: {user_message}\n")

    response = get_response(user_message)

    chat_area.insert(tk.END, f"Bot: {response}\n")

    entry.delete(0, tk.END)

# -----------------------------
# GUI Window
# -----------------------------
root = tk.Tk()
root.title("FAQ Chatbot")
root.geometry("600x500")

chat_area = scrolledtext.ScrolledText(
    root,
    wrap=tk.WORD,
    width=70,
    height=25
)

chat_area.pack(pady=10)

entry = tk.Entry(
    root,
    width=50,
    font=("Arial", 12)
)

entry.pack(pady=10)

send_button = tk.Button(
    root,
    text="Send",
    command=send_message
)

send_button.pack()

root.mainloop()