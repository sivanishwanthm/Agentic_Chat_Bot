# # # # import streamlit as st
# # # # from langchain_core.messages import HumanMessage,AIMessage,ToolMessage
# # # # import json
# # # # import os, tempfile


# # # # class DisplayResultStreamlit:
# # # #     def __init__(self,usecase,graph,user_message):
# # # #         self.usecase= usecase
# # # #         self.graph = graph
# # # #         self.user_message = user_message

# # # #     def display_result_on_ui(self):
# # # #         usecase= self.usecase
# # # #         graph = self.graph
# # # #         user_message = self.user_message
# # # #         print(user_message)
# # # #         if usecase =="Basic Chatbot":
# # # #                 for event in graph.stream({'messages':("user",user_message)}):
# # # #                     print(event.values())
# # # #                     for value in event.values():
# # # #                         print(value['messages'])
# # # #                         with st.chat_message("user"):
# # # #                             st.write(user_message)
# # # #                         with st.chat_message("assistant"):
# # # #                             st.write(value["messages"].content)

# # # #         elif usecase=="Chatbot With Web":
# # # #              # Prepare state and invoke the graph
# # # #             initial_state = {"messages": [user_message]}
# # # #             res = graph.invoke(initial_state)
# # # #             for message in res['messages']:
# # # #                 if type(message) == HumanMessage:
# # # #                     with st.chat_message("user"):
# # # #                         st.write(message.content)
# # # #                 elif type(message)==ToolMessage:
# # # #                     with st.chat_message("ai"):
# # # #                         st.write("Tool Call Start")
# # # #                         st.write(message.content)
# # # #                         st.write("Tool Call End")
# # # #                 elif type(message)==AIMessage and message.content:
# # # #                     with st.chat_message("assistant"):
# # # #                         st.write(message.content)
# # # #         elif usecase == "AI News":
# # # #             frequency = self.user_message
# # # #             with st.spinner("Fetching and summarizing news... ⏳"):
# # # #                 result = graph.invoke({"messages": frequency})
# # # #                 try:
# # # #                     # Read the markdown file
# # # #                     #AI_NEWS_PATH = f"./AINews/{frequency.lower()}_summary.md"
# # # #                     AI_NEWS_PATH=os.path.join(tempfile.gettempdir(), f"{frequency.lower()}_summary.md")
# # # #                     with open(AI_NEWS_PATH, "r") as file:
# # # #                         markdown_content = file.read()

# # # #                     # Display the markdown content in Streamlit
# # # #                     st.markdown(markdown_content, unsafe_allow_html=True)
# # # #                 except FileNotFoundError:
# # # #                     st.error(f"News Not Generated or File not found: {AI_NEWS_PATH}")
# # # #                 except Exception as e:
# # # #                     st.error(f"An error occurred: {str(e)}")

# # # import os
# # # import tempfile
# # # import streamlit as st


# # # class DisplayResultStreamlit:
# # #     def __init__(self, usecase, graph, user_message):
# # #         self.usecase = usecase
# # #         self.graph = graph
# # #         self.user_message = user_message

# # #     def display_result_on_ui(self):
# # #         usecase = self.usecase
# # #         graph = self.graph
# # #         user_message = self.user_message

# # #         if usecase == "Basic Chatbot":
# # #             for event in graph.stream({"messages": ("user", user_message)}):
# # #                 for value in event.values():
# # #                     with st.chat_message("user"):
# # #                         st.write(user_message)
# # #                     with st.chat_message("assistant"):
# # #                         st.write(value["messages"].content)

# # #         elif usecase == "AI News":
# # #             # --- Run AI News pipeline ---
# # #             for event in graph.stream({"messages": ("user", user_message)}):
# # #                 for value in event.values():
# # #                     with st.spinner("📰 Fetching and summarizing latest AI News..."):
# # #                         summary_text = value["messages"].content
# # #                         st.markdown(summary_text)

