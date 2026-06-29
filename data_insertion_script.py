from dotenv import load_dotenv
import os
import psycopg2
import random
import json
from faker import Faker

load_dotenv()

fake = Faker()

# =========================
# DATABASE CONNECTION
# =========================
conn = psycopg2.connect(
    host=os.getenv("DB_HOST"),
    port=os.getenv("DB_PORT"),
    database=os.getenv("DB_NAME"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD")
)

cur = conn.cursor()

# =========================
# CREATE TABLES
# =========================

cur.execute("""
CREATE TABLE IF NOT EXISTS products (
    id SERIAL PRIMARY KEY,
    product_name VARCHAR(255) NOT NULL,
    category VARCHAR(100) NOT NULL,
    brand VARCHAR(100) NOT NULL,
    price NUMERIC(10,2),
    features JSONB,
    description TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS reviews (
    id SERIAL PRIMARY KEY,
    product_id INT NOT NULL,
    rating NUMERIC(2,1),
    review_text TEXT,
    source VARCHAR(100),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY (product_id)
    REFERENCES products(id)
    ON DELETE CASCADE
);
""")

# =========================
# PRODUCT DATA
# =========================

products = [
    ("Samsung Galaxy S25", "Phone", "Samsung"),
    ("Samsung Galaxy A56", "Phone", "Samsung"),
    ("iPhone 17", "Phone", "Apple"),
    ("iPhone 17 Pro", "Phone", "Apple"),
    ("OnePlus 14", "Phone", "OnePlus"),
    ("Google Pixel 10", "Phone", "Google"),
    ("Xiaomi 16", "Phone", "Xiaomi"),
    ("Nothing Phone 4", "Phone", "Nothing"),

    ("Dell XPS 15", "Laptop", "Dell"),
    ("Dell Inspiron 15", "Laptop", "Dell"),
    ("HP Pavilion 14", "Laptop", "HP"),
    ("HP Victus 15", "Laptop", "HP"),
    ("Lenovo ThinkPad E14", "Laptop", "Lenovo"),
    ("Lenovo Legion 5", "Laptop", "Lenovo"),
    ("MacBook Air M5", "Laptop", "Apple"),
    ("MacBook Pro M5", "Laptop", "Apple"),
    ("Asus Vivobook 15", "Laptop", "Asus"),
    ("Asus ROG Strix G16", "Laptop", "Asus"),

    ("iPad Pro M4", "Tablet", "Apple"),
    ("iPad Air M3", "Tablet", "Apple"),
    ("Samsung Tab S10", "Tablet", "Samsung"),
    ("Lenovo Tab Plus", "Tablet", "Lenovo"),

    ("Sony WF-1000XM6", "Earbuds", "Sony"),
    ("Boat Airdopes 311", "Earbuds", "Boat"),
    ("AirPods Pro 3", "Earbuds", "Apple"),
    ("OnePlus Buds Pro 4", "Earbuds", "OnePlus"),

    ("Mi Power Bank 20000", "Power Bank", "Xiaomi"),
    ("Ambrane Stylo 20K", "Power Bank", "Ambrane"),
    ("Boat EnergyShroom", "Power Bank", "Boat"),
    ("Realme Power Bank 2", "Power Bank", "Realme")
]

# Repeat products to reach ~100 products
products = products * 4

# =========================
# FEATURE GENERATOR
# =========================

def get_features(category):
    if category == "Phone":
        return {
            "ram": random.choice(["6GB", "8GB", "12GB"]),
            "storage": random.choice(["128GB", "256GB", "512GB"]),
            "battery": random.choice(["4500mAh", "5000mAh", "5500mAh"])
        }

    if category == "Laptop":
        return {
            "processor": random.choice(["Intel i5", "Intel i7", "Ryzen 5", "Ryzen 7"]),
            "ram": random.choice(["8GB", "16GB", "32GB"]),
            "storage": random.choice(["512GB SSD", "1TB SSD"])
        }

    if category == "Tablet":
        return {
            "ram": random.choice(["4GB", "8GB"]),
            "storage": random.choice(["64GB", "128GB", "256GB"])
        }

    if category == "Earbuds":
        return {
            "battery_life": random.choice(["20 Hours", "30 Hours", "40 Hours"]),
            "anc": random.choice(["Yes", "No"])
        }

    if category == "Power Bank":
        return {
            "capacity": random.choice(["10000mAh", "20000mAh"]),
            "output": random.choice(["18W", "22.5W", "33W"])
        }

    return {}

# =========================
# INSERT PRODUCTS + REVIEWS
# =========================

for product_name, category, brand in products:

    price = random.randint(1000, 150000)

    cur.execute("""
        INSERT INTO products (
            product_name,
            category,
            brand,
            price,
            features,
            description
        )
        VALUES (%s,%s,%s,%s,%s,%s)
        RETURNING id
    """, (
        product_name,
        category,
        brand,
        price,
        json.dumps(get_features(category)),
        fake.sentence()
    ))

    product_id = cur.fetchone()[0]

    # 3-6 reviews
    for _ in range(random.randint(3, 6)):
        cur.execute("""
            INSERT INTO reviews (
                product_id,
                rating,
                review_text,
                source
            )
            VALUES (%s,%s,%s,%s)
        """, (
            product_id,
            round(random.uniform(3.0, 5.0), 1),
            fake.paragraph(nb_sentences=2),
            "dummy"
        ))

conn.commit()

cur.close()
conn.close()

print("✅ 100 products and reviews inserted successfully!")