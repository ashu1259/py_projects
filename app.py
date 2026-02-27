from flask import Flask, render_template, request, redirect, url_for
from pymongo import MongoClient
import os

app = Flask(__name__)

# MongoDB connection
MONGO_URI = "mongodb+srv://test:1234@cluster0.vvrfz7s.mongodb.net/?appName=Cluster0"

client = MongoClient(MONGO_URI)
db = client["student_db"]
collection = db["students"]
#changes for master-2 testing
@app.route("/", methods=["GET", "POST"])
def submit_form():
    if request.method == "POST":
        try:
            name = request.form.get("name")
            email = request.form.get("email")

            collection.insert_one({
                "name": name,
                "email": email
            })

            return redirect(url_for("success"))

        except Exception as e:
            return render_template("form.html", error=str(e))

    return render_template("form.html")

@app.route("/success")
def success():
    return "Data submitted successfully"

if __name__ == "__main__":
    app.run(debug=True)
