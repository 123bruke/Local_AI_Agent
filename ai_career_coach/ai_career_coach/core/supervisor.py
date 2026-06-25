"""
core/supervisor.py
──────────────────
SupervisorAgent — builds the LangGraph StateGraph and runs the pipeline.

Responsibilities:
  1. Instantiates all 6 specialist agents
  2. Registers each as a named node in the StateGraph
  3. Connects nodes with directed edges (execution order)
  4. Compiles the graph
  5. Invokes the graph and prints formatted results
"""

from langgraph.graph import StateGraph, END
from langchain_google_genai import ChatGoogleGenerativeAI

from config.settings import GEMINI_MODEL, GOOGLE_API_KEY
from core.state import AgentState
from agents.skill_analysis import SkillAnalysisAgent
from agents.career_recommendation import CareerRecommendationAgent
from agents.roadmap import RoadmapAgent
from agents.resume_review import ResumeReviewAgent
from agents.interview_prep import InterviewPrepAgent
from agents.final_response import FinalResponseAgent
from utils.printer import print_section


def _create_llm() -> ChatGoogleGenerativeAI:
    """Create and return the shared Gemini 2.5 Flash LLM instance."""
    return ChatGoogleGenerativeAI(
        model=GEMINI_MODEL,
        temperature=0.7,
        google_api_key=GOOGLE_API_KEY
    )


class SupervisorAgent:
    """
    Builds and runs the LangGraph multi-agent pipeline.

    Node execution order (linear pipeline):
      skill_analysis → career_recommendations → learning_roadmap
      → resume_review → interview_prep → final_report → END
    """

    def __init__(self):
        print("🚀 Initializing AI Career Coach System (LangGraph)...")
        print(f"   Model : {GEMINI_MODEL}")
        print("   Loading Gemini LLM...")
        self.llm = _create_llm()

        print("   Registering agent nodes...")
        self.skill_agent     = SkillAnalysisAgent(self.llm)
        self.career_agent    = CareerRecommendationAgent(self.llm)
        self.roadmap_agent   = RoadmapAgent(self.llm)
        self.resume_agent    = ResumeReviewAgent(self.llm)
        self.interview_agent = InterviewPrepAgent(self.llm)
        self.final_agent     = FinalResponseAgent(self.llm)

        self.graph = self._build_graph()
        print("✅ Graph compiled and ready!\n")

    def _build_graph(self):
        """Construct and compile the LangGraph StateGraph."""
        graph = StateGraph(AgentState)

        # Register agent nodes
        graph.add_node("skill_analysis",         self.skill_agent.run)
        graph.add_node("career_recommendations", self.career_agent.run)
        graph.add_node("learning_roadmap",       self.roadmap_agent.run)
        graph.add_node("resume_review",          self.resume_agent.run)
        graph.add_node("interview_prep",         self.interview_agent.run)
        graph.add_node("final_report",           self.final_agent.run)

        # Set entry point and directed edges
        graph.set_entry_point("skill_analysis")
        graph.add_edge("skill_analysis",         "career_recommendations")
        graph.add_edge("career_recommendations", "learning_roadmap")
        graph.add_edge("learning_roadmap",       "resume_review")
        graph.add_edge("resume_review",          "interview_prep")
        graph.add_edge("interview_prep",         "final_report")
        graph.add_edge("final_report",           END)

        return graph.compile()

    def run(self, user_query: dict) -> str:
        """
        Execute the full LangGraph pipeline.

        Args:
            user_query: dict with keys raw_query, background,
                        target_career, resume_text.
        Returns:
            The final career coaching report as a string.
        """
        print("📋 Supervisor: Building initial state and invoking graph...\n")

        initial_state: AgentState = {
            "raw_query"              : user_query.get("raw_query", ""),
            "background"             : user_query.get("background", ""),
            "target_career"          : user_query.get("target_career", ""),
            "resume_text"            : user_query.get("resume_text", ""),
            "skill_analysis"         : "",
            "career_recommendations" : "",
            "learning_roadmap"       : "",
            "resume_review"          : "",
            "interview_prep"         : "",
            "final_report"           : "",
        }

        final_state = self.graph.invoke(initial_state)

        print_section("SKILL ANALYSIS",        final_state["skill_analysis"])
        print_section("CAREER SUGGESTIONS",    final_state["career_recommendations"])
        print_section("LEARNING ROADMAP",      final_state["learning_roadmap"])
        print_section("RESUME REVIEW",         final_state["resume_review"])
        print_section("INTERVIEW PREPARATION", final_state["interview_prep"])
        print_section("FINAL REPORT",          final_state["final_report"])

        print("✅ Supervisor: Graph execution complete.")
        return final_state["final_report"]
