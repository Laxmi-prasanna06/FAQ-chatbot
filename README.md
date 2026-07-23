# 🤖 FAQ Chatbot using NLP

A simple and interactive FAQ Chatbot built with Python, Flask, NLTK, and Scikit-learn. The chatbot uses Natural Language Processing (NLP) and Cosine Similarity to understand user queries and return the most relevant answer from a predefined FAQ dataset.

---

## 📌 Features

* 💬 Interactive chatbot interface
* 🧠 NLP-based text preprocessing
* 🔍 FAQ matching using TF-IDF and Cosine Similarity
* 🌐 Modern web interface using Flask
* ⚡ Fast and lightweight
* 📱 Easy to customize with your own FAQs

---

## 🛠️ Technologies Used

* **Python**
* **Flask**
* **NLTK**
* **Scikit-learn**
* **HTML**
* **CSS**
* **JavaScript**

---

## 📂 Project Structure

```text
faq-chatbot/
│── data/
│   └── faqs.json
│── static/
│   └── style.css
│── templates/
│   └── index.html
│── preprocess.py
│── similarity.py
│── chatbot.py
│── app.py
│── README.md
```

---

## ⚙️ Installation

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/your-username/faq-chatbot.git
cd faq-chatbot
```

### 2️⃣ Install Required Libraries

```bash
python -m pip install flask nltk scikit-learn
```

### 3️⃣ Download NLTK Resources

Open Python:

```bash
python
```

Run:

```python
import nltk
nltk.download('punkt')
nltk.download('punkt_tab')
nltk.download('stopwords')
exit()
```

### 4️⃣ Run the Application

```bash
python app.py
```

Open your browser and visit:

```
http://127.0.0.1:5000/
```

---

## 💡 How It Works

1. Loads the FAQ dataset from `faqs.json`
2. Cleans and preprocesses the text using NLTK
3. Converts questions into TF-IDF vectors
4. Calculates Cosine Similarity between the user's question and stored FAQs
5. Returns the most relevant answer through the chatbot interface

---

## 📸 Sample Questions

* What is your name?
* How are you?
* What is Python?
* What is your return policy?
* How can I contact support?

---

## 🚀 Future Enhancements

* 🎤 Voice input and speech output
* 🌍 Multi-language support
* 🤖 AI-powered responses using Large Language Models
* 💾 Database integration
* 📱 Fully responsive mobile design

---

## 👩‍💻 Author

*Mandati Laxmi Prasanna*
