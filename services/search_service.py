from dbConn.postgres import get_connection


def search_products(query: str):

    conn = get_connection()
    cur = conn.cursor()

    search_pattern = f"%{query}%"

    sql = """
        SELECT 
            id,
            product_name,
            category,
            brand,
            price,
            features,
            description,
            created_at
        FROM products
        WHERE 
            product_name ILIKE %s
            OR category ILIKE %s
            OR brand ILIKE %s
            OR CAST(features->>'ram' AS TEXT) ILIKE %s
            OR CAST(features->>'battery' AS TEXT) ILIKE %s
            OR CAST(features->>'storage' AS TEXT) ILIKE %s
            OR description ILIKE %s
            OR CAST(price AS TEXT) ILIKE %s
        ORDER BY created_at DESC
        LIMIT 20;
    """

    params = (
        search_pattern,  # product_name
        search_pattern,  # category
        search_pattern,  # brand
        search_pattern,  # ram
        search_pattern,  # battery
        search_pattern,  # storage
        search_pattern,  # description
        search_pattern   # price
    )

    cur.execute(sql, params)

    results = cur.fetchall()

    cur.close()
    conn.close()

    return results
