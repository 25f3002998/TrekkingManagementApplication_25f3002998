from flask_sqlalchemy import SQLAlchemy

db=SQLAlchemy()

#everything in small letters

class user_credentials(db.Model):
    __tablename__='user_credentials' #user defined table name
    id=db.Column(db.Integer,primary_key=True)
    email_id=db.Column(db.String,unique=True,nullable=False)
    password=db.Column(db.String,nullable=False)
    role=db.Column(db.Integer,nullable=False) #allowed only admin:0/staff:1/user:2
    #Relation column linking parent to child. Ex: linking to trekker/staff profile
    trekker=db.relationship('trekker_profile',cascade='all,delete',backref='user_credentials')
    staff=db.relationship('staff_profile',cascade='all,delete',backref='user_credentials')

class trekker_profile(db.Model):
    __tablename__='trekker_profile'
    id=db.Column(db.Integer,primary_key=True)
    trekker_id=db.Column(db.Integer,db.ForeignKey('user_credentials.id'),nullable=False) #linking child to parent
    full_name=db.Column(db.String,nullable=False)
    contact_no=db.Column(db.Integer,nullable=False)
    status=db.Column(db.Integer,nullable=False,default=1) #1-Active, 0-Blacklisted

class staff_profile(db.Model):
    __tablename__='staff_profile'
    id=db.Column(db.Integer,primary_key=True)
    staff_id=db.Column(db.Integer,db.ForeignKey('user_credentials.id'),nullable=False) #linking child to parent
    full_name=db.Column(db.String,nullable=False)
    contact_no=db.Column(db.Integer,nullable=False)
    status=db.Column(db.Integer,nullable=False,default=2) #2-Pending, 1-Accepted, 0-Rejected