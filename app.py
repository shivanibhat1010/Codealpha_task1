from flask import Flask, request, jsonify
from pymongo import MongoClient

app = Flask(__name__)

# MongoDB connection
MONGO_URI = "mongodb+srv://bhat:lifesuXX%4010@cluster0.mongodb.net/?retryWrites=true&w=majority"
client = MongoClient(MONGO_URI)
db = client["codealpha_db"]  # Database name
collection = db["data_entries"]  # Collection name


@app.route('/')
def home():
    return "MongoDB connected successfully!"


# Function to remove duplicates from existing data
@app.route('/cleanup', methods=['GET'])
def cleanup_duplicates():
    seen = set()
    duplicates_removed = 0

    for doc in collection.find():
        doc_data = tuple(sorted(doc.items()))  # Convert dict to tuple for hashing
        if doc_data in seen:
            collection.delete_one({"_id": doc["_id"]})
            duplicates_removed += 1
        else:
            seen.add(doc_data)

    return jsonify({"message": f"Cleanup completed. {duplicates_removed} duplicates removed."})


# Route to insert unique data
@app.route('/add', methods=['POST'])
def add_data():
    data = request.json  # Expecting JSON

    # Check for duplicate in DB
    if collection.find_one(data):
        return jsonify({"error": "Duplicate data detected, not inserted."}), 400

    collection.insert_one(data)
    return jsonify({"message": "Data inserted successfully!"})


# Route to get all data
@app.route('/data', methods=['GET'])
def get_data():
    data = list(collection.find({}, {"_id": 0}))
    return jsonify(data)


if __name__ == '__main__':
    app.run(debug=True)
