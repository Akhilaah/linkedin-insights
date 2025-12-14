import uuid
from app.storage.sqlite_store import SQLiteStore

store = SQLiteStore()
PAGE_ID = ""
employees = []
for i in range(10):
    employees.append({
        "employee_id": str(uuid.uuid4()),
        "page_id": PAGE_ID,
        "name": f"Employee {i+1}",
        "title": "Software Engineer",
        
    })
store.save_employees(employees)
print("Inserted", len(employees), "employees into SQLite")
