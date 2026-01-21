from flask import Flask, render_template, request
import pandas as pd
import numpy as np
import os
import re
import smtplib
from email.message import EmailMessage

app = Flask(__name__)

def topsis(data, weights, impacts, output_file):
    values = data.iloc[:, 1:]
    weights = np.array(weights, dtype=float)

    norm = values / np.sqrt((values ** 2).sum())
    weighted = norm * weights

    ideal_best = []
    ideal_worst = []

    for i in range(len(impacts)):
        if impacts[i] == '+':
            ideal_best.append(weighted.iloc[:, i].max())
            ideal_worst.append(weighted.iloc[:, i].min())
        else:
            ideal_best.append(weighted.iloc[:, i].min())
            ideal_worst.append(weighted.iloc[:, i].max())

    ideal_best = np.array(ideal_best)
    ideal_worst = np.array(ideal_worst)

    dist_best = np.sqrt(((weighted - ideal_best) ** 2).sum(axis=1))
    dist_worst = np.sqrt(((weighted - ideal_worst) ** 2).sum(axis=1))

    score = dist_worst / (dist_best + dist_worst)

    data['Topsis Score'] = score
    data['Rank'] = score.rank(ascending=False).astype(int)

    data.to_csv(output_file, index=False)

def send_email(receiver_email, file_path):
    sender_email = "name@thapar.edu"
    sender_password = "password"

    msg = EmailMessage()
    msg['Subject'] = "TOPSIS Result"
    msg['From'] = sender_email
    msg['To'] = receiver_email
    msg.set_content("Please find the attached TOPSIS output file.")

    with open(file_path, 'rb') as f:
        msg.add_attachment(f.read(), maintype='application', subtype='octet-stream', filename="result.csv")

    with smtplib.SMTP_SSL('smtp.gmail.com', 465) as server:
        server.login(sender_email, sender_password)
        server.send_message(msg)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/process', methods=['POST'])
def process():
    file = request.files['file']
    weights = request.form['weights']
    impacts = request.form['impacts']
    email = request.form['email']

    if not re.match(r"[^@]+@[^@]+\.[^@]+", email):
        return "Invalid email format"

    weights = weights.split(',')
    impacts = impacts.split(',')

    if len(weights) != len(impacts):
        return "Number of weights and impacts must be equal"

    for i in impacts:
        if i not in ['+', '-']:
            return "Impacts must be + or -"

    data = pd.read_csv(file)

    if data.shape[1] - 1 != len(weights):
        return "Mismatch between criteria and weights"

    output_file = "result.csv"
    topsis(data, weights, impacts, output_file)
    send_email(email, output_file)

    return "Result sent successfully to your email"

if __name__ == "__main__":
    app.run(debug=True)
