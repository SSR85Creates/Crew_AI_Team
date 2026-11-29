CrewAI Two-Agent Tech Newsletter
Week 4 -- Day 4 Assignment

A simple two-agent workflow built with CrewAI
to research technology news and turn the findings into a short
newsletter.
Project overview
The project uses two agents that work in sequence:
1. Researcher Agent
   - Searches for technology news using SerperDevTool.
   - Uses ScrapeWebsiteTool to inspect article pages.
   - Passes its research findings to the next agent.
2. Writer Agent
   - Receives the researcher's output.
   - Creates a five-line technology newsletter.
The agents use OpenAI as the language model. The workflow runs
sequentially, so the Writer Agent receives the Researcher Agent's task
output.
Tools and technologies
- Python
- CrewAI
- OpenAI
- SerperDevTool
- ScrapeWebsiteTool
- python-dotenv
Project files
Crew_AI_Team/
├── news_crew.py
├── requirements.txt
├── .gitignore
├── .env                 # Local secrets; do not upload
└── Learningnotes/
Setup
1. Create and activate a virtual environment
python -m venv .venv
.\.venv\Scripts\Activate.ps1
2. Install dependencies
pip install -r requirements.txt
3. Add environment variables
Create a file named .env in the project folder:
OPENAI_API_KEY=your_openai_api_key
SERPER_API_KEY=your_serper_api_key
MODEL=openai/gpt-4o-mini
Replace the example values with your own API keys. Never share or commit
this file.
4. Run the project
python news_crew.py
How the workflow works
Serper news search
       |
       v
Researcher Agent
       |
       v
Research task output
       |
       v
Writer Agent
       |
       v
Five-line tech newsletter
The Researcher and Writer are separate agents with different
responsibilities. The Writer task uses the Researcher task output as
context.
Security
- Keep .env private. It contains API keys.
- Do not upload .venv/.
- The .gitignore file should exclude at least:
.env
.venv/
__pycache__/
Before making this repository public, check that no API key is written
directly in the Python source code or any committed file.
Key learnings
- Creating agents and assigning roles and tasks.
- Connecting tools to an agent.
- Passing one task's output to another task using context.
- Running tasks in sequence.
- Checking source information before using it in a newsletter.
Assignment takeaway
Two AI agents can work together to complete a task by sharing
responsibilities.
Author
Created as part of the Week 4 -- Day 4 CrewAI learning assignment.
