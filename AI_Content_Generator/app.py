
import os

import streamlit as st
from dotenv import load_dotenv
from google import genai

load_dotenv()

st.set_page_config(
    page_title="AI Content Creator",
    page_icon="✨",
    layout="centered"
)

st.title("✨ AI Content Creator")
st.write(
    "Generate social media posts, emails, "
    "blogs and captions with AI."
)

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    st.error("Please add GEMINI_API_KEY to your .env file.")
    st.stop()

client = genai.Client(api_key=api_key)

content_type = st.selectbox(
    "Select content type",
    [
        "LinkedIn Post",
        "Email",
        "Blog Content",
        "Instagram Caption",
        "Twitter/X Post"
    ]
)

topic = st.text_input(
    "Enter your topic",
    placeholder="Example: Importance of AI in education"
)

audience = st.text_input(
    "Target audience",
    placeholder="Example: College students"
)

tone = st.selectbox(
    "Choose tone",
    ["Professional", "Friendly", "Creative", "Informative"]
)

if st.button("Generate Content", type="primary"):
    if not topic.strip():
        st.warning("Please enter a topic first.")
    else:
        prompt = f"""
        You are a professional content creator.

        Create a {content_type} about: {topic}
        Target audience: {audience or "General audience"}
        Tone: {tone}

        Requirements:
        - Make the content useful and engaging.
        - Follow the normal format for this content type.
        - Use clear language.
        - Do not invent facts or statistics.
        """

        try:
            with st.spinner("Generating content..."):
                response = client.models.generate_content(
                    model="gemini-3.8-flash",
                    contents=prompt
                )

            result = response.text

            if result:
                st.subheader("Generated Content")
                st.text_area(
                    "Your content",
                    value=result,
                    height=300
                )
                st.download_button(
                    "Download Content",
                    data=result,
                    file_name="generated_content.txt",
                    mime="text/plain"
                )
            else:
                st.error("No text was returned. Try again.")

        except Exception as e:
            st.error(
                "Content generation failed. "
                "Check your API key, model availability, "
                "internet connection and API quota."
            )
            st.caption(str(e))
