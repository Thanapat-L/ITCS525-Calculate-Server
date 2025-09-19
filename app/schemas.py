import datetime
from pydantic import BaseModel

class BaseExpression(BaseModel):
    expr: str


class ExpressionIn(BaseExpression):
    pass


class Expression(ExpressionIn):
    pass


class ExpressionOut(ExpressionIn):
    timestamp: str = datetime.datetime.now().isoformat() + "Z"
    result: float


class CalculatorLog(ExpressionOut):
    pass
