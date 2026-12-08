import json
import os
from typing import Literal

from dotenv import load_dotenv
from openai import OpenAI
from pydantic import BaseModel, Field, ValidationError

load_dotenv()

class StudentProfile(BaseModel):
    """The exact typed structure expected from the model."""
    name: str = Field(min_length=1, max_length=80)
    age: int = Field(ge=1, le=100)
    course: str = Field(min_length=2, max_length=100)
    skills: list[str] = Field(min_length=1, max_length=10)
    student_status: Literal["school", "college", "graduated", "unknown"]

def validate_json(raw_text: str) -> StudentProfile:
    """Parse JSON and reject anything that does not match the schema."""
    data = json.loads(raw_text)
    return StudentProfile.model_validate(data)

def generate_profile(client: OpenAI, source_text: str, max_attempts: int = 3) -> StudentProfile:
    """Generate, validate, and retry with repair feedback when needed."""
    repair_feedback = ""

    for attempt in range(1, max_attempts + 1):
        prompt = f"""
Extract a student profile from the text below.
Return only data matching the StudentProfile schema.
Do not invent missing facts. Use age 18 only if age is genuinely unavailable,
and use "unknown" for student_status if it cannot be determined.
{repair_feedback}

SOURCE TEXT:
{source_text}
"""
        response = client.responses.parse(
            model=os.getenv("OPENAI_MODEL", "gpt-6.2-sol"),
            input=prompt,
            text_format=StudentProfile,
        )

        parsed = response.output_parsed
        if parsed is not None:
            # Validate again locally: application code does not blindly trust the model.
            try:
                return StudentProfile.model_validate(parsed.model_dump())
            except ValidationError as error:
                repair_feedback = f"Previous output failed local validation: {error}"
        else:
            repair_feedback = "Previous response did not contain a parsed structured result."

        print(f"Attempt {attempt}/{max_attempts} failed. Retrying...")

    raise RuntimeError(f"Could not produce valid structured data after {max_attempts} attempts.")

def main() -> None:
    if not os.getenv("OPENAI_API_KEY"):
        raise SystemExit("Missing OPENAI_API_KEY. Add it to your .env file.")

    client = OpenAI()
    sample = (
        "My name is Ajay Kumar. I am 21 years old, studying Computer Science "
        "and Engineering. I know Python, SQL, and problem solving. I am a college student."
    )

    try:
        profile = generate_profile(client, sample)
        print("\nVALIDATED JSON")
        print(profile.model_dump_json(indent=2))
        print("\nPython type:", type(profile).__name__)
    except Exception as error:
        raise SystemExit(f"Generation failed safely: {error}")

if __name__ == "__main__":
    main()
