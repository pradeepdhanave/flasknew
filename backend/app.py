from flask import Flask, request, jsonify
from flask_cors import CORS
import pymongo
import os

app = Flask(__name__)
CORS(app)

mongo_uri = os.environ.get("MONGO_URI", "mongodb://todo-mongo:27017/")
client = pymongo.MongoClient(mongo_uri)
db = client["todo_db"]
todos_collection = db["todos"]

@app.route("/submit", methods=["POST"])
def submit_task():
    data = request.json
    task = data.get("task")
    if not task:
        return jsonify({"error": "Task is required"}), 400
    todos_collection.insert_one({"task": task})
    return jsonify({"task": task})

@app.route("/tasks", methods=["GET"])
def get_tasks():
    tasks = list(todos_collection.find({}, {"_id": 0, "task": 1}))
    return jsonify(tasks)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
