# import streamlit as st
# import os
# from src.langgraphagent.ui.uiconfigfile import Config

# class LoadStreamlitUI:
#     def __init__(self):
#         self.config = Config()
#         self.user_controls = {}

#     def load_streamlit_ui(self):
#         st.set_page_config(page_title=self.config.get_page_title(), layout="wide")
#         st.header(self.config.get_page_title())

#         with st.sidebar:
#             # Get config options
#             llm_options = self.config.get_llm_options()
#             usecase_options = self.config.get_usecase_options()

#             # 🔹 LLM Selection
#             self.user_controls["selected_llm"] = st.selectbox("Select LLM", llm_options)

#             # 🔹 Dynamic model + API key based on LLM
#             if self.user_controls["selected_llm"] == 'OpenAI':
#                 model_options = self.config.get_openai_model_options()
#                 self.user_controls["selected_OpenAI_model"] = st.selectbox("Select Model", model_options)
#                 self.user_controls["OpenAI_API_KEY"] = st.text_input("OpenAI API Key", type="password")

#             elif self.user_controls["selected_llm"] == 'Groq':
#                 model_options = self.config.get_groq_model_options()
#                 self.user_controls["selected_Groq_model"] = st.selectbox("Select Model", model_options)
#                 self.user_controls["GROQ_API_KEY"] = st.text_input("Groq API Key", type="password")

#             # 🔹 Usecase selection
#             self.user_controls["selected_usecase"] = st.selectbox("Select Usecase", usecase_options)

#             # 🔹 If selected usecase requires Tavily
#             if self.user_controls["selected_usecase"] in ["Chatbot With Web", "AI News"]:
#                 self.user_controls["TAVILY_API_KEY"] = st.text_input("Tavily API Key", type="password")

#                 # Set environment and warn if missing
#                 if self.user_controls["TAVILY_API_KEY"]:
#                     os.environ["TAVILY_API_KEY"] = self.user_controls["TAVILY_API_KEY"]
#                     st.session_state["TAVILY_API_KEY"] = self.user_controls["TAVILY_API_KEY"]
#                 else:
#                     st.warning("⚠️ Please enter your Tavily API key to proceed. Don't have one? Visit: https://app.tavily.com/home")

#             # 🔹 Additional options for AI News usecase
#             if self.user_controls["selected_usecase"] == "AI News":
#                 st.subheader("📰 AI News Explorer")

#                 time_frame = st.selectbox(
#                     "📅 Select Time Frame",
#                     ["Daily", "Weekly", "Monthly"],
#                     index=0
#                 )

#                 if st.button("🔍 Fetch Latest AI News", use_container_width=True):
#                     st.session_state["IsFetchButtonClicked"] = True
#                     st.session_state["timeframe"] = time_frame

#         return self.user_controls

import streamlit as st
import os
from src.langgraphagent.ui.uiconfigfile import Config

class LoadStreamlitUI:
    def __init__(self):
        self.config = Config()
        self.user_controls = {}

    def load_streamlit_ui(self):
        st.set_page_config(page_title=self.config.get_page_title(), layout="wide")
        st.header(self.config.get_page_title())

        # ✅ Ensure session keys always exist
        if "IsFetchButtonClicked" not in st.session_state:
            st.session_state["IsFetchButtonClicked"] = False
        if "timeframe" not in st.session_state:
            st.session_state["timeframe"] = ""

        with st.sidebar:
            # Get config options
            llm_options = self.config.get_llm_options()
            usecase_options = self.config.get_usecase_options()

            # 🔹 LLM Selection
            self.user_controls["selected_llm"] = st.selectbox("Select LLM", llm_options)

            # 🔹 Dynamic model + API key based on LLM
            if self.user_controls["selected_llm"] == 'OpenAI':
                model_options = self.config.get_openai_model_options()
                self.user_controls["selected_OpenAI_model"] = st.selectbox("Select Model", model_options)
                self.user_controls["OpenAI_API_KEY"] = st.text_input("OpenAI API Key", type="password")

            elif self.user_controls["selected_llm"] == 'Groq':
                model_options = self.config.get_groq_model_options()
                self.user_controls["selected_Groq_model"] = st.selectbox("Select Model", model_options)
                self.user_controls["GROQ_API_KEY"] = st.text_input("Groq API Key", type="password")

            # 🔹 Usecase selection
            self.user_controls["selected_usecase"] = st.selectbox("Select Usecase", usecase_options)

            # 🔹 If selected usecase requires Tavily
            if self.user_controls["selected_usecase"] in ["Chatbot With Web", "AI News"]:
                self.user_controls["TAVILY_API_KEY"] = st.text_input("Tavily API Key", type="password")

                if self.user_controls["TAVILY_API_KEY"]:
                    os.environ["TAVILY_API_KEY"] = self.user_controls["TAVILY_API_KEY"]
                    st.session_state["TAVILY_API_KEY"] = self.user_controls["TAVILY_API_KEY"]
                else:
                    st.warning("⚠️ Please enter your Tavily API key to proceed. Don't have one? Visit: https://app.tavily.com/home")

            # 🔹 Additional options for AI News usecase
            if self.user_controls["selected_usecase"] == "AI News":
                st.subheader("📰 AI News Explorer")

                time_frame = st.selectbox(
                    "📅 Select Time Frame",
                    ["Daily", "Weekly", "Monthly"],
                    index=0
                )

                # ✅ Persist the button click
                if st.button("🔍 Fetch Latest AI News", use_container_width=True):
                    st.session_state["IsFetchButtonClicked"] = True
                    st.session_state["timeframe"] = time_frame

        return self.user_controls
