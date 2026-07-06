from tools.inventory import check_inventory


def run_agent(message: str):
    message_lower = message.lower()

    brand = None
    max_price = None

    if "omega" in message_lower:
        brand = "Omega"

    if "rolex" in message_lower:
        brand = "Rolex"

    if "5000" in message_lower:
        max_price = 5000

    watches = check_inventory(brand=brand, max_price=max_price)

    if not watches:
        return "I couldn't find any matching watches at the moment."

    reply = "Based on your request, I found these available watches:\n\n"

    for watch in watches:
        reply += f"- {watch['name']} — ${watch['price']}, {watch['movement']}\n"

    return reply