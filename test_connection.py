from app.core.database import engine, Base
from app.core.config import Config
from app.models.task import Task

def test_connection():
    try:
        with engine.connect() as connection:
            print("✅ Connection to PostgreSQL successful!")
            print(f"📊 Database URL: {Config.DATABASE_URL}")
        
        Base.metadata.create_all(bind=engine)
        print("✅ Tables created successfully!")
        
    except Exception as e:
        print(f"❌ Connection failed: {e}")

if __name__ == "__main__":
    test_connection()