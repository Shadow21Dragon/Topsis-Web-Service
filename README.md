# Topsis-Web-Service

This repository contains a Flask-based web application implementing the  
TOPSIS (Technique for Order Preference by Similarity to Ideal Solution) method.

The web service allows users to upload a dataset, provide weights and impacts,  
and receive the ranked result file via email.

---

## Introduction

TOPSIS is a multi-criteria decision-making technique used to rank alternatives  
based on their distance from the ideal best and ideal worst solutions.

This web application provides an interactive interface to execute TOPSIS  
without using the command line and delivers the result file directly to the user by email.

---

## Features

- Web interface for TOPSIS execution  
- CSV file upload support  
- Validation of weights and impacts  
- Automatic computation of TOPSIS score and rank  
- Result file sent to user via email  
- Clean and interactive user interface  

---

## Technology Stack

- Python  
- Flask  
- Pandas  
- NumPy  
- HTML / CSS  

---

## Project Structure
Topsis-Web-Service/
│
├── app.py
├── requirements.txt
└── templates/
└── index.html

---

## How to Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/Shadow21Dragon/Topsis-Web-Service.git
cd Topsis-Web-Service

---
2. Install dependencies
pip install -r requirements.txt

3. Run the Flask application
python app.py

4. Open in browser
http://127.0.0.1:5000

Usage
Upload a CSV file containing alternatives and criteria
Enter weights as comma separated values
Enter impacts as comma separated values using '+' or '-'
Enter a valid email ID
Submit the form
Receive the TOPSIS result file by email
Input Format
First column: Alternative names
Remaining columns: Numeric criteria values

Example:
Model	Price	Storage	Camera	Battery
A	250	64	12	3000
B	200	32	8	2500
C	300	128	16	3500
D	275	64	12	3300
Output
The output file contains:
Original dataset
TOPSIS Score column

Rank column
Higher score indicates a better alternative.
Validation and Error Handling
The application validates:
Presence of input file
Correct format of weights and impacts
Equal number of weights, impacts and criteria
Numeric values in criteria columns
Valid email address

Author
Name: Nitish
Roll Number: 102303239
Course: Predictive Analytics

