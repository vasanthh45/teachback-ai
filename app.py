import os
import streamlit as st
from google import genai

# -----------------------------
# Page configuration
# -----------------------------
st.set_page_config(
    page_title="TeachBack AI",
    page_icon="🎓",
    layout="centered"
)

# -----------------------------
# Gemini setup
# -----------------------------
api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

# -----------------------------
# App title
# -----------------------------
st.title("🎓 TeachBack AI")

st.write(
    "Learn a concept, explain it in your own words, "
    "and discover what you really understand."
)

st.divider()

# -----------------------------
# Stage 1: Learn
# -----------------------------
st.subheader("1. Choose what you want to learn")

topic = st.text_input(
    "Enter a topic",
    placeholder="e.g., Python Lists"
)

level = st.selectbox(
    "Choose your level",
    ["Beginner", "Intermediate"]
)

if st.button("🚀 Start Learning", type="primary"):

    if not topic.strip():
        st.warning("Please enter a topic first.")

    else:

        prompt = f"""
You are a friendly technical mentor.

Teach the following topic to a {level.lower()} learner.

Topic: {topic}

Explain it in a simple and practical way.

Include:
1. A simple definition
2. The main idea
3. One small example
4. One real-world use case

Avoid unnecessary advanced details.
Make the explanation easy for a student to understand.
"""

        with st.spinner("Preparing your lesson..."):

            try:
                response = client.models.generate_content(
                    model="gemini-3.5-flash-lite",
                    contents=prompt
                )

                st.session_state["topic"] = topic
                st.session_state["lesson"] = response.text

            except Exception:
                st.error(
                    "I couldn't generate the lesson right now. "
                    "Please try again."
                )


# -----------------------------
# Display lesson
# -----------------------------
if "lesson" in st.session_state:

    st.divider()

    st.subheader("📚 Your Lesson")

    st.markdown(st.session_state["lesson"])

    st.divider()

    # -----------------------------
    # Stage 2: Teach Back
    # -----------------------------
    st.subheader("🧠 2. Teach It Back")

    st.write(
        "Now explain the concept in your own words. "
        "Don't worry about using technical language."
    )

    explanation = st.text_area(
        "Your explanation",
        placeholder="Explain what you learned...",
        height=180
    )

    if st.button("🔍 Evaluate My Explanation", type="primary"):

        if not explanation.strip():

            st.warning("Please explain the concept first.")

        else:

            topic = st.session_state["topic"]

            evaluation_prompt = f"""
You are a technical mentor evaluating a student's understanding.

Topic: {topic}

The student was given a beginner-level lesson on this topic.

Student explanation:
{explanation}

Evaluate whether the student understood the core concepts covered
in a beginner lesson.

Important:
- Do not penalize the student for not mentioning every possible fact.
- Only identify a concept as missed if it is an important core concept
  that should reasonably be understood at this level.
- Do not judge grammar, vocabulary, or writing style.
- Focus only on technical understanding.

Return:

## Understanding Score
Give a score from 1 to 10.

## What You Understood
List 2 or 3 concepts the student explained correctly.

## What You Missed
List only important core concepts that are missing or incorrect.
If nothing important is missing, say so.

## One Thing to Improve
Give one practical suggestion.

Be concise, encouraging, and specific.
"""

            with st.spinner("Evaluating your understanding..."):

                try:
                    evaluation = client.models.generate_content(
                        model="gemini-3.5-flash-lite",
                        contents=evaluation_prompt
                    )

                    st.session_state["evaluation"] = evaluation.text

                except Exception:
                    st.error(
                        "I couldn't evaluate your explanation right now. "
                        "Please try again."
                    )


    # -----------------------------
    # Display evaluation
    # -----------------------------
    if "evaluation" in st.session_state:

        st.divider()

        st.subheader("📊 Your Understanding")

        st.markdown(st.session_state["evaluation"])

        st.success(
    "Great! Let's strengthen your understanding with targeted practice."
)

        # -----------------------------
        # Confidence Check
        # -----------------------------
        st.subheader("🧠 Confidence Check")

        st.write(
            "How confident are you about your understanding of this topic?"
        )

        confidence = st.slider(
            "Your confidence",
            min_value=1,
            max_value=5,
            value=3,
            help="1 = Not confident, 5 = Very confident"
        )

        if st.button("📊 Compare My Confidence"):

            topic = st.session_state["topic"]
            evaluation = st.session_state["evaluation"]

            confidence_prompt = f"""
You are a technical mentor.

Topic:
{topic}

Student's self-rated confidence:
{confidence}/5

AI evaluation of the student's understanding:
{evaluation}

Compare the student's confidence with their actual demonstrated
understanding.

Return exactly:

## Confidence vs Understanding

**Confidence:** {confidence}/5

Briefly explain whether the student's confidence appears:
- Lower than their understanding
- Well matched with their understanding
- Higher than their demonstrated understanding

## Mentor Feedback

Give one short, practical sentence explaining what the student
should do next.

Do not judge grammar or writing style.
Focus only on technical understanding.
Be encouraging and concise.
"""

            with st.spinner("Comparing your confidence..."):

                try:
                    confidence_result = client.models.generate_content(
                        model="gemini-3.5-flash-lite",
                        contents=confidence_prompt
                    )

                    st.session_state["confidence_result"] = confidence_result.text

                except Exception:
                    st.error(
                        "I couldn't compare your confidence right now. "
                        "Please try again."
                    )

        # -----------------------------
        # Display confidence result
        # -----------------------------
        if "confidence_result" in st.session_state:

            st.markdown(
                st.session_state["confidence_result"]
            )

        # -----------------------------
        # Stage 3: Personalized Practice
        # -----------------------------
        st.subheader("🎯 3. Strengthen Your Understanding")

        st.write(
            "Practice questions are generated based on your evaluation."
        )

        if st.button("🧩 Generate Practice Questions"):

            topic = st.session_state["topic"]
            evaluation = st.session_state["evaluation"]

            practice_prompt = f"""
You are a technical mentor helping a student practice.

Topic:
{topic}

Student evaluation:
{evaluation}

Create exactly 2 short practice questions.

Focus especially on important concepts the student
needs to strengthen.

Rules:
- Keep the questions beginner-friendly.
- Make them different from the original lesson.
- Include at least one practical question.
- Do not provide the answers.
- Keep each question concise.

Format:

## Question 1
...

## Question 2
...
"""

            with st.spinner("Creating personalized practice..."):

                try:
                    practice = client.models.generate_content(
                        model="gemini-3.5-flash-lite",
                        contents=practice_prompt
                    )

                    st.session_state["practice"] = practice.text

                except Exception:
                    st.error(
                        "I couldn't create practice questions right now. "
                        "Please try again."
                    )

        # -----------------------------
        # Display practice
        # -----------------------------
        if "practice" in st.session_state:

            st.divider()

            st.subheader("📝 Your Personalized Practice")

            st.markdown(
                st.session_state["practice"]
            )

            st.info(
                "Try answering these questions yourself before looking for help."
            )