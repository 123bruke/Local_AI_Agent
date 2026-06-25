"""
main.py
────────
Entry point — creates the Supervisor, runs the graph, prints results.

Usage:
    python main.py
"""

from core.supervisor import SupervisorAgent
from data.example_query import EXAMPLE_USER_QUERY


def main():
    print("\n" + "=" * 60)
    print("   AI CAREER COACH — Multi-Agent System")
    print("   Powered by LangGraph + Google Gemini 2.5 Flash")
    print("=" * 60 + "\n")

    print("📝 USER QUERY:")
    print("-" * 40)
    print(EXAMPLE_USER_QUERY["raw_query"])
    print("-" * 40 + "\n")

    try:
        supervisor = SupervisorAgent()
    except Exception as e:
        print(f"❌ Failed to initialize: {e}")
        print("   Check your API key and internet connection.")
        return

    try:
        supervisor.run(EXAMPLE_USER_QUERY)
        print("\n🎉 Career coaching session complete!")
        print("   See the FINAL REPORT section above for your personalized guide.")
    except Exception as e:
        print(f"\n❌ Runtime Error: {e}")
        print("   Common causes:")
        print("   - Invalid or expired API key")
        print("   - No internet connection")
        print("   - API quota exceeded (check Google AI Studio dashboard)")
        print("   - Missing package: pip install langgraph langchain-google-genai")


if __name__ == "__main__":
    main()
