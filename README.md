# Expense Tracker

A simple Expense Tracker web application built using Python and Flask.

## Features
- Add daily expenses
- View expense records
- Calculate total expenses
- Category-wise expense summary
- Monthly expense summary

## Technologies Used
- Python
- Flask
- HTML
- CSS
- Docker
- Git and GitHub

## Run Locally

1. Clone the repository.
2. Install dependencies:
   `pip install -r requirements.txt`
3. Run the application:
   `python app.py`
4. Open `http://127.0.0.1:5000` in your browser.

## Run Using Docker

Build the image:

`docker build -t expense-tracker:v2 .`

Run the container:

`docker run -d --name expense-tracker -p 5000:5000 expense-tracker:v2`

Open `http://localhost:5000`.

## Author
Subaharini S
