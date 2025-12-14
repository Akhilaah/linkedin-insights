LinkedIn Insights API

This project is a backend service that simulates LinkedIn company page insights.
It provides APIs to fetch company pages, posts, employees, followers, and generates AI-powered summaries.
Built using FastAPI, SQLite, Async programming, Caching, and Docker.

Tech Stack

Backend: FastAPI (Python 3.11)
Database: SQLite (SQLAlchemy ORM)
Async: asyncio
Caching: TTLCache
Containerization: Docker
API Docs: Swagger
API Testing: Postman

The project focuses on API design, clean architecture, data modeling, persistence, caching, async processing, and containerization rather than aggressive scraping.

Features

Fetch LinkedIn-style company page data
List company pages with filtering and pagination
Retrieve posts, employees, and followers for a page
Generate an AI-style summary based on engagement data
SQLite persistence using SQLAlchemy
In-memory caching with TTL
Asynchronous API endpoints
Dockerized application for easy setup

API Endpoints
Pages
GET /pages/{page_id} – Get page details
GET /pages – List pages (supports name, industry, skip, limit)

Page Data
GET /pages/{page_id}/posts
GET /pages/{page_id}/employees
GET /pages/{page_id}/followers

AI Summary
GET /pages/{page_id}/summary
Returns a generated summary based on followers, posts, and employees.

AI Summary Implementation

The AI summary is generated asynchronously using structured heuristics derived from available data such as:
Industry
Number of posts
Number of followers
Employee count
To improve performance, summaries are cached in-memory using a TTL of 5 minutes.
This design simulates how an LLM-based system would behave while remaining lightweight and testable.


Caching
Implemented using cachetools.TTLCache
Cached summaries expire after 300 seconds
Reduces repeated computation and improves response time

Asynchronous Design

All AI summary generation uses async functions
I/O-bound operations are designed to be async-ready
Enables easy integration with real LLM APIs or external services later

Database Design

SQLite is used with SQLAlchemy ORM
Separate tables for:
Pages
Posts
Employees
Followers
Relationships are linked via page_id
Designed to support pagination and future extensions

Note on LinkedIn Data

LinkedIn restricts access to many fields without authentication and dynamically renders data.
This project does not attempt to bypass platform restrictions.
When data is unavailable:
Structured fallback data is generated
Schema supports real values if authenticated APIs or automation are added later

Docker Setup
Build the image
docker build -t linkedin-insights .

Run the container
docker run -p 8000:8000 linkedin-insights

The API will be available at:
http://localhost:8000

Swagger docs:
http://localhost:8000/docs

How to Run Locally (Without Docker)
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
PYTHONPATH=. python scripts/init_db.py
uvicorn app.main:app --reload

API Testing (Postman)

A Postman collection is included to make API testing and review easier.
postman/LinkedIn_Insights_API.postman_collection.json
The collection contains:
All implemented endpoints
Query parameters and pagination
Sample requests for pages, posts, employees, followers, and AI summary
The API can be tested directly using this collection after running the server locally or via Docker.

Design Decisions & Notes

Database models were defined first to ensure consistent entity relationships.
A layered architecture was used to keep API, services, and storage logic independent.
Tried using Mongodb but macos compatibility issues were occuring
SQLite was chosen for reliability and ease of setup during development.
The storage layer is abstracted and can be replaced with MongoDB or another database without changing API routes.
The system was built incrementally and tested endpoint-by-endpoint.

This project demonstrates backend system design, clean API implementation, async processing, caching, and containerization while respecting platform constraints.