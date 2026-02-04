from dotenv import load_dotenv
import os
import json
import psycopg2
load_dotenv()


DB_HOST = os.getenv("DB_HOST")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_PORT = os.getenv("DB_PORT")
DB_NAME = os.getenv("DB_NAME")
DB_USER = os.getenv("DB_USER")
import psycopg2


def connect_db():
    try:
        conn = psycopg2.connect(
            host=DB_HOST,
            port=DB_PORT,
            database=DB_NAME,
            user=DB_USER,
            password=DB_PASSWORD
        )
        return conn
    except Exception as e:
        print(f"Error connecting to database: {e}")
        return None


def load_catalog_data():
    json_file_path = "data/catalog.json"
    if not os.path.exists(json_file_path):
        print(f"Error: {json_file_path} not found")
        return
    with open(json_file_path, "r") as f:
        products = json.load(f)

    conn = connect_db()
    if conn is None:
        return
    try:
        cur = conn.cursor()
        print(f"Starting insert of {len(products)} products...")

        insert_query = """
        INSERT INTO fabrics (
            name, material, price, weight, season, use_case, 
            pattern, color, width_cm, stock_meters, image_path, description
        ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        ON CONFLICT (image_path) DO NOTHING
        """

        for p in products:
            cur.execute(insert_query, (
                p["name"],
                p["material"],
                p["price"],
                p["weight"],
                p["season"],    # List -> Postgres Array
                p["use_case"],  # List -> Postgres Array
                p["pattern"],
                p["color"],
                p["width_cm"],
                p["stock_meters"],
                p["image_path"],
                p["description"]
            ))

        conn.commit()
        print("Success! Data committed to database.")

    except (Exception, psycopg2.DatabaseError) as error:
        print(f"Error during insertion: {error}")
        conn.rollback() # Rollback on error so partial data isn't saved
    finally:
        if conn:
            cur.close()
            conn.close()
            print("Database connection closed.")

# 4. Run Script
if __name__ == "__main__":
    load_catalog_data()