# # #             # --- Build universal file path ---
# # #             frequency = user_message.lower()
# # #             temp_dir = tempfile.gettempdir()
# # #             AI_NEWS_PATH = os.path.join(temp_dir, f"{frequency}_summary.md")

# # #             # --- Offer download if file exists ---
# # #             if os.path.exists(AI_NEWS_PATH):
# # #                 with open(AI_NEWS_PATH, "r", encoding="utf-8") as f:
# # #                     summary = f.read()

# # #                 st.success(f"✅ {frequency.capitalize()} AI News Summary Ready!")
# # #                 st.download_button(
# # #                     label=f"📥 Download {frequency.capitalize()} AI News Summary",
# # #                     data=summary,
# # #                     file_name=f"{frequency}_summary.md",
# # #                     mime="text/markdown",
# # #                     use_container_width=True
# # #                 )
# # #             else:
# # #                 st.warning("⚠️ Summary file not found — try fetching again.")
# import streamlit as st
# from langchain_core.messages import HumanMessage,AIMessage,ToolMessage
# import json


# class DisplayResultStreamlit:
#     def __init__(self,usecase,graph,user_message):
#         self.usecase= usecase
#         self.graph = graph
#         self.user_message = user_message

#     def display_result_on_ui(self):
#         usecase= self.usecase
#         graph = self.graph
#         user_message = self.user_message
#         print(user_message)
#         if usecase =="Basic Chatbot":
#                 for event in graph.stream({'messages':("user",user_message)}):
#                     print(event.values())
#                     for value in event.values():
#                         print(value['messages'])
#                         with st.chat_message("user"):
#                             st.write(user_message)
#                         with st.chat_message("assistant"):
#                             st.write(value["messages"].content)

#         elif usecase=="Chatbot With Web":
#              # Prepare state and invoke the graph
#             initial_state = {"messages": [user_message]}
#             res = graph.invoke(initial_state)
#             for message in res['messages']:
#                 if type(message) == HumanMessage:
#                     with st.chat_message("user"):
#                         st.write(message.content)
#                 elif type(message)==ToolMessage:
#                     with st.chat_message("ai"):
#                         st.write("Tool Call Start")
#                         st.write(message.content)
#                         st.write("Tool Call End")
#                 elif type(message)==AIMessage and message.content:
#                     with st.chat_message("assistant"):
#                         st.write(message.content)
#         elif usecase == "AI News":
#             frequency = self.user_message
#             with st.spinner("Fetching and summarizing news... ⏳"):
#                 result = graph.invoke({"messages": frequency})
#                 try:
#                     # Read the markdown file
#                     AI_NEWS_PATH = f"./AINews/{frequency.lower()}_summary.md"
#                     with open(AI_NEWS_PATH, "r") as file:
#                         markdown_content = file.read()

#                     # Display the markdown content in Streamlit
#                     st.markdown(markdown_content, unsafe_allow_html=True)
#                 except FileNotFoundError:
#                     st.error(f"News Not Generated or File not found: {AI_NEWS_PATH}")
#                 except Exception as e:
#                     st.error(f"An error occurred: {str(e)}")
# import os
# import tempfile
# import streamlit as st
# from langchain_core.messages import HumanMessage, AIMessage, ToolMessage


# class DisplayResultStreamlit:
#     def __init__(self, usecase, graph, user_message):
#         self.usecase = usecase
#         self.graph = graph
#         self.user_message = user_message

#     def display_result_on_ui(self):
#         usecase = self.usecase
#         graph = self.graph
#         user_message = self.user_message

#         if usecase == "Basic Chatbot":
#             for event in graph.stream({"messages": ("user", user_message)}):
#                 for value in event.values():
#                     with st.chat_message("user"):
#                         st.write(user_message)
#                     with st.chat_message("assistant"):
#                         st.write(value["messages"].content)

