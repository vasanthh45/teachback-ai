# 🎓 TeachBack AI

> An AI-powered learning assistant that helps students learn a concept, explain it in their own words, evaluate their understanding, compare confidence with demonstrated understanding, and practice the concepts they need to strengthen.

## 📌 Overview

TeachBack AI is a learning assistant built around the **teach-back learning approach**.

Instead of only reading an AI-generated explanation, the learner is asked to explain the concept back in their own words. The AI then evaluates the explanation based on technical understanding and identifies areas that need improvement.

The application creates a simple learning loop:

**Learn → Teach Back → Evaluate → Confidence Check → Practice**

---

## 🎯 Problem

When students use AI learning tools, they can easily read an explanation and feel that they understand a topic without actually being able to explain it themselves.

TeachBack AI addresses this by making the learner actively explain what they learned and then using AI to evaluate their understanding.

---

## 💡 Solution

TeachBack AI provides a guided learning workflow:

1. The learner selects a topic and difficulty level.
2. AI generates a simple lesson.
3. The learner explains the concept in their own words.
4. AI evaluates their technical understanding.
5. The learner rates their confidence.
6. AI compares confidence with demonstrated understanding.
7. AI generates personalized practice questions based on the evaluation.

---

## ✨ Features

### 📚 AI-Generated Lessons

Generates a simple and practical explanation based on:

- Selected topic
- Beginner or Intermediate level
- Simple definition
- Main idea
- Example
- Real-world use case

### 🧠 Teach Back

The learner explains the concept in their own words instead of simply consuming the lesson.

### 📊 Understanding Evaluation

Gemini evaluates the learner's explanation and provides:

- Understanding score
- What the learner understood
- Important concepts missed
- One practical improvement suggestion

The evaluation focuses on **technical understanding**, not grammar or writing style.

### 🧠 Confidence Check

The learner gives a confidence rating from **1 to 5**.

The AI compares:

**Self-reported confidence ↔ Demonstrated understanding**

This helps identify whether the learner may be under-confident, well matched, or over-confident.

### 🎯 Personalized Practice

The AI generates two short practice questions based on the learner's evaluation.

The questions focus on concepts that need strengthening.

---

## 🔄 Application Flow

```text
                 ┌──────────────────┐
                 │   Choose Topic   │
                 │   + Difficulty   │
                 └────────┬─────────┘
                          │
                          ▼
                 ┌──────────────────┐
                 │    AI Lesson    │
                 └────────┬─────────┘
                          │
                          ▼
                 ┌──────────────────┐
                 │   Teach Back    │
                 │ Student explains│
                 └────────┬─────────┘
                          │
                          ▼
                 ┌──────────────────┐
                 │  AI Evaluation  │
                 │   Score + Gaps  │
                 └────────┬─────────┘
                          │
                          ▼
                 ┌──────────────────┐
                 │ Confidence Check│
                 └────────┬─────────┘
                          │
                          ▼
                 ┌──────────────────┐
                 │  Personalized   │
                 │     Practice    │
                 └──────────────────┘
```

---

## 🤖 How AI Is Used

Google Gemini is used for the core intelligent parts of the application.

### 1. Lesson Generation

The application sends the selected topic and learner level to Gemini.

Gemini generates a structured lesson containing:

- Definition
- Main idea
- Example
- Real-world use case

### 2. Understanding Evaluation

The student's explanation is sent to Gemini together with the topic.

The model evaluates whether the learner understands the important core concepts.

### 3. Confidence Analysis

The student's confidence rating and AI evaluation are provided to Gemini.

The model compares the two and gives mentor feedback.

### 4. Personalized Practice

The topic and evaluation are provided to Gemini.

The model generates practice questions focused on areas that need improvement.

---

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Application logic |
| Streamlit | Web interface |
| Google Gemini API | AI lesson generation, evaluation, confidence analysis and practice generation |
| google-genai | Gemini API integration |
| Git & GitHub | Version control and project hosting |

---

## 🔐 API Key Security

The Gemini API key is accessed through an environment variable:

```python
api_key = os.getenv("GEMINI_API_KEY")
```

The API key is not hardcoded in the application.

The project also uses `.gitignore` to prevent secret files and local environment files from being committed.

---

## 🚀 Running the Project Locally

### 1. Clone the repository

```bash
git clone https://github.com/vasanthh45/teachback-ai.git
cd teachback-ai
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

#### Windows PowerShell

```powershell
.
env\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Set the Gemini API key

In PowerShell:

```powershell
$env:GEMINI_API_KEY="YOUR_API_KEY"
```

Do not commit the API key to GitHub.

### 6. Run the application

```bash
streamlit run app.py
```

The application will open in the browser.

---

## 📁 Project Structure

```text
teachback-ai/
│
├── app.py
├── requirements.txt
├── .gitignore
└── README.md
```

---

## 🧪 Example Learning Flow

A learner can enter:

```text
Topic: Binary Search
Level: Beginner
```

The application generates a lesson.

The learner then explains Binary Search in their own words.

For example, the learner may understand that Binary Search works on sorted data but forget that the search space is repeatedly divided in half.

TeachBack AI can identify that missing concept and generate practice questions focused on it.

---

## 🎓 Learning Philosophy

TeachBack AI is based on a simple principle:

> If you can explain a concept in your own words, you have a better indication of whether you actually understand it.

The application therefore focuses not only on **learning**, but also on **demonstrating understanding**.

---

## ⚠️ Limitations

- The quality of evaluation depends on the quality of the learner's explanation and the AI response.
- The application currently focuses on text-based learning and evaluation.
- It does not replace a teacher or subject-matter expert.
- Practice questions are generated dynamically by the AI.

---

## 🔮 Future Scope

Possible future improvements could include:

- Progress tracking across multiple learning sessions
- More detailed practice and answer evaluation
- Support for additional learning formats
- Persistent learner profiles
- Topic-wise learning history

---

## 👨‍💻 Author

Vasanth

Built as an AI-native learning assistant project using Python, Streamlit, and Google Gemini.
