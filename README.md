# Equipment Complaint Triager

## Overview
A CLI-based AI application that converts unstructured hospital equipment complaints into structured and validated JSON using the Groq LLM API.

## Features
- Converts free-text complaints into structured JSON.
- Extracts equipment name, urgency, hospital, and next action.
- Uses Pydantic for output validation.
- Retries once when the generated output is invalid.
- Supports two prompt versions (v1 and v2).
- Includes few-shot examples and basic prompt-injection protection.
- Evaluates the system using 20 test complaints.

## Project Structure
```text
day_5/
├── prompts/
│   ├── prompt_v1.txt
│   └── prompt_v2.txt
├── main.py
├── models.py
├── evaluate.py
├── accuracy.csv
├── README.md
├── .env
└── .gitignore
```

## Technologies Used
- Python
- Groq API
- Pydantic
- Python-dotenv
- CSV

## How to Run

1. Install dependencies:
   `uv sync`

2. Add your Groq API key to `.env`:
   `GROQ_API_KEY=your_api_key`

3. Run the complaint triager:
   `uv run python main.py`

4. Run the evaluation:
   `uv run python evaluate.py`

## Output Schema
Each complaint is converted into JSON containing:

- `equipment`
- `urgency`
- `hospital`
- `next_action`

Urgency levels: Low, Medium, High, Critical.

## Evaluation Results

- Test samples: 20
- Equipment accuracy: 85%
- Urgency accuracy: 85%
- Hospital accuracy: 100%
- Next-action manual review: 100%
- Overall four-field accuracy: 92.5%

The overall figure combines three exact-match fields with a manually reviewed next-action field.

## Learning Outcomes
- Structured JSON generation
- Pydantic schema validation
- Few-shot prompt engineering
- Prompt versioning
- Basic prompt-injection handling
- Retry handling for invalid model output
- Evaluation using CSV and accuracy metrics

## Note
This project is a demonstration of administrative complaint classification. Generated urgency levels and actions require appropriate human review and must not be used as clinical instructions.

## Day 5 Submission

Project completed as part of the Agentic AI Internship.

GitHub workflow: Feature branch and pull request.
