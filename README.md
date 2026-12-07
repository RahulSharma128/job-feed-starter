# job-feed-starter (practice repo for a hiring task)

A small Python job feed. `jobfeed/feed.py` cleans `data/jobs.json` (325 fictional posts) into a fresher-only feed.
Run the tests: `pip install pytest && pytest -q`. Three tests fail today. See `ISSUE.md`.

Search API: `python api/jobs.py`, then open `http://localhost:8000/jobs?city=Pune&q=analyst` (JSON, newest first). See `NOTES.md`.

Live: https://job-feed-starter-ruddy.vercel.app/jobs?city=Pune&q=analyst
