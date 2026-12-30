# fastapi 패키지에서 FastAPI 클래스를 가져온다.
from fastapi import FastAPI
from routers.items import router as items_router

app = FastAPI(title="상품 API")

# GET, POST, PUT, PATCH, DELETE

# 데코레이터 문법
# URL 경로 / -> 서버의 루트 경로
@app.get("/")
def root():
    return {"message" : "Hello World"}
@app.get("/test")
def root2():
    return {"message" : "Hello World2"}

# http://127.0.0.1:8000/ping
@app.get("/ping")
def check_server():
    return {"status": "pong"}

# 상품에 관련된 라우터를 FastAPI 등록
app.include_router(items_router)