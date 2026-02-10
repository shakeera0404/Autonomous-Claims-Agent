def route_claim(data, validation):
    if validation["status"] == "INCOMPLETE":
        return {
            "route": "MANUAL_REVIEW",
            "explanation": (
                "The FNOL document is missing or contains unclear mandatory fields "
                "such as date of loss. Manual review is required."
            )
        }

    if data.get("injury"):
        return {
            "route": "INJURY_CLAIMS",
            "explanation": (
                "The FNOL indicates bodily injury and is routed to the injury claims workflow."
            )
        }

    return {
        "route": "AUTO_CLAIMS",
        "explanation": (
            "The FNOL contains complete vehicle damage information and can be processed automatically."
        )
    }
