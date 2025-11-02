from sqlalchemy import Column, Integer, String, Text, DateTime, func, create_engine
from database import Base

# Step 2: Define the URL table as a Python class
class URL(Base):
    __tablename__ = "urls"

    id = Column(Integer, primary_key=True, index=True)
    shortened_url = Column(String(255), unique=True, nullable=False)
    original_url = Column(Text, nullable=False)
    redirect_url = Column(Text, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now()
    )