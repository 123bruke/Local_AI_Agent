"""
agents/final_response.py
─────────────────────────
NODE: final_report  (Node 6 of 6)
ROLE: Synthesize all agent outputs into one polished report.

Reads  : ALL fields in state (raw_query + all 5 agent outputs)
Writes : state['final_report']

This is the "editor" node — it aggregates and produces the
cohesive career coaching report the user sees.
"""

from langchain_core.prompts import ChatPromptTemplate
from core.base_agent import BaseAgent
from core.state import AgentState


class FinalResponseAgent(BaseAgent):

    def __init__(self, llm):
        super().__init__(llm, "Final Response Agent")

        self.prompt = ChatPromptTemplate.from_messages([
            ("system", """You are a senior AI career coach writing a comprehensive report.
Synthesize the inputs from multiple specialized analyses into one
coherent, professional, and actionable career coaching report.
Use clear headings. Be encouraging but honest."""),
            ("human", """
USER QUERY:
{user_query}

SKILL ANALYSIS:
{skill_analysis}

CAREER RECOMMENDATIONS:
{career_recommendations}

LEARNING ROADMAP:
{learning_roadmap}

RESUME REVIEW:
{resume_review}

INTERVIEW PREPARATION:
{interview_prep}

Write a COMPREHENSIVE CAREER COACHING REPORT that:
1. Opens with a personalized introduction addressing the user
2. Summarizes key findings from each section
3. Lists 3 IMMEDIATE NEXT STEPS the user should take this week
4. Closes with an encouraging motivational message

The report should feel like it came from a single expert coach,
not a collection of separate sections.
""")
        ])
        self.chain = self.build_chain(self.prompt)

    def run(self, state: AgentState) -> AgentState:
        print("✍️  [Node 6/6] Final Response Agent synthesizing all outputs...")
        try:
            result = self.chain.invoke({
                "user_query"             : state["raw_query"],
                "skill_analysis"         : state["skill_analysis"],
                "career_recommendations" : state["career_recommendations"],
                "learning_roadmap"       : state["learning_roadmap"],
                "resume_review"          : state["resume_review"],
                "interview_prep"         : state["interview_prep"]
            })
        except Exception as e:
            result = f"[Final Report Error: {e}]"
        return {"final_report": result}
