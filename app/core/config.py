from pydantic import BaseModel

class Settings(BaseModel):
    Project_Name: str = "Book Management API"

    SQLALCHEMY_DATABASE_URL: str = "sqlite:///./app.db"

settings = Settings()
