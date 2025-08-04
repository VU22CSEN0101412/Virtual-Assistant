from flask import Flask, request, jsonify
from flask_cors import CORS
import psycopg2
from model import categorize_item

app = Flask(__name__)
CORS(app)

conn = psycopg2.connect(database="inventory_db", user="postgres", password="your_password", host="localhost", port="5432")
cur = conn.cursor()

@app.route('/items', methods=['GET'])
def get_items():
    cur.execute("SELECT * FROM items")
    rows = cur.fetchall()
    items = [{"id": r[0], "item_name": r[1], "description": r[2], "category": r[3], "quantity": r[4], "price": str(r[5])} for r in rows]
    return jsonify(items)

@app.route('/items/<int:item_id>', methods=['GET'])
def get_item(item_id):
    cur.execute("SELECT * FROM items WHERE id = %s", (item_id,))
    r = cur.fetchone()
    if r:
        item = {"id": r[0], "item_name": r[1], "description": r[2], "category": r[3], "quantity": r[4], "price": str(r[5])}
        return jsonify(item)
    return jsonify({"error": "Item not found"}), 404

@app.route('/items', methods=['POST'])
def add_item():
    data = request.json
    category = categorize_item(data['description'])
    cur.execute("INSERT INTO items (item_name, description, category, quantity, price) VALUES (%s, %s, %s, %s, %s) RETURNING id",
                (data['item_name'], data['description'], category, data['quantity'], data['price']))
    conn.commit()
    return jsonify({"message": "Item added"}), 201

@app.route('/items/<int:item_id>', methods=['PUT'])
def update_item(item_id):
    data = request.json
    category = categorize_item(data['description'])
    cur.execute("UPDATE items SET item_name=%s, description=%s, category=%s, quantity=%s, price=%s WHERE id=%s",
                (data['item_name'], data['description'], category, data['quantity'], data['price'], item_id))
    conn.commit()
    return jsonify({"message": "Item updated"})

@app.route('/items/<int:item_id>', methods=['DELETE'])
def delete_item(item_id):
    cur.execute("DELETE FROM items WHERE id = %s", (item_id,))
    conn.commit()
    return jsonify({"message": "Item deleted"})

if __name__ == '__main__':
    app.run(debug=True)
