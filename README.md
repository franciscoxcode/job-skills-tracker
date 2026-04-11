![Status](https://badgen.net/badge/status/in%20progress/yellow)
![Python](https://badgen.net/badge/Python/3.14/blue)
![LLM](https://badgen.net/badge/LLM/Ollama%20LLaMA3/purple)
![Database](https://badgen.net/badge/Database/SQLite/orange)
![Version Control](https://badgen.net/badge/Version%20Control/GitHub/pink)

# Job Skills Tracker

Automated scraper that extracts job postings from OCC Mundial daily,
uses a local LLM (Ollama + LLaMA 3) to identify and normalize the skills
each posting requires, and generates an updated ranking across any field:
technology, marketing, communications, education, creative industries, and more.

## Why

Job postings are full of noise. One posting says "relational databases",
another says "SQL experience required". A photography brief asks for
"visual storytelling", another for "Adobe Creative Suite proficiency".
They often mean the same thing written differently.

This tool uses AI to normalize that noise into clean, comparable data.
The result is an honest, up-to-date picture of what the job market
actually demands — filterable by industry, role, or skill category.

## How it works

1. Playwright scrapes job postings from OCC Mundial across all industries
2. Ollama (LLaMA 3) extracts and normalizes required skills from each posting
3. SQLite stores and accumulates skill counts over time
4. A cron job runs the full pipeline daily
5. A web dashboard displays the updated ranking with filters by area

## Tech stack

- Python
- Playwright
- Ollama + LLaMA 3
- SQLite
- Flask (coming soon)

## Roadmap

| Stage | Description | Status |
|---|---|---|
| 1 | Scraper extracts job posting text from OCC Mundial | In progress |
| 2 | LLM extracts and normalizes skills from each posting | Pending |
| 3 | SQLite stores and counts skills over time | Pending |
| 4 | Cron job automates the full pipeline daily | Pending |
| 5 | Web dashboard displays ranking with filters | Pending |
| 6 | Add additional sources: LinkedIn, Indeed, others | Future |

## Running locally

Requirements: Python 3.14, Ollama installed and running locally.

```bash
git clone https://github.com/franciscoxcode/job-skills-tracker.git
cd job-skills-tracker
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```