def get_sales_data(merchant_id=None):
    import requests

    url = "https://api.merchantlify.com/api/client-admin/analytics/sales?period=last7days"

    headers = {
        "Authorization": "Bearer eyJhbGciOiJIUzUxMiJ9.eyJzdWIiOiJ0YW5kb29yaWZsYW1lc0BleGFtcGxlLmNvbSIsImNsaWVudElkIjoiNjg2ZmFhZWRhMmM1ZDNlZWUwMTM3ZGExIiwicm9sZSI6IkNMSUVOVF9BRE1JTiIsImNsaWVudFR5cGUiOiJSZXN0YXVyYW50Iiwic3Vic2NyaXB0aW9uUGxhbklkIjoiNjg2NDQ1MTE5NTdjOTI1MzkwNGZjMjJhIiwiaWF0IjoxNzUyMzI5NjkzfQ.-52uHKF4F2BR_LyDAkdBwqajt5PxO3doaUGUSvBpt-7QPErA0HDalN6Ucee58iOF4dO4gBC3NG9dJIzlRqbhWQ"
    }

    response = requests.get(url, headers=headers)

    print("STATUS:", response.status_code)
    print("TEXT:", response.text)

    try:
        return response.json().get("data", {})
    except:
        return {
            "error": "Invalid JSON",
            "status": response.status_code,
            "text": response.text
        }