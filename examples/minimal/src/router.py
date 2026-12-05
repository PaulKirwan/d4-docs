# @arch-id: SYS-DEMO.CNT-API.CMP-ROUTER
# @arch-rel: REL-API-PAYMENTS-01


def send_payment(amount: int) -> dict:
    """Send a payment request to the external provider."""
    return {"amount": amount, "status": "sent"}
