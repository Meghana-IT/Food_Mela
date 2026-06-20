from fastapi import FastAPI
from pydantic import BaseModel
import mysql.connector
from dotenv import load_dotenv
import os

load_dotenv()

app = FastAPI()

# Database Connection
conn = mysql.connector.connect(
    host=os.getenv("DB_HOST"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    database=os.getenv("DB_NAME")
)

if conn.is_connected():
    print("Connected Successfully")

cursor_obj = conn.cursor(dictionary=True)


# Pydantic Model
class FoodItem(BaseModel):
    name: str
    price: float
    image_url: str


# Home Route
@app.get("/")
def home():
    return {"message": "Hello FastAPI"}


# Get All Food Items
@app.get("/get_food_data")
def get_all_food_items_function():

    query = "SELECT * FROM food_items"

    cursor_obj.execute(query)

    data = cursor_obj.fetchall()

    return data


# Insert Food Item
@app.post("/upload_food_data")
def upload_food_data_function(payload: FoodItem):

    query = """
    INSERT INTO food_items (name, price, image_url)
    VALUES (%s, %s, %s)
    """

    values = (
        payload.name,
        payload.price,
        payload.image_url
    )

    cursor_obj.execute(query, values)
    conn.commit()

    return {
        "msg": "Food item inserted successfully"
    }


# Update Food Item
@app.put("/update_food_item/{food_id}")
def update_food_item_function(food_id: int, payload: FoodItem):

    query = """
    UPDATE food_items
    SET name = %s,
        price = %s,
        image_url = %s
    WHERE id = %s
    """

    values = (
        payload.name,
        payload.price,
        payload.image_url,
        food_id
    )

    cursor_obj.execute(query, values)
    conn.commit()

    if cursor_obj.rowcount > 0:
        return {
            "msg": "Food item updated successfully"
        }

    return {
        "msg": "Food item not found"
    }


# Delete Food Item
@app.delete("/delete_food_item/{food_id}")
def delete_food_item_function(food_id: int):

    query = "DELETE FROM food_items WHERE id = %s"

    cursor_obj.execute(query, (food_id,))
    conn.commit()

    if cursor_obj.rowcount > 0:
        return {
            "msg": "Food item deleted successfully"
        }

    return {
        "msg": "Food item not found"
    }