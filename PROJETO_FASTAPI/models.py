from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class Profile(Base):
    __tablename__ = "profiles"
    id = Column(Integer, primary_key=True, index=True)
    perfil_nome = Column(String)
    user = relationship("User", back_populates="profile", uselist=False)

class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    email = Column(String, unique=True, index=True)
    password = Column(String)
    id_profile = Column(Integer, ForeignKey("profiles.id"))
    
    
    profile = relationship("Profile", back_populates="user")