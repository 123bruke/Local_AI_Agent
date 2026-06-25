"""
core/base_agent.py
──────────────────
Base class inherited by every specialist agent.
Provides the shared LLM reference and LCEL chain builder.
"""

from langchain_google_genai import ChatGoogleGenerativeAI
## code templates 
from langchain_core.prompts import ChatPromptTemplate
#from langchain.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from core.state import AgentState


class BaseAgent:
    """
    Provides:
      - A shared LLM reference
      - StrOutputParser  (converts LLM Message → plain string)
      - build_chain()    (creates a LangChain LCEL pipeline)
      - run()            (must be overridden by each subclass)

    Each subclass implements run(state: AgentState) -> AgentState,
    which is the signature LangGraph expects for node functions.
    """

    def __init__(self, llm: ChatGoogleGenerativeAI, agent_name: str):
        self.llm        = llm
        self.agent_name = agent_name
        self.parser     = StrOutputParser()

    def build_chain(self, prompt_template: ChatPromptTemplate):
        """
        Build an LCEL chain: prompt | llm | parser

        Steps:
          1. prompt_template → fills variables, produces a prompt
          2. llm             → sends prompt to Gemini, returns response
          3. parser          → extracts plain text from the response
        """
        return prompt_template | self.llm | self.parser

    def run(self, state: AgentState) -> AgentState:
        """
        LangGraph node function signature.
        Every subclass MUST override this.
        """
        raise NotImplementedError(f"{self.agent_name} must implement run()")
