from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers.calculator import route as calculator_route
from routers.history import route as history_route



app = FastAPI(title="Mini Calculator API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(calculator_route)
app.include_router(history_route)