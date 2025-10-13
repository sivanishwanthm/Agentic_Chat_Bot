# from tavily import TavilyClient
# from langchain_core.prompts import ChatPromptTemplate
# import os
# import tempfile
# from datetime import datetime
# import pytz  # make sure it's installed: pip install pytz
# from datetime import datetime


# class AINewsNode:
#     def __init__(self,llm):
#         """
#         Initialize the AINewsNode with API keys for Tavily and GROQ.
#         """
#         self.tavily = TavilyClient()
#         self.llm = llm
#         # this is used to capture various steps in this file so that later can be use for steps shown
#         self.state = {}

#     def fetch_news(self, state: dict) -> dict:
#         """
#         Fetch AI news based on the specified frequency.
        
#         Args:
#             state (dict): The state dictionary containing 'frequency'.
        
#         Returns:
#             dict: Updated state with 'news_data' key containing fetched news.
#         """

#         frequency = state['messages'][0].content.lower()
#         self.state['frequency'] = frequency
#         time_range_map = {'daily': 'd', 'weekly': 'w', 'monthly': 'm', 'year': 'y'}
#         days_map = {'daily': 1, 'weekly': 7, 'monthly': 30, 'year': 366}

#         response = self.tavily.search(
#             query="Top Artificial Intelligence (AI) technology news India and globally",
#             topic="news",
#             time_range=time_range_map[frequency],
#             include_answer="advanced",
#             max_results=20,
#             days=days_map[frequency],
#             # include_domains=["techcrunch.com", "venturebeat.com/ai", ...]  # Uncomment and add domains if needed
#         )

#         state['news_data'] = response.get('results', [])
#         self.state['news_data'] = state['news_data']
#         return state
    

#     def summarize_news(self, state: dict) -> dict:
#         """
#         Summarize the fetched news using an LLM.
        
#         Args:
#             state (dict): The state dictionary containing 'news_data'.
        
#         Returns:
#             dict: Updated state with 'summary' key containing the summarized news.
#         """

#         news_items = self.state['news_data']

#         prompt_template = ChatPromptTemplate.from_messages([
#             ("system", """Summarize AI news articles into markdown format. For each item include:
#             - Date in **YYYY-MM-DD** format in IST timezone
#             - Concise sentences summary from latest news
#             - Sort news by date wise (latest first)
#             - Source URL as link
#             Use format:
#             ### [Date]
#             - [Summary](URL)"""),
#             ("user", "Articles:\n{articles}")
#         ])

#         articles_str = "\n\n".join([
#             f"Content: {item.get('content', '')}\nURL: {item.get('url', '')}\nDate: {item.get('published_date', '')}"
#             for item in news_items
#         ])

#         response = self.llm.invoke(prompt_template.format(articles=articles_str))
#         state['summary'] = response.content
#         self.state['summary'] = state['summary']
#         return self.state
#    def save_result(self, state):
#         """
#         Save summarized AI news to a temp file (works locally & on Streamlit Cloud).
#         """
#         frequency = self.state['frequency']
#         summary = self.state['summary']
    
#         # ✅ Universal path — Streamlit Cloud safe
#         temp_dir = tempfile.gettempdir()
#         filename = os.path.join(temp_dir, f"{frequency}_summary.md")
    
#         # Ensure directory exists
#         os.makedirs(temp_dir, exist_ok=True)
    
#         # --- Just use local system time (no timezone label) ---
#         timestamp = datetime.now().strftime("%Y-%m-%d %I:%M %p")

#         # ✅ Write markdown file cleanly
#         with open(filename, "w", encoding="utf-8") as f:
#             f.write(f"# {frequency.capitalize()} AI News Summary\n\n")
#             f.write(summary)
#             f.write(f"\n\n---\n🕒 Last updated: {timestamp}\n")
    
#         print(f"✅ Saved AI News summary at: {filename}")
#         self.state["filename"] = filename
#         return self.state
from tavily import TavilyClient
from langchain_core.prompts import ChatPromptTemplate
import os
import tempfile
from datetime import datetime


class AINewsNode:
    def __init__(self, llm):
        """
        Initialize the AINewsNode with API keys for Tavily and the LLM.
        """
        self.tavily = TavilyClient()
        self.llm = llm
        # Stores state between steps (used by LangGraph)
        self.state = {}

    def fetch_news(self, state: dict) -> dict:
        """
        Fetch AI news based on the specified frequency.

        Args:
            state (dict): The state dictionary containing 'frequency'.
        Returns:
            dict: Updated state with 'news_data' key containing fetched news.
        """
        frequency = state['messages'][0].content.lower()
        self.state['frequency'] = frequency

        time_range_map = {'daily': 'd', 'weekly': 'w', 'monthly': 'm', 'year': 'y'}
        days_map = {'daily': 1, 'weekly': 7, 'monthly': 30, 'year': 366}

        response = self.tavily.search(
            query="Top Artificial Intelligence (AI) technology news India and globally",
            topic="news",
            time_range=time_range_map.get(frequency, 'w'),
            include_answer="advanced",
            max_results=20,
            days=days_map.get(frequency, 7),
        )

        state['news_data'] = response.get('results', [])
        self.state['news_data'] = state['news_data']
        return state

    def summarize_news(self, state: dict) -> dict:
        """
        Summarize the fetched news using an LLM.

        Args:
            state (dict): The state dictionary containing 'news_data'.
        Returns:
            dict: Updated state with 'summary' key containing the summarized news.
        """
        news_items = self.state.get('news_data', [])

        prompt_template = ChatPromptTemplate.from_messages([
            ("system", """Summarize AI news articles into markdown format. For each item include:
            - Date in **YYYY-MM-DD** format
            - Concise sentences summary from latest news
            - Sort news by date (latest first)
            - Source URL as link
            Use format:
            ### [Date]
            - [Summary](URL)"""),
            ("user", "Articles:\n{articles}")
        ])

        articles_str = "\n\n".join([
            f"Content: {item.get('content', '')}\nURL: {item.get('url', '')}\nDate: {item.get('published_date', '')}"
            for item in news_items
        ])

        response = self.llm.invoke(prompt_template.format(articles=articles_str))
        state['summary'] = response.content
        self.state['summary'] = state['summary']
        return self.state

    def save_result(self, state):
        """
        Save summarized AI news to a temp file (works locally & on Streamlit Cloud).
        """
        frequency = self.state['frequency']
        summary = self.state['summary']

        # ✅ Universal path — Streamlit Cloud safe
        temp_dir = tempfile.gettempdir()
        filename = os.path.join(temp_dir, f"{frequency}_summary.md")

        # Ensure directory exists
        os.makedirs(temp_dir, exist_ok=True)

        # --- Use local system time (no timezone label) ---
        timestamp = datetime.now().strftime("%Y-%m-%d %I:%M %p")

        # ✅ Write markdown file cleanly
        with open(filename, "w", encoding="utf-8") as f:
            f.write(f"# 🧠 {frequency.capitalize()} AI News Summary\n\n")
            f.write(summary)
            f.write(f"\n\n---\n🕒 Last updated: {timestamp}\n")

        print(f"✅ Saved AI News summary at: {filename}")
        self.state["filename"] = filename
        return self.state



