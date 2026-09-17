# Multi-Agent Research System

An autonomous multi-agent framework that collaborates to research topics, analyze raw data, and compile publication-ready markdown reports.

## System Architecture

             +-------------------+
             |    User Prompt    |
             +---------+---------+
                       |
                       v
             +-------------------+
             |     Researcher    | <--- Web Search & Data Scraping
             +---------+---------+
                       | Raw Notes & Sources
                       v
             +-------------------+
             |      Analyst      | <--- Fact-Checking & Structuring
             +---------+---------+
                       | Structured Insights
                       v
             +-------------------+
             |       Writer      | <--- Formatting & Polishing
             +---------+---------+
                       |
                       v
             +-------------------+
             |   Final Report    |
             +-------------------+
			 
			 
			 
---

## Agent Roles & Workflow

| Agent | Responsibility | Primary Outputs |
| :--- | :--- | :--- |
| **Researcher** | Gathers raw facts, statistics, and domain-specific data from web APIs and verified sources. | Raw notes, links, bulleted takeaways |
| **Analyst** | Synthesizes researcher output, identifies key patterns, removes contradictions, and verifies accuracy. | Formatted outline, key data points, core arguments |
| **Writer** | Translates analysis into a polished, engaging, and structured final Markdown deliverable. | Publication-ready report (`.md`) |

---

## Key Features

* **Sequential Execution Pipeline:** Data flows cleanly through stages to prevent context hallucination.
* **Separation of Concerns:** Prompt templates are specialized for each step (retrieval vs. evaluation vs. synthesis).
* **Source Attribution:** Automatically tracks and appends reference citations to the report output.

---

## Getting Started

### 1. Prerequisites
* Python 3.10+
* API Key for an LLM provider (e.g., OpenAI, Anthropic, or Ollama)


### 2. Installation
```bash
git clone https://github.com/rave587/multi-agent-research-team.git
cd multi-agent-research-team
pip install -r requirements.txt			 