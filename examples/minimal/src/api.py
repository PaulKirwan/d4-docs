# @arch-id: SYS-DEMO.CNT-API
# @arch-rel: REL-OPERATOR-API-01


def review_exception(payment_id: str) -> dict:
    """Allow an operations analyst to review a payment exception."""
    return {"payment_id": payment_id, "status": "reviewed"}
