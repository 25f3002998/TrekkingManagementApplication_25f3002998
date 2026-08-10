from flask import Flask

app=Flask(__name__)
app.app_context().push() #Giving access of my curretn app to other modules

#executable of flask
from controller import *
if __name__=="__main__":
    app.run(debug=True)