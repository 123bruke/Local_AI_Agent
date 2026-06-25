"""
core/state.py
─────────────
Shared state (the "whiteboard") that flows through every LangGraph node.
All agents read from and write to this object.
"""

from typing import TypedDict


class AgentState(TypedDict):
    """
    Input fields (provided by the user at the start):
      raw_query     — the user's original question
      background    — skills and experience summary
      target_career — career the user wants to pursue
      resume_text   — current resume as plain text

    Output fields (filled by each agent node in order):
      skill_analysis         — SkillAnalysisAgent output
      career_recommendations — CareerRecommendationAgent output
      learning_roadmap       — RoadmapAgent output
      resume_review          — ResumeReviewAgent output
      interview_prep         — InterviewPrepAgent output
      final_report           — FinalResponseAgent output
    """

    # ── Inputs ─────────────────────────────────────────────
    raw_query     : str
    background    : str
    target_career : str
    resume_text   : str

    # ── Agent outputs (populated during graph execution) ───
    skill_analysis         : str
    career_recommendations : str
    learning_roadmap       : str
    resume_review          : str
    interview_prep         : str
    final_report           : str
