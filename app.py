from flask import Flask
from application.models import db

app=None #App was below become a local variabl

#creating comnfiguration b/w app. controller and db model
def setup_app():
    app=Flask(__name__)
    app.config["SQLALCHEMY_DATABASE_URI"]="sqlite:///tma.sqlite3" #mysql, postr alternatives
    db.init_app(app) #linking b/w db & flask
    app.app_context().push() #Giving access of my curretn app to other modules
    print("TMA app is setup done...")

#executable of flask
setup_app() #calling
from application.controller import *
if __name__=="__main__":
    app.run(debug=True)