
import os
import streamlit as st
from dotenv import load_dotenv
from google import genai

load_dotenv()

st.set_page_config(
    page_title="Generative AI",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 Generative AI Studio")
st.write("Your simple AI writing and learning assistant.")

API_KEY = os.getenv("GEMINI_API_KEY")

def check_text(text):
    if not text.strip():
        raise ValueError("Please enter some text.")

    if len(text) > 20000:
        raise ValueError("Text is too long. Maximum 20,000 characters.")

def build_summary_prompt(text, length):
    return f"""
    Summarize the text in {length} words.
    Use simple language.
    Keep the important facts.
    Do not add false information.

    Text:
    {text}
    """

def generate_ai(prompt, temperature=0.5):
    if not API_KEY:
        raise ValueError("Gemini API key is missing in .env")

    client = genai.Client(api_key=API_KEY)

    response = client.models.generate_content(
        model="gemini-3.5-flash",
        contents=prompt,
        config={
            "temperature": temperature,
            "max_output_tokens": 2000
        }
    )

    if not response.text:
        raise ValueError("No response received. Try again.")

    return response.text


page = st.sidebar.selectbox(
    "Choose a tool",
    [
        "Home",
        "Text Summarizer",
        "Writing Assistant",
        "Code Explainer",
        "Problem Solver",
        "Prompt Library"
    ]
)

if page == "Home":
    st.header("Welcome!")
    st.write("Choose an AI tool from the sidebar.")

    st.subheader("Available Features")

    st.write("1. Summarize long text.")
    st.write("2. Write emails and blogs.")
    st.write("3. Explain Python code.")
    st.write("4. Solve simple problems.")
    st.write("5. Explore useful prompts.")

elif page == "Text Summarizer":
    st.header("📝 AI Text Summarizer")

    text = st.text_area("Enter your text")

    length = st.selectbox(
        "Summary length",
        ["50", "100", "150", "200"]
    )

    if st.button("Summarize"):
        try:
            check_text(text)

            prompt = build_summary_prompt(text, length)
            result = generate_ai(prompt)

            st.subheader("Your Summary")
            st.write(result)

        except Exception as e:
            st.error(str(e))

elif page == "Writing Assistant":
    st.header("✍️ AI Writing Assistant")

    task = st.selectbox(
        "Choose your task",
        ["Write an Email", "Write a Blog", "Social Media Post"]
    )

    topic = st.text_area("Enter your topic or instructions")

    temperature = st.slider(
        "Creativity",
        0.0, 1.0, 0.5
    )

    if st.button("Generate"):
        try:
            check_text(topic)

            prompt = f"""
            Task: {task}
            Instructions: {topic}
            Write clearly and correctly.
            """

            result = generate_ai(prompt, temperature)

            st.subheader("Generated Content")
            st.write(result)

        except Exception as e:
            st.error(str(e))

elif page == "Code Explainer":
    st.header("💻 Code Explainer")

    code = st.text_area("Paste your Python code")

    if st.button("Explain Code"):
        try:
            check_text(code)

            prompt = f"""
            Explain this Python code in very simple words.
            Explain the important lines.
            Give one simple example.

            Code:
            {code}
            """

            result = generate_ai(prompt)

            st.subheader("Explanation")
            st.write(result)

        except Exception as e:
            st.error(str(e))

elif page == "Problem Solver":
    st.header("🧠 AI Problem Solver")

    question = st.text_area("Enter your question")

    if st.button("Solve"):
        try:
            check_text(question)

            prompt = f"""
            Solve this problem.
            Give the answer with short, numbered steps.
            Explain in simple words.
            Do not provide hidden internal reasoning.

            Question:
            {question}
            """

            result = generate_ai(prompt)

            st.subheader("Solution")
            st.write(result)

        except Exception as e:
            st.error(str(e))

elif page == "Prompt Library":
    st.header("📚 Prompt Library")

    st.write("Useful prompts for different tasks.")

    st.code(
        "Summarize this text in 100 simple words.",
        language="text"
    )

    st.code(
        "Explain this Python code line by line.",
        language="text"
    )

    st.code(
        "Write a professional email about the given topic.",
        language="text"
    )

    st.code(
        "Extract the names, dates and places from this text.",
        language="text"
    )

    st.code(
        "Classify this feedback as positive, negative or neutral.",
        language="text"
    )
