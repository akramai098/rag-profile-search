from sqlalchemy import Column, Integer, String, Text
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class Profile(Base):
    __tablename__ = "profiles"
    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String, nullable=False)
    title = Column(String)
    location = Column(String)
    experience = Column(String)
    skills = Column(Text)
    summary = Column(Text)

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "title": self.title,
            "location": self.location,
            "experience": self.experience,
            "skills": self.skills,
            "summary": self.summary,
        }
