from flask import Flask, render_template, request
import pandas as pd
import numpy as np
import os
import re
import smtplib
from email.message import EmailMessage

app = Flask(__name__)

UPLOAD_FOLDER = "uploads"
RESULT_FOLDER = "results"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(RESULT_FOLDER, exist_ok=True)

# ---------------- TOPSIS FUNCTION ---------------- #

def topsis(data, weights, impacts):

    matrix = data.iloc[:, 1:].values
    weights = np.array(weights, dtype=float)

    # Normalization
    norm = np.sqrt((matrix ** 2).sum(axis=0))
    normalized = matrix / norm

    # Weighted normalized matrix
    weighted = normalized * weights

    # Ideal best and worst
    ideal_best = []
    ideal_worst = []

    for i in range(weighted.shape[1]):
        if impacts[i] == '+':
            ideal_best.append(max(weighted[:, i]))
            ideal_worst.append(min(weighted[:, i]))
        else:
            ideal_best.append(min(weighted[:, i]))
            ideal_worst.append(max(weighted[:, i]))

    ideal_best = np.array(ideal_best)
    ideal_worst = np.array(ideal_worst)

    # Distances
    dist_best = np.sqrt(((weighted - ideal_best) ** 2).sum(axis=1))
    dist_worst = np.sqrt(((weighted - ideal_worst) ** 2).sum(axis=1))

    # Score & Rank
    score = dist_worst / (dist_best + dist_worst)
    rank = score.argsort()[::-1] + 1

    data["Topsis Score"] = score
    data["Rank"] = rank

    return data

# ---------------- EMAIL FUNCTION ---------------- #

def send_email(receiver_email, file_path):

    sender_email = "deatheater6967@gmail.com"
    sender_password = "ofio fqvn lxbt nepy"

    msg = EmailMessage()
    msg["Subject"] = "TOPSIS Result File"
    msg["From"] = sender_email
    msg["To"] = receiver_email
    msg.set_content("Hello,\n\nPlease find attached the TOPSIS result file.\n\nRegards,\nTopsis Web Service")

    with open(file_path, "rb") as f:
        file_data = f.read()
        file_name = os.path.basename(file_path)

    msg.add_attachment(file_data, maintype="application", subtype="octet-stream", filename=file_name)

    with smtplib.SMTP_SSL("smtp.gmail.com", 465) as smtp:
        smtp.login(sender_email, sender_password)
        smtp.send_message(msg)

# ---------------- ROUTES ---------------- #

@app.route("/", methods=["GET", "POST"])
def index():

    message = ""

    if request.method == "POST":

        file = request.files["file"]
        weights = request.form["weights"]
        impacts = request.form["impacts"]
        email = request.form["email"]

        # Email validation
        if not re.match(r"[^@]+@[^@]+\.[^@]+", email):
            message = "Invalid email format"
            return render_template("index.html", message=message)

        # Save file
        file_path = os.path.join(UPLOAD_FOLDER, file.filename)
        file.save(file_path)

        # Read CSV
        try:
            data = pd.read_csv(file_path)
        except:
            message = "Invalid CSV file"
            return render_template("index.html", message=message)

        if data.shape[1] < 3:
            message = "Input file must contain at least 3 columns"
            return render_template("index.html", message=message)

        weights = weights.split(",")
        impacts = impacts.split(",")

        if len(weights) != data.shape[1] - 1 or len(impacts) != data.shape[1] - 1:
            message = "Number of weights, impacts and criteria must be equal"
            return render_template("index.html", message=message)

        for i in impacts:
            if i not in ['+', '-']:
                message = "Impacts must be either + or -"
                return render_template("index.html", message=message)

        # Run TOPSIS
        result = topsis(data, weights, impacts)

        result_file = os.path.join(RESULT_FOLDER, "topsis_result.csv")
        result.to_csv(result_file, index=False)

        # Send email
        try:
            send_email(email, result_file)
            message = "Result will be sent to your email!"
        except:
            message = "Error sending email. Check email settings."

    return render_template("index.html", message=message)

if __name__ == "__main__":
    app.run(debug=True)

