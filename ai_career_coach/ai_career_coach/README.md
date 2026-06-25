# AI Career Coach — Multi-Agent System

Built with **LangGraph** + **Google Gemini 2.5 Flash**

## Overview

A multi-agent system where each AI agent handles a specialized subtask,
and a supervisor assembles all results into one polished coaching report.

## Agent Pipeline

```
skill_analysis
      ↓
career_recommendations
      ↓
learning_roadmap
      ↓
resume_review
      ↓
interview_prep
      ↓
final_report
      ↓
     END
```

## Project Structure

```
ai_career_coach/
├── main.py                      # Entry point
├── README.md
├── requirements.txt
│
├── config/
│   └── settings.py              # API keys, model config
│
├── core/
│   ├── state.py                 # AgentState TypedDict
│   ├── base_agent.py            # BaseAgent class
│   └── supervisor.py            # SupervisorAgent (graph builder & runner)
│
├── agents/
│   ├── skill_analysis.py        # SkillAnalysisAgent
│   ├── career_recommendation.py # CareerRecommendationAgent
│   ├── roadmap.py               # RoadmapAgent
│   ├── resume_review.py         # ResumeReviewAgent
│   ├── interview_prep.py        # InterviewPrepAgent
│   └── final_response.py        # FinalResponseAgent
│
├── data/
│   └── example_query.py         # Sample user query for testing
│
└── utils/
    └── printer.py               # Pretty-print helpers
```

## Installation

```bash
pip install langgraph langchain langchain-google-genai langchain-core
```

## Usage

```bash
python main.py
```
