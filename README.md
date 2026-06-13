Expense Tracker 💰

A web-based Expense Tracker built using Flask and SQLite that helps users manage their daily expenses efficiently. The application allows users to add, view, edit, and delete expense records while tracking total spending through a simple dashboard.

Features
Add new expenses
View all expenses in a tabular format
Edit existing expenses
Delete expenses
Calculate and display total expenses
SQLite database integration
Responsive and user-friendly interface
Full CRUD (Create, Read, Update, Delete) functionality
Tech Stack
Backend
Python
Flask
SQLite3
Frontend
HTML
CSS
Jinja2 Templates
Project Structure
expense_tracker/
│
├── app.py
├── expense.db
│
├── templates/
│   ├── index.html
│   ├── add_expense.html
│   ├── expenses.html
│   ├── edit_expense.html
│   └── dashboard.html
│
├── static/
│   └── style.css
│
└── README.md
Database Schema

Table: expenses

Column	Type
id	INTEGER PRIMARY KEY AUTOINCREMENT
amount	REAL
category	TEXT
description	TEXT
date	TEXT
Installation
1. Clone the Repository
git clone <repository-url>
cd expense_tracker
2. Create Virtual Environment (Optional)
python -m venv venv

Activate:

Windows

venv\Scripts\activate
3. Install Dependencies
pip install flask
4. Run the Application
python app.py
5. Open in Browser
http://127.0.0.1:5000
Application Workflow
User opens the application.
User adds expense details through a form.
Expense data is stored in SQLite database.
User can view all stored expenses.
Existing records can be edited or deleted.
Dashboard displays total expenditure.
Learning Outcomes

This project helped in understanding:

Flask routing
GET and POST requests
Dynamic URLs
Jinja2 templating
SQLite database operations
CRUD implementation
Form handling in Flask
Frontend-backend integration
Future Enhancements
User authentication (Login/Signup)
Monthly expense reports
Category-wise analytics
Expense filtering
CSV export functionality
Interactive charts and dashboards
Cloud deployment
Author

Tanu

Built as a learning project to strengthen Flask, SQLite, and full-stack web development fundamentals. 🚀
