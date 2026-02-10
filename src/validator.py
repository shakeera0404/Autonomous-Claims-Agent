REQUIRED_FIELDS = [
    "insured_name",
    "policy_number",
    "date_of_loss",
    "vehicle_make"
]

def validate_fields(data):
    missing_fields = []

    for field in REQUIRED_FIELDS:
        if not data.get(field):
            missing_fields.append(field)

    status = "COMPLETE" if not missing_fields else "INCOMPLETE"

    return {
        "status": status,
        "missing_fields": missing_fields
    }
