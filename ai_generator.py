from google import genai
from dotenv import load_dotenv
from pathlib import Path
import os
import time
load_dotenv(Path(__file__).with_name(".env"))

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

def generate_activity(topic, class_level, subject, language):

    prompt = f"""
    You are an expert classroom activity designer.

    Topic: {topic}
    Class Level: {class_level}
    Subject: {subject}
    Language: {language}

    Generate an educational classroom activity
    using the following fixed format:

    ## 1. Local Analogy
    Explain the topic using a familiar Indian example.

    ## 2. Real-Life Example
    Provide a practical everyday example.

    ## 3. 10-Minute Classroom Activity
    Include:
    - Objective
    - Required materials
    - Introduction (2 minutes)
    - Main activity (6 minutes)
    - Conclusion (2 minutes)

    ## 4. Board Plan
    Include:
    - Topic heading
    - Important definitions
    - Key concepts
    - Diagram suggestion

    ## 5. Check Questions
    Generate exactly five questions using
    appropriate Bloom's Taxonomy levels.

    ## 6. Answer Key
    Provide answers to all five questions.

    ## 7. Educational Image Prompt
    Write a detailed prompt for an educational
    diagram explaining the topic.

    Instructions:
    - Follow the exact section headings.
    - Use simple, age-appropriate language.
    - Use the selected language.
    - Provide accurate educational information.
    - Use safe and affordable classroom materials.
    - Make the activity interactive and engaging.
    """
    for attempt in range(3):
        try:
            response = client.models.generate_content(
               models = [
                    "gemini-3.5-flash-lite",
                    "gemini-3.8-flash",
                    "gemini-helium"
                ]

            for model in models:
                try:
                   response = client.models.generate_content(
                       model=model,
                       contents=prompt
                  )

                  if response.text:
                      return response.text

        except Exception as e:
            error = str(e)

            if any(code in error for code in
                   ["429", "503", "404"]):
                continue

            raise

    raise Exception(
        "AI services are temporarily unavailable."
    )
