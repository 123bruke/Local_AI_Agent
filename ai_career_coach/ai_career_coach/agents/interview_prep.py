"""
agents/interview_prep.py
─────────────────────────
NODE: interview_prep  (Node 5 of 6)
ROLE: Generate technical + behavioral interview Q&A.

Reads  : state['target_career'], state['background']
Writes : state['interview_prep']
"""

from langchain_core.prompts import ChatPromptTemplate
from core.base_agent import BaseAgent
from core.state import AgentState


class InterviewPrepAgent(BaseAgent):

    def __init__(self, llm):
        super().__init__(llm, "Interview Preparation Agent")

        self.prompt = ChatPromptTemplate.from_messages([
            ("system", """You are an expert interview coach for AI and tech roles.
Generate realistic, challenging interview questions with model answers.
Include both technical depth and behavioral insight."""),
            ("human", """
Target Career: {target_career}

User Background:
{background}

Please generate:

TECHNICAL INTERVIEW QUESTIONS (5 questions):
For each:
  - Question
  - What the interviewer is testing
  - Model Answer

BEHAVIORAL INTERVIEW QUESTIONS (3 questions, STAR format):
For each:
  - Question
  - Situation/Task (example context)
  - Action (what to say you did)
  - Result (outcome to highlight)

INTERVIEW TIPS — 3 specific tips for this career role.
""")
        ])
        self.chain = self.build_chain(self.prompt)

    def run(self, state: AgentState) -> AgentState:
        print("🎤 [Node 5/6] Interview Preparation Agent running...")
        try:
            result = self.chain.invoke({
                "target_career" : state["target_career"],
                "background"    : state["background"]
            })
        except Exception as e:
            result = f"[Interview Prep Error: {e}]"
        return {"interview_prep": result}
