from sqlalchemy import Column, Integer, String
from sqlalchemy.types import JSON
from sqlalchemy.orm import declarative_base

Base = declarative_base()

class Camera(Base):
    __tablename__ = "cameras"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    location = Column(String)
    cluster = Column(String)
    ip_address = Column(String)
    rtsp_url = Column(String, unique=True, index=True)
    status = Column(String, default="Inactive")
    settings = Column(JSON)
