"""
data/example_query.py
──────────────────────
Sample user query used for testing and demonstration.
In a real app this would come from a web form or CLI input.
"""

EXAMPLE_USER_QUERY = {
    "raw_query": (
        "I am a 3rd-year Computer Science student who wants to transition "
        "into an AI/ML career. I know Python and basic data structures, "
        "but I have no experience with machine learning frameworks. "
        "Please help me with career guidance, a learning plan, and resume tips."
    ),
    "background": """
    - 3rd-year Computer Science student
    - Programming: Python (intermediate), C++ (basic)
    - Data Structures & Algorithms knowledge
    - Basic web development (HTML, CSS, a bit of JavaScript)
    - No experience with ML frameworks (TensorFlow, PyTorch, scikit-learn)
    - No internships or work experience yet
    - 2 personal projects: a to-do web app and a calculator app
    - Familiar with Git and GitHub
    - Interested in AI, data, and building intelligent systems
    """,
    "target_career": "Machine Learning Engineer / AI Engineer",
    "resume_text": """
    John Doe
    Computer Science Student | johndoe@email.com | github.com/johndoe

    EDUCATION
    Bachelor of Science in Computer Science
    State University, Expected Graduation: May 2026 | GPA: 3.4/4.0

    SKILLS
    Languages : Python, C++, HTML, CSS, JavaScript
    Tools     : Git, GitHub, VS Code

    PROJECTS
    To-Do Web App (2023)
    - Built with HTML, CSS, JavaScript
    - Allows users to add, edit, and delete tasks

    Calculator App (2022)
    - Built with Python; handles basic arithmetic operations

    COURSEWORK
    Data Structures, Algorithms, Operating Systems, Database Systems

    ACTIVITIES
    Member, Computer Science Club
    """
}
