def analyze_sales(data):
    total_revenue = data.get("totalRevenue", 0)
    total_orders = data.get("totalOrders", 0)
    avg_order = data.get("averageOrderValue", 0)

    reasons = []

    if total_revenue == 0:
        return "Your sales are currently zero. Possible reasons could be no orders or system inactivity."

    if total_orders < 5:
        reasons.append("very few orders received")

    if avg_order < 200:
        reasons.append("customers are spending less per order")

    if reasons:
        return f"Your sales seem low because of {', '.join(reasons)}."
    else:
        return "Sales look normal based on current data."