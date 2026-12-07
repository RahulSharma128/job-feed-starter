from jobfeed.feed import search

JOBS = [
    {"company": "A", "title": "Data Analyst", "city": "pune", "experience": "0-2 yrs", "posted_on": "2026-11-02"},
    {"company": "A", "title": "DATA ANALYST", "city": "PUNE", "experience": "0-2 yrs", "posted_on": "2026-11-03"},  # dup
    {"company": "B", "title": "Business Analyst", "city": "Pune", "experience": "Fresher", "posted_on": "2026-11-09"},
    {"company": "C", "title": "Senior Analyst", "city": "Pune", "experience": "5+ years", "posted_on": "2026-11-20"},
    {"company": "D", "title": "Data Analyst", "city": "bangalore", "experience": "Internship", "posted_on": "2026-11-15"},
]

def test_search_filters_dedupes_and_sorts_newest_first():
    got = search(JOBS, city="PUNE", role_contains="analyst")
    assert [j["company"] for j in got] == ["B", "A"]
    assert all(j["city"] == "Pune" for j in got)

def test_search_city_alias_and_fresher_only_flag():
    assert [j["company"] for j in search(JOBS, city="Bangalore")] == ["D"]
    assert "C" in [j["company"] for j in search(JOBS, fresher_only=False)]
    assert "C" not in [j["company"] for j in search(JOBS)]
