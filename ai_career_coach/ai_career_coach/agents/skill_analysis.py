"""
agents/skill_analysis.py
─────────────────────────
NODE: skill_analysis  (Node 1 of 6)
ROLE: Analyze the user's current skills against their target career.

Reads  : state['background'], state['target_career']
Writes : state['skill_analysis']
"""

from langchain_core.prompts import ChatPromptTemplate
from core.base_agent import BaseAgent
from core.state import AgentState


class SkillAnalysisAgent(BaseAgent):

    def __init__(self, llm):
        super().__init__(llm, "Skill Analysis Agent")

        self.prompt = ChatPromptTemplate.from_messages([
            ("system", """You are an expert AI career skills analyst.
Evaluate a person's current skills and identify strengths and gaps
relative to their target career in AI/tech.
Be specific, structured, and constructive."""),
            ("human", """
User Background & Skills:
{background}

Target Career: {target_career}

Please analyze:
1. CURRENT STRENGTHS — Skills the user already has that are valuable.
2. SKILL GAPS — Specific skills/tools/knowledge they are missing.
3. ASSESSMENT SUMMARY — One paragraph summarizing their readiness level.

Format your response clearly with headings.
""")
        ])
        self.chain = self.build_chain(self.prompt)

    def run(self, state: AgentState) -> AgentState:
        print("🔍 [Node 1/6] Skill Analysis Agent running...")
        try:
            result = self.chain.invoke({
                "background"    : state["background"],
                "target_career" : state["target_career"]
            })
        except Exception as e:
            result = f"[Skill Analysis Error: {e}]"
        return {"skill_analysis": result}
