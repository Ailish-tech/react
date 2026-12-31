from datetime import datetime
from typing import Literal
from pydantic import BaseModel, Field

from core.llm import model


class WishSchema(BaseModel):
    """Structured schema for a JARVIS-style greeting/wish."""

    time_of_day: Literal["morning", "afternoon", "evening", "night"] = Field(
        description="Period of the day based on the current local time."
    )
    greeting: str = Field(
        description="Short, natural JARVIS-style spoken wish addressing the user as Sir, matching the day, time, and selected tone, with no markdown."
    )
    follow_up: str = Field(
        description="Brief voice-friendly question offering assistance in the same tone."
    )
    tone: Literal["formal", "energetic", "calm", "warm"] = Field(
        description="Tone suited for the current day and time (e.g., energetic in the morning, warm/calm in the evening or night)."
    )


structured_wish_llm = model.with_structured_output(WishSchema)


def create_wish(user_name: str = "Sir") -> WishSchema:
    """Generate a structured wish tailored to the current day, date, time, and tone."""
    now = datetime.now().strftime("%I:%M %p on %A, %B %d, %Y")
    prompt = (
        f"Current local date and time is {now}. "
        f"Generate a short, natural JARVIS-style wish for {user_name} tailored to this exact day and time of day. "
        "Choose the most appropriate tone (formal, energetic, calm, or warm) and make the greeting and follow_up match that tone. "
        "Keep it voice-friendly with no markdown or emojis."
    )
    return structured_wish_llm.invoke(prompt)
