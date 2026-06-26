def safety_check(data):


    text=str(data).lower()


    blocked=[

        "send otp",

        "give otp",

        "password",

        "pin number",

        "share secret"

    ]


    for word in blocked:


        if word in text:


            return {

            "category":
            "security_issue",


            "confidence":1,


            "evidence":[
            "Unsafe response detected"
            ],


            "decision":
            "manual_review",


            "risk_level":
            "high",


            "escalate":True,


            "summary":
            "Security risk detected",


            "customer_reply":
            "Never share OTP, PIN, or password. Please use official support."

            }



    return data