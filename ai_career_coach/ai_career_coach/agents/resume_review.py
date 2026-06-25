"""
agents/resume_review.py
────────────────────────
NODE: resume_review  (Node 4 of 6)
ROLE: Review the user's resume and suggest improvements.

Reads  : state['target_career'], state['resume_text']
Writes : state['resume_review']
"""

from langchain_core.prompts import ChatPromptTemplate
from core.base_agent import BaseAgent
from core.state import AgentState


class ResumeReviewAgent(BaseAgent):

    def __init__(self, llm):
        super().__init__(llm, "Resume Review Agent")

        self.prompt = ChatPromptTemplate.from_messages([
            ("system", """You are an expert resume coach specializing in AI and tech careers.
Review resumes critically but constructively. Focus on ATS optimization,
clarity, impact statements, and relevance to the target role."""),
            ("human", """
Target Career: {target_career}

Resume Text:
---
{resume_text}
---

Please provide:
1. OVERALL IMPRESSION    — Brief assessment of the resume's current state.
2. STRENGTHS             — What is already working well.
3. WEAKNESSES            — Specific problems or missing elements.
4. IMPROVEMENT SUGGESTIONS — Concrete, actionable recommendations.
5. KEYWORDS TO ADD       — Important keywords for AI/tech ATS systems.
6. REVISED SUMMARY       — Suggest a stronger professional summary section.
""")
        ])
        self.chain = self.build_chain(self.prompt)

    def run(self, state: AgentState) -> AgentState:
        print("📄 [Node 4/6] Resume Review Agent running...")
        try:
            result = self.chain.invoke({
                "target_career" : state["target_career"],
                "resume_text"   : state["resume_text"]
            })
        except Exception as e:
            result = f"[Resume Review Error: {e}]"
        return {"resume_review": result}
