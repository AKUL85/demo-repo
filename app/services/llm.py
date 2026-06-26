import os
import json

from dotenv import load_dotenv

from openai import OpenAI


load_dotenv()



client = OpenAI(

    api_key=os.getenv(
        "XAI_API_KEY"
    ),

    base_url=
    "https://api.x.ai/v1"
)



def ask_grok(message,case):


    prompt=f"""

You are a financial customer support AI.

Your job:

Analyze the ticket using evidence.

Rules:

1. Use case data first.
2. Do not guess.
3. If evidence is missing escalate.
4. Never ask for OTP PIN password.
5. Never promise refund.
6. Return JSON only.


Customer message:

{message}


Case information:

{case}



Return exactly:


{{
"category":"",
"confidence":0,
"evidence":[],
"decision":"",
"risk_level":"",
"escalate":false,
"summary":"",
"customer_reply":""
}}

"""


    response = client.chat.completions.create(

        model="grok-3-mini",

        temperature=0,

        messages=[
            {
              "role":"user",
              "content":prompt
            }
        ]
    )


    text=response.choices[0].message.content


    return json.loads(text)