from flask import Flask, request
import pandas as pd
import os

app = Flask(__name__)

EXCEL_FILE = "feedback.xlsx"

@app.route("/submit", methods=["POST"])
def submit():
    name = request.form.get("name")
    course = request.form.get("course")
    rating = request.form.get("rating")

    new_data = pd.DataFrame([{
        "Name": name,
        "Course": course,
        "Rating": rating
    }])

    if os.path.exists(EXCEL_FILE):
        old_data = pd.read_excel(EXCEL_FILE)
        final_data = pd.concat([old_data, new_data], ignore_index=True)
    else:
        final_data = new_data

    final_data.to_excel(EXCEL_FILE, index=False)

    return "<h2>Feedback Saved Successfully ✅</h2>"

if __name__ == "__main__":
    app.run(debug=True)
