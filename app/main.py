from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers.calculator import route as calculator_route
from routers.history import route as history_route
from sqlalchemy import create_engine, text




app = FastAPI(title="Mini Calculator API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

engine = create_engine('mysql+mysqlconnector://root:password@database/appdb')

@app.get("/")
def read_root():
    return {"message": "FastAPI + MySQL running!"}

@app.get("/test-db")
def test_db():
    with engine.connect() as conn:
        result = conn.execute(text("SELECT 1"))
        return {"db_result": result.fetchone()[0]}
    

app.include_router(calculator_route)
app.include_router(history_route)