from app.db.sqlite import engine
from app.db.models import Base

Base.metadata.create_all(bind=engine)
print("SQLite DB initialized")
