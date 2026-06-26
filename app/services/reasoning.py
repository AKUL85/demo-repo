from app.services.llm import ask_grok
from app.services.safety import safety_check



def analyze_ticket(message,case):


    try:

        result = ask_grok(
            message,
            case
        )


        result = safety_check(
            result
        )


        return result


    except Exception:


        return {

        "category":"unknown",

        "confidence":0,

        "evidence":[
            "AI service unavailable"
        ],

        "decision":
        "manual_review",

        "risk_level":
        "high",

        "escalate":True,

        "summary":
        "Unable to process request",

        "customer_reply":
        "Your request needs manual review."

        }