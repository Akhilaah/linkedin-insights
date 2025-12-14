from fastapi import APIRouter, Query, HTTPException  # type: ignore
from app.services.scraper import (
    scrape_linkedin_page,
    generate_mock_posts,
    generate_mock_followers,
    generate_mock_employees,
)  # type: ignore
from app.storage import store  

router = APIRouter(prefix="/pages", tags=["Pages"])

@router.get("/{page_id}")
async def get_page(page_id: str):
    try:
        page = store.get_page(page_id)
        if page:
            return page

        scraped_data = scrape_linkedin_page(page_id)
        store.save_page(scraped_data)
        return scraped_data

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
        
@router.get("")
async def list_pages(
    name: str | None = None,
    industry: str | None = None,
    skip: int = 0,
    limit: int = 10,
):
    try:
        pages = store.list_pages(
            name=name,
            industry=industry,
            skip=skip,
            limit=limit,
        )

        return {
            "count": len(pages),
            "pages": pages,
        }

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
        
@router.get("/{page_id}/posts")
async def get_posts(
   page_id: str,
   skip: int = Query(0, ge=0),
   limit: int = Query(10, le=25),
):
    posts = store.get_posts(page_id, skip, limit)

    
    if not posts:
        posts = generate_mock_posts(page_id, count=15)
        store.save_posts(posts)

    return {
        "page_id": page_id,
        "count": len(posts),
        "posts": posts,
    }

@router.get("/{page_id}/employees")
async def get_employees(
    page_id: str,
    skip: int = Query(0, ge=0),
    limit: int = Query(20, le=50),
):
    employees = store.get_employees(page_id, skip, limit)

    if not employees:
        employees = generate_mock_employees(page_id, count=25)
        store.save_employees(employees)

    return {
        "page_id": page_id,
        "count": len(employees),
        "employees": employees,
    }

@router.get("/{page_id}/followers")
async def get_followers(
    page_id: str,
    skip: int = Query(0, ge=0),
    limit: int = Query(10, le=50),
):
    followers = store.get_followers(page_id, skip, limit)

    if not followers:
        followers = generate_mock_followers(page_id, count=50)
        store.save_followers(followers)

    return {
        "page_id": page_id,
        "count": len(followers),
        "followers": followers,
    }
from app.services.ai_summary import generate_ai_summary, ai_summary_cache
@router.get("/{page_id}/ai-summary")
async def get_ai_summary(page_id: str):
    # Cache check
    if page_id in ai_summary_cache:
        return {
            "page_id": page_id,
            "cached": True,
            "summary": ai_summary_cache[page_id],
        }
    page = store.get_page(page_id)
    if not page:
        raise HTTPException(status_code=404, detail="Page not found")
    followers = store.get_followers(page_id)
    posts = store.get_posts(page_id)
    employees = store.get_employees(page_id)
    summary = await generate_ai_summary(page, followers, posts, employees)
    ai_summary_cache[page_id] = summary
    return {
        "page_id": page_id,
        "cached": False,
        "summary": summary,
    }
