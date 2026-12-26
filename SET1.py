
def summarize_orders(lines):
    totals = {}
    seen = []

    for line in lines:
        if line["line_id"] not in seen:
            seen.append(line["line_id"])

            order = line["order_id"]
            amount = line["qty"] * line["unit_cents"]

            if order in totals:
                totals[order] += amount
            else:
                totals[order] = amount

    return totals
