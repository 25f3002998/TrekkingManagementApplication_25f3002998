from flask import Flask
import os
from application.models import db

app=Flask(__name__)
app.secret_key=os.environ.get('TMA_SECRET_KEY','tma-dev-secret')

basedir=os.path.abspath(os.path.dirname(__file__))
db_path=os.path.join(basedir,'instance','tma.sqlite3')
app.config["SQLALCHEMY_DATABASE_URI"]=f"sqlite:///{db_path}"

db.init_app(app)
app.app_context().push()
print("TMA app setup done...")

from application import controller

app.register_blueprint(controller.bp)

if __name__=="__main__":
    app.run(debug=True)