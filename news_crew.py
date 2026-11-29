
import os
from datetime import date

from dotenv import load_dotenv
from crewai import Agent, Task, Crew, Process, LLM
from crewai_tools import SerperDevTool, ScrapeWebsiteTool


# --------------------------------------------------
# 1. LOAD ENVIRONMENT VARIABLES
# --------------------------------------------------

load_dotenv()

openai_api_key = os.getenv("OPENAI_API_KEY")
serper_api_key = os.getenv("SERPER_API_KEY")
model_name = os.getenv("MODEL")

if not openai_api_key:
    raise ValueError("OPENAI_API_KEY is missing from the .env file.")

if not serper_api_key:
    raise ValueError("SERPER_API_KEY is missing from the .env file.")

if not model_name:
    raise ValueError("MODEL is missing from the .env file.")

today = date.today().strftime("%B %d, %Y")


# --------------------------------------------------
# 2. CONFIGURE THE LANGUAGE MODEL
# --------------------------------------------------

llm = LLM(
    model=model_name,
    temperature=0
)


# --------------------------------------------------
# 3. INITIALIZE RESEARCH TOOLS
# --------------------------------------------------

search = SerperDevTool(
    search_type="news",
    n_results=10
)

scrape = ScrapeWebsiteTool()


# --------------------------------------------------
# 4. CREATE THE RESEARCHER AGENT
# --------------------------------------------------

researcher = Agent(
    role="Technology News Researcher",

    goal=(
        "Find today's three most relevant and credible technology "
        "news stories and verify their publication dates using "
        "the original article pages."
    ),

    backstory=(
        "You are an experienced technology news researcher. "
        "You focus on artificial intelligence, software, "
        "semiconductors, electronics, robotics, industrial "
        "automation, cybersecurity and emerging technologies. "
        "You distinguish genuine news from outdated, irrelevant "
        "or unsupported search results. You never invent facts."
    ),

    tools=[search, scrape],

    llm=llm,
    verbose=True,
    allow_delegation=False
)


# --------------------------------------------------
# 5. CREATE THE WRITER AGENT
# --------------------------------------------------

writer = Agent(
    role="Technology Newsletter Writer",

    goal=(
        "Convert the verified research into a concise, accurate "
        "technology newsletter containing exactly five lines."
    ),

    backstory=(
        "You are a professional technology newsletter editor. "
        "You write clear, concise and factual news summaries. "
        "You use only the research supplied to you and never "
        "conduct independent research or invent information."
    ),

    tools=[],

    llm=llm,
    verbose=True,
    allow_delegation=False
)


# --------------------------------------------------
# 6. CREATE THE RESEARCH TASK
# --------------------------------------------------

find = Task(

    description=f"""
Today's date is {today}.

Find the three most relevant technology news stories published today.

Use SerperDevTool to discover candidate stories and
ScrapeWebsiteTool to inspect their original article pages.

Search across these areas:

1. Artificial intelligence and software
2. Semiconductors and electronics
3. Robotics and industrial automation
4. Cybersecurity and enterprise technology
5. Medical technology and digital health

STRICT VERIFICATION RULES:

1. A story is verified only if the scraper output contains
   the original article's publication date matching today's date.

2. If the scraper returns an error, JavaScript-block message,
   access-denied message, empty content, or no publication date,
   the story is NOT verified.

3. Never infer verification from a URL, search-result date,
   headline, or your own knowledge.

4. Never claim that a page was verified unless its actual
   scraped content contains the publication date.

5. Exclude every unverified story.

6. Do not invent a replacement story or publication date.

Return up to three verified stories with:

- Headline
- Summary
- Publication date
- Publisher
- Original URL
- Exact date evidence from scraped content

If only two stories are verified, report two.
If fewer than three are verified, clearly state the limitation.

Accuracy is more important than reaching three.
""",

    expected_output=(
        "A structured research report containing up to three "
        "verified technology news stories. Each story must include "
        "its headline, summary, original publication date, publisher, "
        "original URL and exact date evidence from scraped content. "
        "Clearly identify unverified candidates. Never invent "
        "missing stories."
    ),

    agent=researcher
)


# --------------------------------------------------
# 7. CREATE THE NEWSLETTER WRITING TASK
# --------------------------------------------------

write = Task(

    description=f"""
Using only the research provided by the Researcher, create
a technology newsletter in exactly five lines.

Line 1:
Technology Newsletter - {today}

Lines 2-4:
Three numbered news-story or verification-status lines.

Each verified story must be concise and retain its publisher
and original article URL.

If fewer than three stories are verified, use the remaining
lines to state that fewer stories could be verified.
Do not invent missing stories.

Line 5:
Why it matters - A short statement connecting the verified
stories to the broader technology landscape.

IMPORTANT:

- Use only the Researcher's verified findings.
- Do not perform additional research.
- Do not introduce new stories or unsupported claims.
- Do not change the publication dates or URLs.
- Do not present unverified stories as verified.
- Keep the final newsletter to exactly five lines.
""",

    expected_output=(
        "Exactly five lines: one dated newsletter heading, "
        "three numbered news-story or verification-status lines, "
        "and one Why it matters line. Use only verified research. "
        "Retain publisher names and original article URLs. "
        "Do not invent missing stories."
    ),

    agent=writer,
    context=[find]
)


# --------------------------------------------------
# 8. CREATE THE CREW
# --------------------------------------------------

crew = Crew(
    agents=[researcher, writer],
    tasks=[find, write],
    process=Process.sequential,
    verbose=True
)


# --------------------------------------------------
# 9. EXECUTE THE CREW
# --------------------------------------------------

if __name__ == "__main__":

    print("\n" + "=" * 60)
    print("TECHNOLOGY NEWSLETTER RESEARCH")
    print(f"Date: {today}")
    print("=" * 60 + "\n")

    result = crew.kickoff()

    print("\n" + "=" * 60)
    print("FINAL TECHNOLOGY NEWSLETTER")
    print("=" * 60)

    print(result)

    print("\n" + "=" * 60)
    print("CREW EXECUTION FINISHED")
    print("=" * 60)
