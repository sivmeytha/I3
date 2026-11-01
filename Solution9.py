def electricity_bill(kwh):
    if kwh < 0:
        return None

    tier1 = min(max(kwh, 0), 50)
    tier2 = min(max(kwh - 50, 0), 150)
    tier3 = max(kwh - 200, 0)

    cost = (tier1 * 480) + (tier2 * 610) + (tier3 * 730)

    total_before_vat = cost + 2000
    total_with_vat = total_before_vat * 1.1

    return round(total_with_vat)

test_values = [0, 35, 50, 120, 200, 350]
for kwh in test_values:
    bill = electricity_bill(kwh)
    usd = bill / 4100
    print(f"{kwh:3d} kwh -> {bill:7,d} riel (= {usd:5.2f} USD)")
