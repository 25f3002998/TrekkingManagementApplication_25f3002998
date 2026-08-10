from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class user_credentials(db.Model):
    __tablename__='user_credentials'
    id=db.Column(db.Integer,primary_key=True)
    email_id=db.Column(db.String(),unique=True,nullable=False)
    password=db.Column(db.String(),nullable=False)
    role=db.Column(db.Integer,nullable=False) #for admin:0, staff:1, user:2

    trekker=db.relationship('trekker_profile',cascade='all,delete',backref='user_credentials')
    staff=db.relationship('staff_profile',cascade='all,delete',backref='user_credentials')


class trekker_profile(db.Model):
    __tablename__='trekker_profile'
    id=db.Column(db.Integer,primary_key=True)
    trekker_id=db.Column(db.Integer,db.ForeignKey('user_credentials.id'),nullable=False)
    full_name=db.Column(db.String(),nullable=False)
    contact_no=db.Column(db.String(),nullable=False)
    status=db.Column(db.Integer,nullable=False,default=1) # 1-Active, 0-Blacklisted


class staff_profile(db.Model):
    __tablename__='staff_profile'
    id=db.Column(db.Integer,primary_key=True)
    staff_id=db.Column(db.Integer,db.ForeignKey('user_credentials.id'),nullable=False)
    full_name=db.Column(db.String(),nullable=False)
    contact_no=db.Column(db.String(),nullable=False)
    status=db.Column(db.Integer,nullable=False,default=2)  # 2-Pending, 1-Accepted, 0-Rejected


class trek(db.Model):
    __tablename__ ='trek'
    id=db.Column(db.Integer,primary_key=True)
    name=db.Column(db.String(),nullable=False)
    location=db.Column(db.String(),nullable=True)
    difficulty=db.Column(db.Integer, nullable=True) # 0-Easy, 1-Moderate, 2-Hard
    available_slots=db.Column(db.Integer,nullable=True,default=0)
    assigned_staff_id=db.Column(db.Integer,db.ForeignKey('staff_profile.id'),nullable=True)
    start_date=db.Column(db.Date,nullable=True)
    end_date=db.Column(db.Date,nullable=True)


class booking(db.Model):
    __tablename__='booking'
    id=db.Column(db.Integer,primary_key=True)
    user_id=db.Column(db.Integer,db.ForeignKey('user_credentials.id'),nullable=False)
    trek_id=db.Column(db.Integer,db.ForeignKey('trek.id'),nullable=False)
    booking_date=db.Column(db.String(), nullable=True)
    status=db.Column(db.String(20), nullable=True)