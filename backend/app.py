# app.py
from flask import Flask, request, jsonify
from flask_cors import CORS
import sqlite3
from sql_templates import SEARCH_SCHEME

app = Flask(__name__)
CORS(app)

def query_db(user_query):
    conn = sqlite3.connect("gov_data.db")
    cursor = conn.cursor()

    like_pattern = f"%{user_query}%"
    cursor.execute(SEARCH_SCHEME, (like_pattern, like_pattern, like_pattern))
    results = cursor.fetchall()
    conn.close()

    if not results:
        return [{"response": "No relevant government scheme found. Please try another query."}]

    formatted = []
    for row in results:
        scheme = {
            "scheme_name": row[0],
            "description": row[1],
            "ministry": row[2],
            "beneficiaries": row[3],
            "launch_year": row[4],
        }
        formatted.append(scheme)
    return formatted


@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()
    user_query = data.get("query", "")

    if not user_query.strip():
        return jsonify({"error": "Empty query"}), 400

    response = query_db(user_query)
    return jsonify(response)


if __name__ == "__main__":
    print("🚀 SamarthChat backend running at http://127.0.0.1:5000")
    app.run(debug=True)