#         elif usecase == "Chatbot With Web":
#             initial_state = {"messages": [user_message]}
#             res = graph.invoke(initial_state)
#             for message in res["messages"]:
#                 if isinstance(message, HumanMessage):
#                     with st.chat_message("user"):
#                         st.write(message.content)
#                 elif isinstance(message, ToolMessage):
#                     with st.chat_message("ai"):
#                         st.write("Tool Call Start")
#                         st.write(message.content)
#                         st.write("Tool Call End")
#                 elif isinstance(message, AIMessage) and message.content:
#                     with st.chat_message("assistant"):
#                         st.write(message.content)


#                 elif usecase == "AI News":
#                     frequency = self.user_message.strip().lower()  # ✅ ensure clean lowercase
#                     with st.spinner(f"Fetching {frequency.capitalize()} AI News... ⏳"):
#                         result = graph.invoke({"messages": [{"content": frequency}]})  # ✅ send as dict (not plain string)
#                         try:
#                             # ✅ unified temp path
#                             AI_NEWS_PATH = os.path.join(tempfile.gettempdir(), f"{frequency}_summary.md")

#                             if os.path.exists(AI_NEWS_PATH):
#                                 with open(AI_NEWS_PATH, "r", encoding="utf-8") as file:
#                                     markdown_content = file.read()
#                                 st.markdown(markdown_content, unsafe_allow_html=True)
#                                 st.success(f"✅ Showing {frequency.capitalize()} AI News Summary!")
#                             else:
#                                 st.warning(f"⚠️ No {frequency} summary found. Try fetching again.")
#                         except Exception as e:
#                             st.error(f"An error occurred: {str(e)}")

        # elif usecase == "AI News":
        #     frequency = self.user_message
        #     with st.spinner("📰 Fetching and summarizing AI news..."):
        #         result = graph.invoke({"messages": frequency})
        #         try:
        #             # ✅ Use universal temp directory
        #             temp_dir = tempfile.gettempdir()
        #             AI_NEWS_PATH = os.path.join(temp_dir, f"{frequency.lower()}_summary.md")

        #             with open(AI_NEWS_PATH, "r", encoding="utf-8") as file:
        #                 markdown_content = file.read()

        #             # Display markdown in Streamlit
        #             st.markdown(markdown_content, unsafe_allow_html=True)

        #             # Optional: add download button
        #             st.download_button(
        #                 label=f"📥 Download {frequency.capitalize()} AI News Summary",
        #                 data=markdown_content,
        #                 file_name=f"{frequency}_summary.md",
        #                 mime="text/markdown",
        #                 use_container_width=True,
        #             )

        #         except FileNotFoundError:
        #             st.error(f"⚠️ Summary not generated or file not found: {AI_NEWS_PATH}")
        #         except Exception as e:
        #             st.error(f"An error occurred: {str(e)}")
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
        elif usecase == "AI News":
            frequency = self.user_message.strip().lower()
            with st.spinner(f"Fetching {frequency.capitalize()} AI News... ⏳"):
                # ✅ Properly structured state dict
                result = graph.invoke({
                    "messages": [
                        {"role": "user", "content": frequency}
                    ]
                })
                try:
                    AI_NEWS_PATH = os.path.join(tempfile.gettempdir(), f"{frequency}_summary.md")

                    if os.path.exists(AI_NEWS_PATH):
                        with open(AI_NEWS_PATH, "r", encoding="utf-8") as file:
                            markdown_content = file.read()
                        st.markdown(markdown_content, unsafe_allow_html=True)
                        st.success(f"✅ Showing {frequency.capitalize()} AI News Summary!")
                    else:
                        st.warning(f"⚠️ No {frequency} summary found. Try fetching again.")
                except Exception as e:
                    st.error(f"An error occurred: {str(e)}")


        # # 🔹 AI News
        # elif usecase == "AI News":
        #     frequency = self.user_message.strip().lower()
        #     with st.spinner(f"Fetching {frequency.capitalize()} AI News... ⏳"):
        #         # ✅ Properly structured state dict
        #         result = graph.invoke({"messages": [{"content": frequency}]})
        #         try:
        #             # ✅ Unified temp path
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
