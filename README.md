Flask MongoDB Duplicate Cleaner API
This is a simple Flask API that connects to MongoDB Atlas and allows you to:

Insert unique data (prevents duplicates)

Retrieve all stored data

Remove duplicate entries from the database

Features
/add – Add unique data to MongoDB (rejects duplicates automatically)

/data – Retrieve all data from the database

/cleanup – Remove existing duplicate records from MongoDB

/ – Check MongoDB connection status

Technologies Used
Python 3

Flask – Web framework for creating API routes

PyMongo – Python driver for MongoDB

MongoDB Atlas – Cloud-hosted MongoDB

Installation & Setup
1️⃣ Clone the repository
git clone https://github.com/your-username/flask-mongodb-cleaner.git
cd flask-mongodb-cleaner

2️⃣ Install dependencies
pip install flask pymongo

3️⃣ Configure MongoDB
Create a free MongoDB Atlas cluster
Get your connection string (MONGO_URI) and update in the code:
MONGO_URI = "your_mongo_connection_string"

4️⃣ Run the Flask app

python app.py
The server will start at:
http://127.0.0.1:5000/
API Endpoints
1. Home (Connection Test)
sql

Response:
"MongoDB connected successfully!"

2. Add Unique Data
POST /add
Content-Type: application/json

Request Body Example:
{
  "name": "John Doe",
  "email": "john@example.com"
}
Response (success):
{"message": "Data inserted successfully!"}
Response (duplicate):
{"error": "Duplicate data detected, not inserted."}

3. Get All Data
GET /data

Response:
[
  {"name": "John Doe", "email": "john@example.com"},
  {"name": "Jane Smith", "email": "jane@example.com"}
]

4. Cleanup Duplicates
GET /cleanup
Response:
{"message": "Cleanup completed. 2 duplicates removed."}

Notes
Make sure your MongoDB cluster IP whitelist allows access from your IP or 0.0.0.0/0 for testing.

Avoid pushing your MongoDB credentials to public repositories. Use environment variables in production.
