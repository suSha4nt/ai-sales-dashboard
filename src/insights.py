def generate_insights(kpis: dict) -> str:
    insights = f"""
- Classic Cars dominate revenue as the top product line — consider expanding inventory \
and running targeted promotions for this category to maximise Q4 returns.

- Euro Shopping Channel is your highest-value customer — assign a dedicated account \
manager and offer loyalty pricing to protect this relationship.

- November is your peak sales month — plan stock procurement and marketing campaigns \
at least 6 weeks in advance to capitalise on this seasonal surge.

- With {kpis['total_orders']} orders at an average value of ${kpis['avg_order_value']}, \
there is strong upsell potential — introduce bundle offers to push average order value above $4,000.
""".strip()
    return insights