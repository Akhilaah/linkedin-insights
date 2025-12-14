import uuid
from app.storage.sqlite_store import SQLiteStore

store = SQLiteStore()
PAGE_ID = "deepsolv"

posts = []

for i in range(10):
    posts.append({
        "post_id": str(uuid.uuid4()),
        "page_id": PAGE_ID,
        "content": f"Sample post {i+1} for {PAGE_ID}",
        "likes": i * 5
    })

store.save_posts(posts)
print("Inserted posts into SQLite")
