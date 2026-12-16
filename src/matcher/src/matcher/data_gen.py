import csv
import random
from pathlib import Path
from datetime import datetime, timedelta


def generate_dataset(seed=42, output_dir="data/synthetic"):
    rng = random.Random(seed)
    output = Path(output_dir)
    output.mkdir(parents=True, exist_ok=True)

    skills = ["Python", "python ", "Java", "JavaScript",
              "Node.js", "NodeJS", "SQL", "Excel", "React"]
    cities = ["Lahore", "Islamabad", "Karachi", "Rawalpindi"]

    candidates = []
    for i in range(300):
        selected = rng.sample(skills, rng.randint(0, 5))
        candidates.append({
            "candidate_id": f"C{i+1:03}",
            "city": rng.choice(cities),
            "years_exp": rng.randint(0, 10),
            "raw_skills": "|".join(selected),
            "resume_text": "Skills: " + ", ".join(selected)
        })

    jobs = []
    titles = ["Python Developer", "Data Analyst", "Web Developer"]
    for i in range(60):
        jobs.append({
            "job_id": f"J{i+1:03}",
            "title": rng.choice(titles),
            "required_skills": rng.choice(skills),
            "preferred_skills": rng.choice(skills),
            "created_at": (datetime(2026, 6, 1) +
                           timedelta(days=i * 3)).isoformat()
        })

    applications = []
    for i in range(1200):
        applications.append({
            "candidate_id": rng.choice(candidates)["candidate_id"],
            "job_id": rng.choice(jobs)["job_id"],
            "applied_at": (datetime(2026, 6, 1) +
                           timedelta(days=rng.randint(0, 180))).isoformat(),
            "shortlisted": rng.randint(0, 1)
        })

    for filename, data in [
        ("candidates.csv", candidates),
        ("jobs.csv", jobs),
        ("applications.csv", applications)
    ]:
        with (output / filename).open("w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=data[0].keys())
            writer.writeheader()
            writer.writerows(data)

    return candidates, jobs, applications
