from services.sales_service import get_sales_data

def fetch_sales(token):
    return get_sales_data(token)