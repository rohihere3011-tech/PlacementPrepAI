from google import genai
from dotenv import load_dotenv
import streamlit as st
import os
import time

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


def ask_gemini(prompt):

    for attempt in range(3):

        try:
            response = client.models.generate_content(
                model="gemini-2.5-flash-lite",
                contents=prompt,
            )

            return response.text

        except Exception:

            if attempt < 2:
                time.sleep(3)
            else:
                st.error("⚠️ Gemini servers are busy. Please try again in a minute.")
                return None