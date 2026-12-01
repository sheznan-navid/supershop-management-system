# LIST: Store multiple product records

products_dic = [
    {
        "id": "P101",
        "name": "Cadberry",
        "Price": 210,
        "category": "Chocolate",
        "discount_price": 185
    },
    {
        "id": "P102",
        "name": "Peanut Butter",
        "Price": 310,
        "category": "Chocolate",
        "discount_price": 285
    },
    {
        "id": "P103",
        "name": "Life Buoy",
        "Price": 210,
        "category": "beauty",
        "discount_price": 185
    }
]


# Fixed message for missing data
DEFAULT_MESSAGE = "Data Not Available"


# FUNCTION: Find product by ID
def find_product(product_id):
    for product in products_dic:
        if product["id"].lower() == product_id.lower():
            return product

    return None


# FUNCTION + TUPLE: Return fixed identity information
def get_product_identity(product):
    return (product["id"], product["name"])
