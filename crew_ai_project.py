import os
from dotenv import load_dotenv
from crewai import Agent, Task, Crew, Process, LLM
from crewai.tools import tool  # <-- IMPORTANT: Import tool from crewai.tools, NOT langchain.tools
from duckduckgo_search import DDGS

load_dotenv()


# Define the custom search tool using CrewAI's decorator
@tool("Internet Search Tool")
def internet_search_tool(query: str) -> str:
    """Searches the internet for real-time information based on a query."""
    try:
        ddgs = DDGS()
        results = list(ddgs.text(keywords=query, max_results=5))
        if not results:
            return "No relevant results found."

        formatted_results = []
        for r in results:
            formatted_results.append(
                f"Title: {r.get('title')}\nURL: {r.get('href')}\nSnippet: {r.get('body')}\n"
            )
        return "\n---\n".join(formatted_results)
    except Exception as e:
        return f"Error during search: {str(e)}"


# 1. Define Ollama LLM Configuration
ollama_llm = LLM(
    model="ollama/llama3.2:1b",
    base_url='http://localhost:11434'
)

# 2. Define Agents
researcher = Agent(
    role="Senior AI News Researcher",
    goal="Discover and summarize ground-breaking real-time AI developments and trends.",
    backstory=(
        "You are a tech analyst specializing in artificial intelligence. "
        "You actively search the web to gather current news, technical breakthroughs, "
        "and industry developments without getting bogged down in hype."
    ),
    llm=ollama_llm,
    tools=[internet_search_tool],  # <-- Passing native CrewAI BaseTool
    verbose=True,
    allow_delegation=False
)

analyst = Agent(
    role="Senior Data & Insights Analyst",
    goal="Transform raw, unstructured research notes and web findings into a validated, structured, and logical analytical framework.",
    backstory=(
        "You are a veteran intelligence analyst who previously parsed high-stakes data for market research firms. You have zero tolerance for unverified claims, surface-level summaries, or logical contradictions. Where others see scattered notes, you spot core patterns, critical data trends, and missing context. Your expertise lies in filtering out noise, fact-checking sources, and shaping chaotic data into clear, actionable insights."
    ),
    llm=ollama_llm,
    verbose=True,
    allow_delegation=False
)

writer = Agent(
    role="Tech Content Strategist",
    goal="Transform technical research findings into engaging, easy-to-read summaries.",
    backstory=(
        "You are a skilled technology writer known for taking complex technical concepts "
        "and turning them into crisp, actionable news summaries for a broader audience."
    ),
    llm=ollama_llm,
    verbose=True,
    allow_delegation=False
)

# 3. Define Tasks
research_task = Task(
    description=(
        "Use the Internet Search Tool to search for recent news and major developments in {topic}. "
        "Find at least 3 distinct breakthroughs, updates, or announcements. "
        "Provide specific context and factual details for each."
    ),
    expected_output="A list detailing 3 distinct, recent AI findings found via search with relevant context.",
    agent=researcher
)

analyst_task = Task(
    description=(
        "The Analyst sits between the Researcher and the Writer in the pipeline. It takes the unorganized, raw data dump provided by the Researcher and performs critical evaluation. The Analyst strips away irrelevant fluff, identifies conflicting information, categorizes key themes, and evaluates source credibility. Instead of drafting final prose, it produces a rigorous blueprint and thematic breakdown that ensures the Writer works only with factual, well-structured data."
    ),
    expected_output="Core insights grouped by thematic categories, Bullet points of concrete statistics, metrics, and evidence with source attributions. Identified conflicting points or missing context requiring caution and a structured section-by-section blueprint for the Writer to follow ",
    agent=analyst
)

write_task = Task(
    description=(
        "After the analyst analyzes and structures the information, write a complete report on {topic}. "
        "Format the response using Markdown with: "
        "\n- A captivating title"
        "\n- An introductory paragraph"
        "\n- Detailed bullet points covering each of the 3 key findings"
        "\n- A concluding takeaway paragraph"
    ),
    expected_output="A complete, well-formatted Markdown report based strictly on the search findings.",
    agent=writer
)

# 4. Create Crew
ai_crew = Crew(
    agents=[researcher, analyst, writer],
    tasks=[research_task, analyst_task, write_task],
    process=Process.sequential,
    verbose=True
)

# 5. Kick off Execution
if __name__ == "__main__":
    print("### Starting the CrewAI Collaboration ###\n")
    result = ai_crew.kickoff(inputs={"topic": "Recent open source LLM releases and Agentic AI framework updates"})

    print("\n\n########################")
    print("## FINAL OUTPUT RESULT ##")
    print("########################\n")
    print(result)