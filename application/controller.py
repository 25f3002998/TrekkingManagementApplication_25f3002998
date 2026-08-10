# from app import *
from flask import current_app as app
from flask import render_template,request,redirect,url_for
from application.models import *

#Defining all routes
    #hms_app

@app.route("/")
def home():
    return "Welcome!"

@app.route("/login",methods=["GET","POST"])
def login():
    #check user credential
    if request.method=="POST":
        email=request.form.get("email_id")
        pwd=request.form.get("password")
        user=db.session.query(user_credentials).filter(user_credentials.email_id==email,user_credentials.password==pwd).first()
        if user and user.role==0:
            return render_template("admin_dashboard.html")
        else:
            return redirect(url_for('register'))
            #redite("register_page.html") no need to render; still alternavtive way, amy ineffective
    return render_template("login_page.html")

#if admin redirect to admin dashboard    

@app.route("/register",methods=["GET","POST"])
def register():
    if request.method=="POST":
        
        email=request.form.get("email_id") #data from fron end form
        pwd=request.form.get("password")
        role=request.form.get("user_type")

        user=db.session.query(user_credentials).filter(user_credentials.email_id==email).first() #checkexistenc/uniquer
        if user:
            return render_template("register_page.html",err_msg="Sorry, this email is already registered!!")
        else:
            #need to store in user_credentials
            uc=user_credentials(email_id=email,password=pwd,role=int(role))
            db.session.add(uc)
            db.session.commit() #save in the db
  
    #when request type is get
    return render_template("register_page.html")

#data_dictionary
app_dict=[
    {"trek_name":"abc","staff_name":"xyz","diff":"Neuro"},
    {"trek_name":"Leh","staff_name":"Steve","diff":"Medium"}
]

@app.route("/admin")
def admin_dashboard():
    return render_template("admin_dashboard.html",app_data=app_dict)