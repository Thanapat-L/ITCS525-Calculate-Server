from fastapi import APIRouter,Depends
from dependencies import get_history

route = APIRouter()


@route.get("/history")
def Retrun_history(history = Depends(get_history)):
    return list(history)


@route.delete("/history")
def Delete_history(history = Depends(get_history)):
    history.clear()
    return {"ok": True, "cleared": True}