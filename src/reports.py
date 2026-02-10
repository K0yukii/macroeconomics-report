"""Report calculations."""

from collections import defaultdict


def average_gdp(rows: list[dict[str, str]]) -> list[dict[str, float]]:
    """Calculate average GDP per country."""
    totals = defaultdict(float)
    counts = defaultdict(int)

    for row in rows:
        country = (row.get("country") or "").strip()
        if not country:
            continue

        raw = row.get("gdp")
        try:
            gdp = float(raw)
        except (TypeError, ValueError):
            continue

        totals[country] += gdp
        counts[country] += 1

    result = []
    for country, total in totals.items():
        avg = total / counts[country]
        result.append(
            {
                "country": country,
                "gdp": round(avg, 2),
            }
        )

    result.sort(key=lambda x: x["gdp"], reverse=True)
    return result


REPORTS = {
    "average-gdp": average_gdp,
}
