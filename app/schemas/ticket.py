from pydantic import BaseModel
from typing import List


class TicketRequest(BaseModel):

    message:str
    case:dict



class TicketResponse(BaseModel):

    category:str

    confidence:float

    evidence:List[str]

    decision:str

    risk_level:str

    escalate:bool

    summary:str

    customer_reply:str