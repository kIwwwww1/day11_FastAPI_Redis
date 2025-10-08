from fastapi import FastAPI
from pydantic import BaseModel, Field
import redis
from main import create_test_data

app = FastAPI()
redis_client = redis.Redis(host='localhost', port=6379)
# create_test_data()

class CreateUser(BaseModel):
    name: str = Field(min_length=2)
    age: int = Field(ge=12)

class CreateArticle(BaseModel):
    title: str = Field(min_length=5)
    content: str = Field(min_length=10)
