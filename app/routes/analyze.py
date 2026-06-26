from fastapi import APIRouter

from app.schemas.ticket import (
    TicketRequest,
    TicketResponse
)

from app.services.reasoning import analyze_ticket



router = APIRouter()



@router.post(
    "/analyze",
    response_model=TicketResponse
)
def analyze(
    ticket:TicketRequest
):

    result = analyze_ticket(
        ticket.message,
        ticket.case
    )


    return result