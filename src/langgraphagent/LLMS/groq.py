import os
import streamlit as st
from langchain_groq import ChatGroq  # ✅ Make sure you installed this: pip install langchain-groq

class GroqLLM:
    def __init__(self, user_controls_input):
        self.user_controls_input = user_controls_input

    def get_llm_model(self):
        try:
            groq_api_key = self.user_controls_input["GROQ_API_KEY"]
            selected_groq_model = self.user_controls_input["selected_Groq_model"]

            if groq_api_key == '' and os.environ.get("GROQ_API_KEY", '') == '':
                st.error("Please Enter the GROQ API KEY")

            # ✅ LangChain-compatible LLM (supports .invoke())
            llm = ChatGroq(model=selected_groq_model, api_key=groq_api_key)

        except Exception as e:
            raise ValueError(f"Error Occurred With Exception : {e}")

        return llm
