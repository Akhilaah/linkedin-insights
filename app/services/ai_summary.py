import asyncio
from cachetools import TTLCache  # type: ignore

# Cache with 5-minute TTL
ai_summary_cache = TTLCache(maxsize=100, ttl=300)


async def generate_ai_summary(
    page: dict,
    followers: list,
    posts: list,
    employees: list,
):
    page_id = page.get("page_id")

    # ✅ Cache check
    if page_id in ai_summary_cache:
        return {
            "cached": True,
            "summary": ai_summary_cache[page_id],
        }

    # ✅ Simulate async LLM / API call
    await asyncio.sleep(0.5)

    followers_count = len(followers)
    posts_count = len(posts)
    employees_count = len(employees)

    summary = {
        "company_type": page.get("industry", "Unknown"),
        "audience_type": "Technology professionals and engineers",
        "engagement_level": "High" if posts_count > 5 else "Moderate",
        "hiring_signal": "Likely hiring" if employees_count > 10 else "Limited hiring",
        "insights": [
            f"The company operates in the {page.get('industry', 'Unknown')} sector.",
            f"It has around {followers_count} followers indicating steady interest.",
            f"Content activity includes {posts_count} recent posts.",
            f"The organization has approximately {employees_count} employees.",
            "Audience consists primarily of professionals interested in technology and innovation.",
        ],
    }

    # ✅ Store in cache
    ai_summary_cache[page_id] = summary

    return {
        "cached": False,
        "summary": summary,
    }
