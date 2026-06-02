
import uuid
from datetime import datetime, timezone
from sqlalchemy import (
    Column, String, Integer, Float, DateTime
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship
 
from database import Base
 
 
class Activity(Base):
    """Model for storing job activity metrics."""
    __tablename__ = 'activities'
   
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    proposals = Column(String)  # "15 to 20", "50+", "0"
    interviewing = Column(String)  # "0", "1", "5"
    invites_sent = Column(String)  # "0", "2", "3"
    unanswered_invites = Column(String)  # "0", "1", "2"
    last_viewed_by_client = Column(String)  # "4 hours ago", ""
   
    # Extracted numeric fields for better querying
    proposals_min = Column(Integer)  # 15
    proposals_max = Column(Integer)  # 20
    interviewing_count = Column(Integer)  # 0
    invites_sent_count = Column(Integer)  # 0
    unanswered_invites_count = Column(Integer)  # 0
    last_viewed_hours_ago = Column(Float)  # 4.0
   
    created_at = Column(DateTime, default=datetime.now(timezone.utc))
    updated_at = Column(DateTime, default=datetime.now(timezone.utc), onupdate=datetime.now(timezone.utc))
   
    # Relationships
    job = relationship("Job", back_populates="activity", uselist=False)
   
    def __repr__(self):
        return f"<Activity(proposals='{self.proposals}', interviewing='{self.interviewing}')>"



