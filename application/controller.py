# from app import *
from flask import current_app as app
from flask import render_template

#Defining all routes
    #hms_app

@app.route("/")
def home():
    return "Welcome!"

@app.route("/login")
def login():
    return render_template("login_page.html")

@app.route("/register")
def register():
    return render_template("register_page.html")

#data_dictionary
app_dict=[
    {"trek_name":"abc","staff_name":"xyz","diff":"Neuro"},
    {"trek_name":"Leh","staff_name":"Steve","diff":"Medium"}
]

@app.route("/admin")
def admin_dashboard():
    return render_template("admin_dashboard.html",app_data=app_dict)