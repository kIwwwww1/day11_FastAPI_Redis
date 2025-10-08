from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session
import redis
import json
from main import create_test_data, engine, User

app = FastAPI()
redis_client = redis.Redis(host='localhost', port=6379)
# create_test_data()

class CreateUser(BaseModel):
    name: str = Field(min_length=2)
    age: int = Field(ge=12)

class CreateArticle(BaseModel):
    title: str = Field(min_length=5)
    content: str = Field(min_length=10)

@app.get('/users/{user_id}')    
def get_user_id(user_id: int):
    cache_key = f'user:{user_id}'
    cached = redis_client.get(cache_key)
    if cached is not None:
        print(f'Взяли из памяти | Осталось жить: {redis_client.ttl(cache_key)}')
        return json.loads(cached)
    else:
        with Session(engine) as session:    
            user = session.query(User).filter_by(id=user_id).first()
            if user is None:
                raise HTTPException(status_code=404, detail="User not found")
            user_data = {'name': user.name, 'age': user.age}
            redis_client.set(cache_key, json.dumps(user_data))
            redis_client.expire(cache_key, 30)
            print('Взяли из БД и добавили в память')
            return user_data
        

@app.get('/user_visits')
def visits():
    if redis_client.get('visits') is None:
        redis_client.setex(name='visits', time=30, value=1)
    new = redis_client.incr(name='visits')
    return f'вы обратились: {new} | Осталось жить {redis_client.ttl('visits')}'

    