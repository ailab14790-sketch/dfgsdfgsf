import os

from crewai import Agent, Task, Crew, Process, LLM
from crewai.tools import BaseTool
from pydantic import BaseModel, Field
from ddgs import DDGS


class SearchInput(BaseModel):
    query: str = Field(
        description="Topic to search on the internet"
    )


class DuckDuckGoTool(BaseTool):
    name: str = "DuckDuckGo Search"
    description: str = (
        "Search the internet and return useful results "
        "with titles, descriptions and URLs."
    )
    args_schema: type[BaseModel] = SearchInput

    def _run(self, query: str) -> str:
        try:
            results = DDGS().text(query, max_results=5)

            if not results:
                return "No search results found."

            output = []
            for result in results:
                output.append(
                    f"Title: {result.get('title', 'N/A')}\n"
                    f"URL: {result.get('href', 'N/A')}\n"
                    f"Description: {result.get('body', 'N/A')}"
                )

            return "\n\n".join(output)

        except Exception as error:
            return f"Search error: {error}"


def run_research(topic: str) -> str:
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("GEMINI_API_KEY is missing.")

    llm = LLM(
        model="gemini/gemini-2.5-flash",
        api_key=api_key,
        temperature=0.3,
    )

    search_tool = DuckDuckGoTool()

    researcher = Agent(
        role="Professional AI Research Analyst",
        goal=(
            "Research topics using web search and generate "
            "accurate, detailed reports."
        ),
        backstory=(
            "You are an experienced research analyst who "
            "explains complex topics in simple language."
        ),
        llm=llm,
        tools=[search_tool],
        verbose=False,
        allow_delegation=False,
        max_iter=8,
    )

    research_task = Task(
        description="""
Research the following topic:

{topic}

Instructions:
1. Search the internet using DuckDuckGo.
2. Find relevant information.
3. Analyze the search results.
4. Explain the topic in simple language.
5. Include important facts and findings.
6. Discuss advantages and disadvantages where relevant.
7. Use clear headings.
8. Write a conclusion.
9. Include actual source URLs returned by the search tool.

Never invent facts or references. Mention uncertainty where necessary.
""",
        expected_output="""
A detailed research report containing:
1. Introduction
2. Background
3. Main Research Findings
4. Detailed Explanation
5. Advantages and Disadvantages
6. Conclusion
7. References and URLs
""",
        agent=researcher,
    )

    crew = Crew(
        agents=[researcher],
        tasks=[research_task],
        process=Process.sequential,
        verbose=False,
    )

    result = crew.kickoff(inputs={"topic": topic})
    return result.raw


if __name__ == "__main__":
    print(run_research("Benefits and risks of artificial intelligence"))
