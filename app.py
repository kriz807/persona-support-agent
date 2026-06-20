import streamlit as st
from dotenv import load_dotenv
from google import genai
import os

from rag import retrieve_context
from persona_detector import detect_persona

load_dotenv()

print("GOOGLE_API_KEY =", os.getenv("GOOGLE_API_KEY"))
print("GEMINI_API_KEY =", os.getenv("GEMINI_API_KEY"))

client = genai.Client(
    api_key=os.getenv("GOOGLE_API_KEY")
)

st.title("Persona-Based Support Agent")

query = st.text_area("Ask a question")

if st.button("Submit"):

    persona = detect_persona(query)

    context = retrieve_context(query)

    prompt = f"""
    Persona: {persona}

    Context:
    {context}

    User Question:
    {query}

    Answer according to the persona.
    """

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    st.subheader("Detected Persona")
    st.write(persona)

    st.subheader("Response")
    st.write(response.text)

    if persona == "Frustrated User":
        st.warning(
            "Escalation Recommended: User appears frustrated."
        )