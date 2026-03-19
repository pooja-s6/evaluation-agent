"""Database Configuration - PostgreSQL Connection Setup

Provides SQLAlchemy database engine and session management
for persistent storage of evaluation results and admin data.

Database: evaluation_agent (PostgreSQL)
"""

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from app.config import settings

# ============================================================================
# Database Configuration
# ============================================================================

# Get database URL from environment
DATABASE_URL = settings.database_url

print(f"DATABASE: Configuring PostgreSQL connection")
print(f"DATABASE: {DATABASE_URL.split('@')[1] if '@' in DATABASE_URL else 'URL'}")

# Create SQLAlchemy engine
engine = create_engine(
    DATABASE_URL,
    echo=True,  # Set to True for SQL query logging - helps debug
    pool_size=10,
    max_overflow=20,
    pool_pre_ping=True,  # Verify connections before using
)

# Create session factory
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

# Base class for all models
Base = declarative_base()


# ============================================================================
# Database Session Dependency - For FastAPI dependency injection
# ============================================================================

def get_db():
    """Provides database session for route handlers
    
    Usage in routes:
        @router.post("/endpoint")
        async def my_endpoint(db: Session = Depends(get_db)):
            # use db here
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# ============================================================================
# Create Tables Function - Called at app startup
# ============================================================================

def create_tables():
    """Create all database tables at app startup
    
    This function must be called in app/main.py at startup to ensure
    all tables exist before the API handles requests.
    
    Returns:
        bool: True if successful, False if error occurred
    """
    try:
        # Import models AFTER Base is defined to avoid circular imports
        from app.models.db_models import Evaluation, GrammarQuestion, Passage
        
        print("DATABASE: ✅ Models imported successfully")
        print(f"DATABASE: Creating tables from 3 models...")
        
        # Create all tables
        Base.metadata.create_all(bind=engine)
        print("DATABASE: ✅ Tables created/verified successfully")
        return True
    
    except Exception as e:
        print(f"DATABASE: ❌ Error creating tables: {e}")
        return False
