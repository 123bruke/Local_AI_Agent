"""
agents/career_recommendation.py
────────────────────────────────
NODE: career_recommendations  (Node 2 of 6)
ROLE: Recommend suitable AI/tech career paths.

Reads  : state['background'], state['target_career']
Writes : state['career_recommendations']
"""

from langchain_core.prompts import ChatPromptTemplate
from core.base_agent import BaseAgent
from core.state import AgentState


class CareerRecommendationAgent(BaseAgent):

    def __init__(self, llm):
        super().__init__(llm, "Career Recommendation Agent")

        self.prompt = ChatPromptTemplate.from_messages([
            ("system", """You are an AI career advisor specializing in tech and AI careers.
Provide personalized, realistic career recommendations based on the user's profile.
Always explain WHY each career fits their background."""),
            ("human", """
User Background & Skills:
{background}

Target Interest: {target_career}

Please provide:
1. TOP CAREER RECOMMENDATIONS — List 3-5 AI/tech careers for this person.
   For each career include:
   - Career Title
   - Why it fits their profile
   - Average salary range (USD)
   - Demand level (High / Medium / Low)
2. BEST FIT — Which career you recommend most and why.

Format clearly with numbered careers.
""")
        ])
        self.chain = self.build_chain(self.prompt)

    def run(self, state: AgentState) -> AgentState:
        print("💼 [Node 2/6] Career Recommendation Agent running...")
        try:
            result = self.chain.invoke({
                "background"    : state["background"],
                "target_career" : state["target_career"]
            })
        except Exception as e:
            result = f"[Career Recommendation Error: {e}]"
        return {"career_recommendations": result}
