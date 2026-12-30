# fastapi 패키지에서 FastAPI 클래스를 가져온다.
from fastapi import FastAPI

app = FastAPI(title="상품 API")

# GET, POST, PUT, PATCH, DELETE

# 데코레이터 문법
# URL 경로 / -> 서버의 루트 경로
@app.get("/")
def root():
    return {"message" : "Hello World"}

# http://127.0.0.1/ping
@app.get("/ping")
def check_server():
    return {"status": "pong"}

# 경로 데코레이터
# /posts/[id]
# http://127.0.0.1:8000/items/123
@app.get("/items/{item_id}")
def read_item(item_id : int):
    return {"item_id" : item_id}
