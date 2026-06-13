def needs_approval(question):

    sensitive_keywords = [
        "refund",
        "fee refund",
        "scholarship",
        "disciplinary",
        "complaint",
        "fee waiver"
    ]

    question = question.lower()

    for keyword in sensitive_keywords:

        if keyword in question:

            return True

    return False