from app.core.database import engine, Base
from app.models.task import Task
from sqlalchemy import text

def create_tables():
    print("🔄 Creating database tables...")
    try:

        Base.metadata.create_all(bind=engine)
        print("✅ Tables created successfully!")

        with engine.connect() as conn:
            result = conn.execute(text("SELECT table_name FROM information_schema.tables WHERE table_schema = 'public'"))
            tables = [row[0] for row in result]
            print(f"📊 Tables in database: {tables}")
            
    except Exception as e:
        print(f"❌ Error creating tables: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    create_tables()