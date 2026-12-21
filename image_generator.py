from google import genai
from dotenv import load_dotenv
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from io import BytesIO
import os
import json
import math
import textwrap

load_dotenv(Path(__file__).with_name(".env"))

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


def generate_image(image_prompt):

    prompt = f"""
    Create an educational diagram based on this material:

    {image_prompt}

    Return only valid JSON in this format:

    {{
        "title": "Topic Name",
        "steps": [
            "Concept 1",
            "Concept 2",
            "Concept 3",
            "Concept 4"
        ]
    }}

    Provide exactly four short educational labels.
    Arrange them in a meaningful learning sequence.
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
        config={"response_mime_type": "application/json"}
    )

    data = json.loads(response.text)

    img = Image.new("RGB", (1200, 900), "#EFF6FF")
    draw = ImageDraw.Draw(img)

    try:
        title_font = ImageFont.truetype("arial.ttf", 44)
        text_font = ImageFont.truetype("arial.ttf", 30)
        footer_font = ImageFont.truetype("arial.ttf", 22)
    except OSError:
        title_font = ImageFont.load_default()
        text_font = ImageFont.load_default()
        footer_font = ImageFont.load_default()

    title = "\n".join(textwrap.wrap(data["title"], 35))

    draw.multiline_text(
        (600, 70),
        title,
        fill="#172554",
        font=title_font,
        anchor="mm",
        align="center"
    )

    colors = [
        "#DDD6FE",
        "#BAE6FD",
        "#BBF7D0",
        "#FED7AA"
    ]

    positions = [
        (100, 200, 500, 400),
        (700, 200, 1100, 400),
        (700, 550, 1100, 750),
        (100, 550, 500, 750)
    ]

    for i, step in enumerate(data["steps"][:4]):

        box = positions[i]

        draw.rounded_rectangle(
            box,
            radius=30,
            fill=colors[i],
            outline="#64748B",
            width=3
        )

        x = (box[0] + box[2]) // 2
        y = (box[1] + box[3]) // 2

        label = "\n".join(textwrap.wrap(step, 22))

        draw.multiline_text(
            (x, y),
            label,
            fill="#172554",
            font=text_font,
            anchor="mm",
            align="center"
        )

    def arrow(start, end):

        draw.line(
            [start, end],
            fill="#4338CA",
            width=8
        )

        angle = math.atan2(
            end[1] - start[1],
            end[0] - start[0]
        )

        points = [
            end,
            (
                end[0] - 25 * math.cos(angle - 0.5),
                end[1] - 25 * math.sin(angle - 0.5)
            ),
            (
                end[0] - 25 * math.cos(angle + 0.5),
                end[1] - 25 * math.sin(angle + 0.5)
            )
        ]

        draw.polygon(points, fill="#4338CA")

    arrow((520, 300), (680, 300))
    arrow((900, 420), (900, 530))
    arrow((680, 650), (520, 650))

    draw.text(
        (600, 840),
        "Class Activity Designer using GenAI",
        fill="#475569",
        font=footer_font,
        anchor="mm"
    )

    buffer = BytesIO()
    img.save(buffer, format="PNG")

    return buffer.getvalue()