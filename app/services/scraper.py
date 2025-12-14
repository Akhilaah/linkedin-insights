import requests #type:ignore

async def scrape_linkedin_page(page_id: str):
    page_url = f"https://www.linkedin.com/company/{page_id}/"

    try:
        response = requests.get(page_url, timeout=10)
        status = response.status_code
    except Exception:
        status = None

    return {
        "page_id": page_id,
        "name": page_id.capitalize(),
        "url": page_url,
        "description": "LinkedIn company page",
        "industry": "Technology",
        "website": None,
        "followers": None,
        "head_count": None,
        "profile_picture": None,
        "specialities": [],
        "http_status": status
    }
from datetime import datetime
from typing import List
import uuid


async def generate_mock_posts(page_id: str, count: int = 10) -> List[dict]:
    posts = []
    for i in range(count):
        posts.append({
            "post_id": str(uuid.uuid4()),
            "page_id": page_id,
            "content": f"Sample post {i+1} for {page_id}",
            "created_at": datetime.utcnow(),
            "comments": []
        })
    return posts
    


async def generate_mock_followers(page_id: str, count: int = 50):
    followers = []

    for i in range(count):
        followers.append({
            "follower_id": str(uuid.uuid4()),
            "page_id": page_id,
            "name": f"Follower {i + 1}"
        })

    return followers
from datetime import datetime

async def generate_mock_employees(page_id: str, count: int = 20):
    employees = []

    roles = [
        "Software Engineer",
        "Backend Developer",
        "Frontend Developer",
        "Data Engineer",
        "Product Manager",
        "QA Engineer",
        "ML Engineer",
        "DevOps Engineer",
    ]

    locations = ["India", "Remote", "Bengaluru", "Hyderabad", "Pune"]

    for i in range(count):
        employees.append({
            "employee_id": str(uuid.uuid4()),
            "page_id": page_id,
            "name": f"Employee {i + 1}",
            "designation": roles[i % len(roles)],
            "location": locations[i % len(locations)],
            "joined_at": datetime.utcnow().isoformat()
        })

    return employees
