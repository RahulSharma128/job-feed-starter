# Notes
- Broke: min_years() took the last number, so "0-2 yrs" became 2 and fresher posts went missing. normalize_city() and dedupe() were case-sensitive, so "Bangalore", "DATA ANALYST" and "pune" didn't match.
- Fixed: min_years() takes the smallest number now, and city aliases and dedupe compare in lowercase. All 3 tests pass and I didn't touch the tests.
- Also changed: dedupe now includes the url (minus the ?utm part). With only company+title+city it deleted 69 different jobs that just shared those three. Now it's 325 -> 300 (exactly the 25 utm copies), with 206 fresher posts.
- Added: search() and GET /jobs?city=Pune&q=analyst in api/jobs.py, using plain http.server. Run it with `python api/jobs.py`. vercel.json is there for deploying. Tests are in tests/test_search.py.
- Threw away: Flask/FastAPI (overkill for one endpoint), the frontend track, pagination.
- Live: https://job-feed-starter-ruddy.vercel.app/jobs?city=Pune&q=analyst (Vercel).
- Limits: the url cleanup drops the whole query string, not only utm params. The root URL has no page, so use /jobs.
