from langchain_core.tools import tool
from services.search_service import search_products
from services.review_service import get_average_rating, get_all_reviews

@tool
def search_products_tool(query: str) -> str:
    """
    Search for products in the database based on a search query.
    The query can be a brand, category, or a general requirement (e.g., 'laptop', 'coding', 'Samsung').
    Returns a string summary of the matching products.
    """
    results = search_products(query)
    if not results:
        return "No products found for that query."
    
    output = "Products found:\n"
    for row in results:
        # row structure from search_products:
        # id, product_name, category, brand, price, features, description, created_at
        p_id = row[0]
        name = row[1]
        category = row[2]
        brand = row[3]
        price = row[4]
        features = row[5]
        description = row[6]
        
        output += f"- ID: {p_id} | Name: {name} | Brand: {brand} | Category: {category} | Price: {price} | Features: {features} | Desc: {description}\n"
    return output

@tool
def get_product_rating_tool(product_id: int) -> str:
    """
    Get the average rating of a specific product by its ID.
    """
    try:
        rating = get_average_rating(product_id)
        return f"Average Rating for product {product_id}: {rating}/5.0"
    except Exception as e:
        return f"Error retrieving rating: {e}"

@tool
def get_product_reviews_tool(product_id: int) -> str:
    """
    Fetch all text reviews for a given product by its ID.
    """
    try:
        reviews = get_all_reviews(product_id)
        if not reviews:
            return f"No reviews found for product {product_id}."
        
        output = f"Reviews for product {product_id}:\n"
        for r in reviews:
            rating = r[0]
            text = r[1]
            output += f"- Rating {rating}/5.0: {text}\n"
        return output
    except Exception as e:
         return f"Error retrieving reviews: {e}"
