![Status](https://badgen.net/badge/status/in%20progress/yellow)
![Python](https://badgen.net/badge/Python/3.14/blue)
![LLM](https://badgen.net/badge/LLM/Ollama%20LLaMA3/purple)
![Database](https://badgen.net/badge/Database/SQLite/orange)
![Version Control](https://badgen.net/badge/Version%20Control/GitHub/pink)

# Job Skills Tracker

Your personal job search copilot. Scrapes OCC Mundial daily, matches postings against your skill profile, and surfaces only the ones worth your time.

## The problem

Reviewing 1100+ job postings manually every day is not realistic. Most postings are irrelevant. A few are perfect matches. Finding those few should take seconds, not hours.

## How it works

1. You build your profile by chatting with the copilot. Tell it what you know, what you have built, what you are learning. It remembers everything and keeps your profile updated.
2. Every day the scraper pulls fresh postings from OCC Mundial.
3. The match engine compares your profile against each posting and scores the fit.
4. The copilot surfaces only the matches worth your time, with an explanation of why each one fits.

## Interface

Split panel layout. Copilot on the left, job matches on the right. Three tabs on the right panel:

- Vacantes de hoy: today's matches, fresh postings only
- Mi perfil: your skill profile as the LLM understands it
- Tracker: your personal application CRM, status per posting

## Tech stack

- Python
- Playwright (scraping JS-rendered pages)
- BeautifulSoup (HTML parsing)
- Ollama + LLaMA 3 (local LLM, runs on Apple Silicon)
- SQLite (local database)
- Flask (web interface, coming soon)
- cron job (daily automation)

## Roadmap

| Stage | Description | Status |
|---|---|---|
| 1 | Conversational profile builder | In progress |
| 2 | Scraper harvests daily postings from OCC | Pending |
| 3 | Match engine scores postings against profile | Pending |
| 4 | Split panel UI with copilot and matches | Pending |
| 5 | Application tracker | Pending |
| 6 | Market-wide skills trend tracker | Future |
| 7 | Additional sources: LinkedIn, Indeed, Computrabajo | Future |

## Running locally

Requirements: Python 3.12+, Ollama installed and running.

```bash
git clone https://github.com/franciscoxcode/job-skills-tracker.git
cd job-skills-tracker
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
playwright install chromium
```