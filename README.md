# Task 02 – AI Structured Output Validator

**Project:** AI Structured Output Validator  
**Language:** Python  
**AI:** OpenAI Responses API  
**Schema and validation:** Pydantic

## 1. Objective

This project converts unstructured student information into reliable, typed JSON. It demonstrates a schema, strict local validation, and a retry path when generation does not produce an acceptable result.

## 2. Requirements covered

- **Schema:** `StudentProfile` defines required fields, data types, allowed status values, and constraints.
- **Validation:** Pydantic validates the parsed result locally. Invalid JSON, missing fields, incorrect types, and out-of-range values are rejected.
- **Retry/repair:** The generation function makes up to three attempts and adds repair feedback after an unsuccessful attempt.
- **Typed result:** Successful output is returned as a `StudentProfile` object, not an unvalidated dictionary.

## 3. Project structure

```text
task02-structured-output/
├── main.py
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
└── tests/
    └── test_validation.py
```

## 4. Setup

Python 3.10 or newer is recommended.

```bash
python -m venv .venv
```

Activate the environment:

**Windows**
```bash
.venv\Scripts\activate
```

**macOS/Linux**
```bash
source .venv/bin/activate
```

Install packages:

```bash
pip install -r requirements.txt
```

Create a `.env` file by copying `.env.example`, then add your API key:

```env
OPENAI_API_KEY=your_real_api_key
OPENAI_MODEL=gpt-6.2-sol
```

Never commit `.env` or expose your API key publicly. If your API account does not offer the example model name, replace `OPENAI_MODEL` with a model available to your account that supports Structured Outputs.

## 5. Run the project

```bash
python main.py
```

The script sends sample text to the model, parses it against the Pydantic schema, performs local validation, and prints JSON only after validation succeeds.

Example shape:

```json
{
  "name": "Ajay Kumar",
  "age": 21,
  "course": "Computer Science and Engineering",
  "skills": ["Python", "SQL", "problem solving"],
  "student_status": "college"
}
```

The exact values may vary depending on the model's extraction.

## 6. Run validation tests

```bash
pip install pytest
pytest -q
```

The tests check valid JSON, incorrect data types, missing fields, and malformed JSON.

## 7. Retry and repair design

The script allows three attempts. If parsing or local validation fails, it records the failure and sends repair feedback with the next request. If all attempts fail, it raises an error instead of returning untrusted data.

**Important:** No AI system can guarantee success for every possible input or API failure. This project guarantees that it returns a `StudentProfile` only after validation succeeds; otherwise, it fails explicitly.

## 8. Key learning

I learned how to define a data contract with a schema, validate model output before using it in application code, reject malformed data, and implement a bounded retry/repair strategy.

## 9. Submission checklist

- [ ] Install dependencies and run `python main.py`.
- [ ] Run `pytest -q` and confirm all tests pass.
- [ ] Keep `.env` out of GitHub.
- [ ] Push the project to a **public** GitHub repository.
- [ ] Open the repository in a private/incognito browser window to verify public access.
- [ ] Submit the repository URL.
