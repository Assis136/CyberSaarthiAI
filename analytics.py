from collections import Counter
from datetime import datetime, timedelta


def build_analytics(incidents):
    incidents = list(incidents)

    risk_counts = {
        "HIGH": 0,
        "MEDIUM": 0,
        "LOW": 0
    }

    categories = Counter()
    daily_counts = Counter()

    for incident in incidents:
        risk = str(incident["risk_level"] or "UNKNOWN").upper()

        if risk in risk_counts:
            risk_counts[risk] += 1

        category = str(incident["scam_type"] or "Unknown")
        categories[category] += 1

        created_at = incident["created_at"]

        if created_at:
            try:
                date_value = datetime.fromisoformat(
                    str(created_at)
                ).date()

                daily_counts[date_value.isoformat()] += 1
            except (ValueError, TypeError):
                pass

    today = datetime.now().date()
    trend = []

    for days_ago in range(6, -1, -1):
        date_value = today - timedelta(days=days_ago)

        trend.append({
            "date": date_value.isoformat(),
            "incidents": daily_counts.get(
                date_value.isoformat(), 0
            )
        })

    top_categories = [
        {
            "category": category,
            "count": count
        }
        for category, count in categories.most_common(5)
    ]

    recommendations = []

    if risk_counts["HIGH"]:
        recommendations.append(
            "Review high-risk incidents and verify requests "
            "through official channels."
        )

    if risk_counts["MEDIUM"]:
        recommendations.append(
            "Inspect links, sender details and payment requests carefully."
        )

    if any("phishing" in name.lower() for name in categories):
        recommendations.append(
            "Watch for fake login pages and requests for banking credentials."
        )

    if any(
        "payment" in name.lower() or "upi" in name.lower()
        for name in categories
    ):
        recommendations.append(
            "Never share your UPI PIN or approve unknown payment requests."
        )

    if not recommendations:
        recommendations.append(
            "Analyze suspicious messages to build your cyber safety insights."
        )

    return {
        "total_incidents": len(incidents),
        "risk_distribution": risk_counts,
        "top_scam_categories": top_categories,
        "incident_trend": trend,
        "recommendations": recommendations
    }