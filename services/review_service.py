from dbConn.postgres import get_connection

def get_average_rating(product_id: int):
    """
    Returns the average rating of a product.

    Args:
        product_id (int): ID of the product

    Returns:
        float: Average rating (0.0 if no reviews exist)
    """

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT COALESCE(AVG(rating), 0)
        FROM reviews
        WHERE product_id = %s
    """, (product_id,))

    avg_rating = cur.fetchone()[0]

    cur.close()
    conn.close()

    return round(avg_rating, 2)


def get_all_reviews(product_id: int):
    """
    Fetch all reviews for a given product.

    Args:
        product_id (int): ID of the product

    Returns:
        list: List of reviews with rating and text
    """

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        SELECT rating, review_text
        FROM reviews
        WHERE product_id = %s
    """, (product_id,))

    reviews = cur.fetchall()

    cur.close()
    conn.close()

    return reviews
