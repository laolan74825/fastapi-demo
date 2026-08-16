from fastapi import FastAPI
from datetime import datetime
from pydantic import BaseModel



app = FastAPI()

# @app.get("/")
# async def root():
#     return {"message": "Hello World"}


class User(BaseModel):
    id: int
    name: str = "John Doe"
    signup_ts: datetime | None = None
    friends: list[int] = []



external_data = {
    "id": 0,
    "signup_ts": "2019-06-21 08:10",
    "friends": [1, "2", b"3"],
}

user = User(**external_data)
print(user)
print(user.id)

#修改文件
