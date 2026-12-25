# Generative AI Studio

A collection of practical Generative AI projects, experiments, and tools using Python and Large Language Models (LLMs).

## How It Works

Generative AI uses trained AI models to understand user input and generate new content.

This project uses the Google Gemini API to perform AI tasks.

1. The user enters text or a question.
2. The application creates a prompt based on the selected task.
3. The prompt is sent to the Gemini AI model.
4. Gemini processes the input and generates a response.
5. The application displays the result to the user.

### Main Components

- **Text Summarizer:** Makes long text shorter.
- **Writing Assistant:** Creates emails, blogs, and social media posts.
- **Code Explainer:** Explains code in simple words.
- **Problem Solver:** Helps solve problems.
- **Tokenizer Comparison:** Shows how different tokenizers split text into smaller pieces.
- **Prompt Library:** Stores useful prompts and AI personas.
- **Reasoning Demo:** Shows clear solution steps for a problem.

## Features

### 1. Generative AI Studio
- AI Text Summarizer
- Writing Assistant
- Code Explainer
- Problem Solver
- Prompt Library

### 2. Writing Assistant
- Email drafting
- Blog writing
- Social media content
- Code explanation
- Adjustable creativity using temperature control

### 3. Tokenizer Comparison
Compares three tokenization methods:
- BPE (GPT 2)
- WordPiece (BERT)
- SentencePiece (XLM RoBERTa)

### 4. Prompt Engineering
- 20 optimized prompts
- 5 AI personas:
  - AI Teacher
  - Software Developer
  - Data Scientist
  - Content Writer
  - Career Guide

### 5. AI Reasoning Demo
Demonstrates step by step problem solving using Gemini AI.

### 6. Unit Testing
Includes tests for the text summarizer using Python's `unittest` framework.

## Technologies Used

- Python
- Streamlit
- Google Gemini API
- Hugging Face Transformers
- BPE, WordPiece, SentencePiece
- Python Unittest
