def process_request(user_input):

    text = user_input.lower()

    # BOOK
    if "book" in text:
        return {
            "intent": "book",
            "doctor": "cardiologist",
            "date": "tomorrow",
            "time": ""
        }

    # CANCEL
    if "cancel" in text:
        return {
            "intent": "cancel",
            "doctor": "",
            "date": "",
            "time": ""
        }

    # RESCHEDULE
    if "reschedule" in text:
        return {
            "intent": "reschedule",
            "doctor": "",
            "date": "friday",
            "time": ""
        }

    return {
        "intent": "unknown",
        "doctor": "",
        "date": "",
        "time": ""
    }