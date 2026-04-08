from sqlalchemy import Column, Integer, String
from db import Base

class Collaborator(Base):
    __tablename__ = "collaborators"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    email = Column(String, unique=True, index=True)
    whatsapp = Column(String, nullable=True)
