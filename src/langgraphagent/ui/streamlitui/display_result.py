import os
import tempfile
import streamlit as st
from langchain_core.messages import HumanMessage, AIMessage, ToolMessage


class DisplayResultStreamlit:
    def __init__(self, usecase, graph, user_message):
        self.usecase = usecase
        self.graph = graph
        self.user_message = user_message

    def display_result_on_ui(self):
        usecase = self.usecase
        graph = self.graph
        user_message = self.user_message

        # 🔹 Basic Chatbot
        if usecase == "Basic Chatbot":
            for event in graph.stream({"messages": ("user", user_message)}):
                for value in event.values():
                    with st.chat_message("user"):
                        st.write(user_message)
                    with st.chat_message("assistant"):
                        st.write(value["messages"].content)

        # 🔹 Chatbot With Web
        elif usecase == "Chatbot With Web":
            initial_state = {"messages": [user_message]}
            res = graph.invoke(initial_state)
            for message in res["messages"]:
                if isinstance(message, HumanMessage):
                    with st.chat_message("user"):
                        st.write(message.content)
                elif isinstance(message, ToolMessage):
                    with st.chat_message("ai"):
                        st.write("Tool Call Start")
                        st.write(message.content)
                        st.write("Tool Call End")
                elif isinstance(message, AIMessage) and message.content:
                    with st.chat_message("assistant"):
                        st.write(message.content)
          # 🔹 AI News
        elif usecase == "AI News":
            frequency = self.user_message.strip().lower()
            with st.spinner(f"Fetching {frequency.capitalize()} AI News... ⏳"):
                # ✅ Properly structured message dict
                result = graph.invoke({
                    "messages": [
                        {"role": "user", "content": frequency}
                    ]
                })

                try:
                    # ✅ Extract summary directly from LangGraph result
                    summary = None
                    if isinstance(result, dict):
                        summary = (
                            result.get("summary")
                            or result.get("state", {}).get("summary")
                            or result.get("values", {}).get("summary")
                        )

                    # ✅ Fallback to reading saved file
                    AI_NEWS_PATH = os.path.join(tempfile.gettempdir(), f"{frequency}_summary.md")

                    if summary:
                        st.markdown(summary, unsafe_allow_html=True)
                        st.success(f"✅ Showing {frequency.capitalize()} AI News Summary!")

                    elif os.path.exists(AI_NEWS_PATH):
                        with open(AI_NEWS_PATH, "r", encoding="utf-8") as file:
                            markdown_content = file.read()
                        st.markdown(markdown_content, unsafe_allow_html=True)
                        st.success(f"✅ Showing {frequency.capitalize()} AI News Summary (from file)!")

                    else:
                        st.warning(f"⚠️ No {frequency} summary found. Try fetching again.")

                except Exception as e:
                    st.error(f"An error occurred: {str(e)}")
        # elif usecase == "AI News":
        #     frequency = self.user_message.strip().lower()
        #     with st.spinner(f"Fetching {frequency.capitalize()} AI News... ⏳"):
        #         # ✅ Properly structured state dict
        #         result = graph.invoke({
        #             "messages": [
        #                 {"role": "user", "content": frequency}
        #             ]
        #         })
        #         try:
        #             AI_NEWS_PATH = os.path.join(tempfile.gettempdir(), f"{frequency}_summary.md")

        #             if os.path.exists(AI_NEWS_PATH):
        #                 with open(AI_NEWS_PATH, "r", encoding="utf-8") as file:
        #                     markdown_content = file.read()
        #                 st.markdown(markdown_content, unsafe_allow_html=True)
        #                 st.success(f"✅ Showing {frequency.capitalize()} AI News Summary!")
        #             else:
        #                 st.warning(f"⚠️ No {frequency} summary found. Try fetching again.")
        #         except Exception as e:
        #             st.error(f"An error occurred: {str(e)}")

