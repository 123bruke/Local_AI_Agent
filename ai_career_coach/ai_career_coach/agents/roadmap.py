"""
agents/roadmap.py
─────────────────
NODE: learning_roadmap  (Node 3 of 6)
ROLE: Generate a 6-month structured learning roadmap.

Reads  : state['background'], state['target_career'], state['skill_analysis']
Writes : state['learning_roadmap']

NOTE: Uses skill_analysis from Node 1 — this is how agents build on
each other's outputs in LangGraph.
"""

from langchain_core.prompts import ChatPromptTemplate
from core.base_agent import BaseAgent
from core.state import AgentState


class RoadmapAgent(BaseAgent):

    def __init__(self, llm):
        super().__init__(llm, "Learning Roadmap Agent")

        self.prompt = ChatPromptTemplate.from_messages([
            ("system", """You are an AI learning coach and curriculum designer.
Create structured, realistic, and actionable learning roadmaps.
Include specific tools, courses, projects, and resources."""),
            ("human", """
User Background:
{background}

Target Career: {target_career}

Skill Gaps Identified by Skill Analysis Agent:
{skill_gaps}

Create a 6-MONTH LEARNING ROADMAP:
- Divide into Month 1, Month 2, ... Month 6
- Each month must include:
  * FOCUS AREA : What to learn this month
  * RESOURCES  : Specific courses/books/platforms (e.g., Coursera, Kaggle, YouTube)
  * PROJECT    : A hands-on project to build
  * MILESTONE  : What the user should be able to do by month end

Make it progressive — each month builds on the previous one.
""")
        ])
        self.chain = self.build_chain(self.prompt)

    def run(self, state: AgentState) -> AgentState:
        print("🗺️  [Node 3/6] Learning Roadmap Agent running...")
        try:
            result = self.chain.invoke({
                "background"    : state["background"],
                "target_career" : state["target_career"],
                "skill_gaps"    : state["skill_analysis"]   # ← uses Node 1 output
            })
        except Exception as e:
            result = f"[Roadmap Error: {e}]"
        return {"learning_roadmap": result}
