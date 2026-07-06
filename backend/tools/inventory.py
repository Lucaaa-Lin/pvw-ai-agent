from tools.sanity import fetch_available_watches


def check_inventory(brand=None, max_price=None, movement=None):
    watches = fetch_available_watches()

    results = []

    for watch in watches:
        if brand and watch.get("brand", "").lower() != brand.lower():
            continue

        if max_price and watch.get("price") and watch["price"] > max_price:
            continue

        if movement and watch.get("movement", "").lower() != movement.lower():
            continue

        results.append(watch)

    return results