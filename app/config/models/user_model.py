 

import uuid

from sqlalchemy import String,Column,Date
from app.config.database import Base
import uuid
from sqlalchemy.dialects.postgresql import UUID

class User(Base):
    __tablename__="users"
    uid=Column(UUID(as_uuid=True),primary_key=True,default=uuid.uuid4)
    first_name=Column(String)
    last_name=Column(String)
    username=Column(String,unique=True,index=True)
    email=Column(String,unique=True,index=True)
    role=Column(String,default="user",index=True)
    dob=Column(Date)
    phone=Column(String,unique=True,index=True)
    password=Column(String)
    profile_img=Column(String,default=None)
