import google.generativeai as genai
import os

API_KEY =os.getenv("GEMINI_API_KEY")

genai.configure(api_key=API_KEY)

model = genai.GenerativeModel("gemini-2.5-flash")


def get_ai_advice(workouts, calories, water, sleep, weight):

    prompt = f"""
    You are a professional fitness coach.

    User Stats:

    Workouts: {workouts}
    Calories Burned: {calories}
    Water Intake: {water} ml
    Sleep: {sleep} hours
    Current Weight: {weight} kg

    Give:
    1. Motivation
    2. Health analysis
    3. Workout advice
    4. Water advice
    5. Sleep advice

    Keep the response under 150 words.
    """

    response = model.generate_content(prompt)

    return response.text