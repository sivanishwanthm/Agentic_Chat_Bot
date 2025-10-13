# import streamlit as st
# from src.langgraphagent.ui.streamlitui.loadui import LoadStreamlitUI
# from src.langgraphagent.LLMS.groq import GroqLLM
# from src.langgraphagent.LLMS.openai import OpenAILLM
# from src.langgraphagent.graph.graph_builder import GraphBuilder
# from src.langgraphagent.ui.streamlitui.display_result import DisplayResultStreamlit


# def load_langgraph_agenticai_app():
#     """
#     Loads and runs the LangGraph AgenticAI application with Streamlit UI.
#     Initializes the UI, handles user input, configures the correct LLM (OpenAI or Groq),
#     builds the appropriate graph based on the selected use case, and displays results.
#     """

#     # Load UI
#     ui = LoadStreamlitUI()
#     user_input = ui.load_streamlit_ui()

#     if not user_input:
#         st.error("Error: Failed to load user input from the UI.")
#         return

#     # Handle user message or AI News timeframe
#     user_message = None
#     if st.session_state.get("IsFetchButtonClicked"):
#         user_message = st.session_state.get("timeframe")
#     else:
#         user_message = st.chat_input("Enter your message:")

#     if user_message:
#         try:
#             # Configure the correct LLM based on user selection
#             selected_llm = user_input.get("selected_llm")

#             if selected_llm == "Groq":
#                 obj_llm_config = GroqLLM(user_controls_input=user_input)
#             elif selected_llm == "OpenAI":
#                 obj_llm_config = OpenAILLM(user_controls_input=user_input)
#             else:
#                 st.error(f"Error: Unsupported LLM type '{selected_llm}' selected.")
#                 return

#             model = obj_llm_config.get_llm_model()

#             if not model:
#                 st.error("Error: LLM model could not be initialized.")
#                 return

#             # Get selected use case
#             usecase = user_input.get("selected_usecase")

#             if not usecase:
#                 st.error("Error: No use case selected.")
#                 return

#             # Build and run graph
#             graph_builder = GraphBuilder(model)
#             try:
#                 graph = graph_builder.setup_graph(usecase)
#                 print(user_message)
#                 DisplayResultStreamlit(usecase, graph, user_message).display_result_on_ui()
#             except Exception as e:
#                 st.error(f"Error: Graph set up failed - {e}")
#                 return

#         except Exception as e:
#             st.error(f"Error: Graph set up failed - {e}")
#             return
import streamlit as st
from src.langgraphagent.ui.streamlitui.loadui import LoadStreamlitUI
from src.langgraphagent.LLMS.groq import GroqLLM
from src.langgraphagent.LLMS.openai import OpenAILLM
from src.langgraphagent.graph.graph_builder import GraphBuilder
from src.langgraphagent.ui.streamlitui.display_result import DisplayResultStreamlit


def load_langgraph_agenticai_app():
    """
    Loads and runs the LangGraph AgenticAI application with Streamlit UI.
    Initializes the UI, handles user input, configures the correct LLM (OpenAI or Groq),
    builds the appropriate graph based on the selected use case, and displays results.
    """

    # Load UI
    ui = LoadStreamlitUI()
    user_input = ui.load_streamlit_ui()

    if not user_input:
        st.error("Error: Failed to load user input from the UI.")
        return

    # ✅ Handle user message or AI News timeframe
    user_message = None
    if st.session_state.get("IsFetchButtonClicked", False) and st.session_state.get("timeframe"):
        user_message = st.session_state["timeframe"].strip().lower()
    else:
        user_message = st.chat_input("Enter your message:")

    # ✅ Only run logic if there's actual input
    if user_message:
        try:
            # Configure the correct LLM based on user selection
            selected_llm = user_input.get("selected_llm")

            if selected_llm == "Groq":
                obj_llm_config = GroqLLM(user_controls_input=user_input)
            elif selected_llm == "OpenAI":
                obj_llm_config = OpenAILLM(user_controls_input=user_input)
            else:
                st.error(f"Error: Unsupported LLM type '{selected_llm}' selected.")
                return

            model = obj_llm_config.get_llm_model()

            if not model:
                st.error("Error: LLM model could not be initialized.")
                return

            # Get selected use case
            usecase = user_input.get("selected_usecase")

            if not usecase:
                st.error("Error: No use case selected.")
                return

            # Build and run graph
            graph_builder = GraphBuilder(model)
            try:
                graph = graph_builder.setup_graph(usecase)
                
                # ✅ Render result safely with spinner
                with st.spinner(f"Running {usecase}... ⏳"):
                    DisplayResultStreamlit(usecase, graph, user_message).display_result_on_ui()

                # ✅ Reset the fetch flag right AFTER rendering
                if usecase == "AI News":
                    st.session_state["IsFetchButtonClicked"] = False
                    st.session_state["timeframe"] = ""

            except Exception as e:
                st.error(f"Error: Graph set up failed - {e}")
                return

        except Exception as e:
            st.error(f"Error: Graph set up failed - {e}")
            return
