import math
from schemas import Expression,CalculatorLog
from asteval import Interpreter
from fastapi import APIRouter,Depends
from dependencies import expand_percent,get_history

route = APIRouter()
aeval = Interpreter(minimal=True, usersyms={"pi": math.pi, "e": math.e})


@route.post("/calculate")
def calculate(expr: str, history = Depends(get_history)):
    try:
        expr = expr.replace('÷','/').replace('×','*')
        code = expand_percent(expr)
        result = aeval(code)

        if aeval.error:
            msg = "; ".join(str(e.get_error()) for e in aeval.error)
            aeval.error.clear()
            return {"ok": False, "expr": expr, "result": "", "error": msg}
        history.appendleft(CalculatorLog(expr=Expression(expr=expr).expr, result=float(result)))
        return {"ok": True, "expr": expr, "result": result, "error": ""}
    except Exception as e:
        return {"ok": False, "expr": expr, "error": str(e)}
