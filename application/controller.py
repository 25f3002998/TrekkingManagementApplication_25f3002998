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
        elif user and user.role==1:
            return render_template("user_staff_trek_details_history.html")
        elif user and user.role==2:
            return render_template("user_history.html")
        else:
            return redirect(url_for('register'))
            # SHOW ERROR <-----------------------------------------------------
            #no need to render; still alternavtive way, amy ineffective
    return render_template("login_page.html")

#if admin redirect to admin dashboard    

@app.route("/register",methods=["GET","POST"])
def register():
    if request.method=="POST":
        #data from front end form
        email=request.form.get("email_id")
        pwd=request.form.get("password")
        role=request.form.get("user_type")

        #check existenc/uniquer
        user=db.session.query(user_credentials).filter(user_credentials.email_id==email).first()
        if user:
            return render_template("register_page.html",err_msg="Sorry, this email is already registered!!")
        else:
            #need to store in user_credentials
            uc=user_credentials(email_id=email,password=pwd,role=int(role))
            db.session.add(uc)
            db.session.commit() #save in the db
            #After user credential are stored, then separate trekker & staff
            name=request.form.get("full_name")
            contact_number=request.form.get("contact_no")
            if int(role)==2:
                trekker_prof=trekker_profile(trekker_id=uc.id,full_name=name,contact_no=contact_number)
                db.session.add(trekker_prof)
            else:
                staff_prof=staff_profile(staff_id=uc.id,full_name=name,contact_no=contact_number)
                db.session.add(staff_prof)
            db.session.commit() #Save everything, before too since _

    #when request type is GET
    return render_template("register_page.html")

# #data_dictionary
# app_dict=[
#     {"trek_name":"abc","staff_name":"xyz","diff":"Neuro"},
#     {"trek_name":"Leh","staff_name":"Steve","diff":"Medium"}
# ]

@app.route("/admin")
def admin_dashboard():
    return render_template("admin_dashboard.html",app_data=app_dict)