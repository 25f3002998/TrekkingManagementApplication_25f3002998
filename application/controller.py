from flask import Blueprint, render_template, request, redirect, url_for, session
from application.models import *
from datetime import datetime, date

bp = Blueprint('main', __name__)


def build_trek_summary(t):
    bookings_count=db.session.query(booking).filter(booking.trek_id==t.id).count()
    total_slots=(t.available_slots or 0)+bookings_count
    duration=None
    if t.start_date and t.end_date:
        try:
            duration=(t.end_date-t.start_date).days
        except Exception:
            duration=None
    today=date.today()
    if t.end_date and t.end_date<today:
        status='Completed'
    elif total_slots and bookings_count>=total_slots:
        status='Closed'
    else:
        status='Open'

    difficulty_value=t.difficulty
    if difficulty_value is None or difficulty_value=='':
        difficulty_label='N/A'
    elif str(difficulty_value)=='0':
        difficulty_label='Easy'
    elif str(difficulty_value)=='1':
        difficulty_label='Moderate'
    elif str(difficulty_value)=='2':
        difficulty_label='Hard'
    else:
        difficulty_label='N/A'

    assigned_staff_label='-'
    if t.assigned_staff_id:
        staff_row=db.session.query(staff_profile).filter(staff_profile.id == t.assigned_staff_id).first()
        if staff_row:
            assigned_staff_label=staff_row.full_name

    return {
        't':t,
        'bookings_count':bookings_count,
        'duration':duration,
        'status':status,
        'difficulty_label':difficulty_label,
        'assigned_staff_label':assigned_staff_label,
    }


def build_user_booking_summary(user_id):
    booking_rows=db.session.query(booking).filter(booking.user_id == user_id).all()
    history=[]
    for row in booking_rows:
        trek_row=db.session.query(trek).filter(trek.id==row.trek_id).first()
        if not trek_row:
            continue
        booking_status=row.status if row.status else 'Booked'
        if trek_row.end_date and trek_row.end_date<date.today() and booking_status=='Booked':
            booking_status='Completed'
        history.append({
            'booking_date':row.booking_date,
            'trek_name':trek_row.name,
            'location':trek_row.location,
            'status':booking_status,
        })
    return history


def build_staff_trek_summary(staff_id):
    treks=db.session.query(trek).filter(trek.assigned_staff_id==staff_id).all()
    summary=[]
    for t in treks:
        bookings_count=db.session.query(booking).filter(booking.trek_id==t.id).count()
        total_slots=(t.available_slots or 0)+bookings_count
        today=date.today()
        if t.end_date and t.end_date<today:
            status='Completed'
        elif total_slots and bookings_count>=total_slots:
            status='Closed'
        else:
            status='Open'
        summary.append({
            't':t,
            'bookings_count':bookings_count,
            'status':status,
            'difficulty_label':build_trek_summary(t)['difficulty_label'],
        })
    return summary


def build_staff_option_list():
    staff_rows=db.session.query(staff_profile).all()
    options=[]
    for staff in staff_rows:
        user_obj=db.session.query(user_credentials).filter(user_credentials.id == staff.staff_id).first()
        options.append({
            'id':staff.id,
            'name':staff.full_name,
            'email':user_obj.email_id if user_obj else '-',
            'status':staff.status,
        })
    return options


@bp.route("/")
def home():
    return redirect(url_for("main.login"))


@bp.route("/login", methods=["GET","POST"])
def login():
    if request.method=="POST":
        email=request.form.get("email_id")
        pwd=request.form.get("password")
        user=db.session.query(user_credentials).filter(
            user_credentials.email_id==email,
            user_credentials.password==pwd,
        ).first()
        if user and user.role==0:
            session['user_id']=user.id
            session['user_role']=user.role
            return redirect(url_for('main.admin_dashboard'))
        elif user and user.role==1:
            session['user_id']=user.id
            session['user_role']=user.role
            return redirect(url_for('main.staff_dashboard'))
        elif user and user.role==2:
            session['user_id']=user.id
            session['user_role']=user.role
            return redirect(url_for('main.user_dashboard'))
        return redirect(url_for('main.register'))
    return render_template("login_page.html")


@bp.route("/register",methods=["GET","POST"])
def register():
    if request.method=="POST":
        email=request.form.get("email_id")
        pwd=request.form.get("password")
        role=request.form.get("user_type")

        user=db.session.query(user_credentials).filter(user_credentials.email_id==email).first()
        if user:
            return render_template("register_page.html",err_msg="Sorry, this email is already registered!!")

        uc=user_credentials(email_id=email,password=pwd,role=int(role))
        db.session.add(uc)
        db.session.commit()

        name=request.form.get("full_name")
        contact_number=request.form.get("contact_no")
        if int(role)==2:
            trekker_prof=trekker_profile(trekker_id=uc.id,full_name=name,contact_no=contact_number)
            db.session.add(trekker_prof)
        else:
            staff_prof=staff_profile(staff_id=uc.id,full_name=name,contact_no=contact_number)
            db.session.add(staff_prof)
        db.session.commit()

    return render_template("register_page.html")


@bp.route("/admin")
def admin_dashboard():
    total_users=db.session.query(user_credentials).filter(user_credentials.role == 2).count()
    total_staff=db.session.query(user_credentials).filter(user_credentials.role == 1).count()
    total_admins=db.session.query(user_credentials).filter(user_credentials.role == 0).count()
    total_treks=db.session.query(trek).count()
    total_bookings=db.session.query(booking).count()

    treks=db.session.query(trek).all()
    treks_summary=[build_trek_summary(t) for t in treks]
    new_treks=[item for item in treks_summary if item['status']=='Open']
    upcoming_treks=[item for item in treks_summary if item['status'] in ('Open','Closed')]
    completed_treks=[item for item in treks_summary if item['status']=='Completed']
    staff_options=build_staff_option_list()
    pending_staff=[item for item in staff_options if item['status']==2]
    approved_staff=[item for item in staff_options if item['status']==1]

    return render_template(
        "admin_dashboard.html",
        total_users=total_users,
        total_staff=total_staff,
        total_admins=total_admins,
        total_treks=total_treks,
        total_bookings=total_bookings,
        new_treks=new_treks,
        upcoming_treks=upcoming_treks,
        completed_treks=completed_treks,
        staff_options=staff_options,
        pending_staff=pending_staff,
        approved_staff=approved_staff,
    )


@bp.route('/staff/<int:staff_id>/approve',methods=['POST'])
def approve_staff(staff_id):
    staff_obj=db.session.query(staff_profile).filter(staff_profile.id==staff_id).first()
    if not staff_obj:
        return redirect(url_for('main.admin_dashboard'))
    try:
        staff_obj.status=1
        db.session.commit()
    except Exception:
        db.session.rollback()
    return redirect(url_for('main.admin_dashboard'))


@bp.route('/trek/<int:trek_id>/assign_staff',methods=['POST'])
def assign_staff(trek_id):
    trek_obj=db.session.query(trek).filter(trek.id==trek_id).first()
    if not trek_obj:
        return redirect(url_for('main.admin_dashboard'))
    staff_id=request.form.get('staff_id')
    try:
        if staff_id:
            staff_obj=db.session.query(staff_profile).filter(staff_profile.id==int(staff_id),staff_profile.status==1).first()
            if staff_obj:
                trek_obj.assigned_staff_id=staff_obj.id
                db.session.commit()
    except Exception:
        db.session.rollback()
    return redirect(url_for('main.admin_dashboard'))


@bp.route('/user/dashboard')
def user_dashboard():
    user_id=session.get('user_id')
    if not user_id:
        return redirect(url_for('main.login'))

    user_obj=db.session.query(user_credentials).filter(user_credentials.id==user_id).first()
    trekker_obj=db.session.query(trekker_profile).filter(trekker_profile.trekker_id==user_id).first()
    if not user_obj or user_obj.role!=2:
        return redirect(url_for('main.login'))

    open_treks=[]
    all_treks=db.session.query(trek).all()
    for item in [build_trek_summary(t) for t in all_treks]:
        if item['status']=='Open':
            open_treks.append(item)

    booking_history=build_user_booking_summary(user_id)
    booked_count=len(booking_history)

    return render_template(
        'user_dashboard.html',
        user_name=trekker_obj.full_name if trekker_obj else 'User',
        user_email=user_obj.email_id,
        booked_count=booked_count,
        open_treks=open_treks,
        booking_history=booking_history,
    )


@bp.route('/staff/dashboard')
def staff_dashboard():
    user_id=session.get('user_id')
    if not user_id:
        return redirect(url_for('main.login'))

    user_obj=db.session.query(user_credentials).filter(user_credentials.id==user_id).first()
    staff_obj=db.session.query(staff_profile).filter(staff_profile.staff_id==user_id).first()
    if not user_obj or user_obj.role!=1:
        return redirect(url_for('main.login'))

    assigned_treks=build_staff_trek_summary(staff_obj.id if staff_obj else 0)
    live_treks=[item for item in assigned_treks if item['status']=='Open']
    completed_treks=[item for item in assigned_treks if item['status']=='Completed']

    return render_template(
        'staff_dashboard.html',
        staff_name=staff_obj.full_name if staff_obj else 'Staff',
        staff_email=user_obj.email_id,
        assigned_count=len(assigned_treks),
        live_count=len(live_treks),
        completed_count=len(completed_treks),
        live_treks=live_treks,
        completed_treks=completed_treks,
    )


@bp.route('/treks/create',methods=['GET','POST'])
def create_trek():
    msg=''
    if request.method=='POST':
        name=request.form.get('name')
        location=request.form.get('location')
        difficulty=request.form.get('difficulty')
        slots=request.form.get('available_slots')
        start_date=request.form.get('start_date')
        end_date=request.form.get('end_date')

        if not name or not slots:
            msg='Name and available slots are required.'
        else:
            try:
                sd=None
                ed=None
                if start_date:
                    sd=datetime.strptime(start_date.strip(),'%Y-%m-%d').date()
                if end_date:
                    ed=datetime.strptime(end_date.strip(),'%Y-%m-%d').date()
                if sd and ed and sd > ed:
                    msg='Start date must be before or equal to end date.'
                    return render_template('create_trek.html',msg=msg,page_title='Create Trek',submit_text='Create Trek')

                diff_val=int(difficulty) if difficulty not in (None,'') else None
                t = trek(name=name,location=location,difficulty=diff_val,available_slots=int(slots),start_date=sd,end_date=ed)
                db.session.add(t)
                db.session.commit()
                staff_id=request.form.get('staff_id')
                if staff_id:
                    staff_obj=db.session.query(staff_profile).filter(staff_profile.id==int(staff_id),staff_profile.status==1).first()
                    if staff_obj:
                        t.assigned_staff_id=staff_obj.id
                        db.session.commit()
                return redirect(url_for('main.admin_dashboard'))
            except Exception as e:
                db.session.rollback()
                msg=f'Error creating trek: {e}'

    return render_template('create_trek.html',msg=msg,page_title='Create Trek',submit_text='Create Trek',approved_staff=build_staff_option_list())


@bp.route('/treks/<int:trek_id>/edit',methods=['GET','POST'])
def edit_trek(trek_id):
    t = db.session.query(trek).filter(trek.id ==trek_id).first()
    if not t:
        return 'Trek not found',404

    msg=''
    if request.method=='POST':
        name=request.form.get('name')
        location=request.form.get('location')
        difficulty=request.form.get('difficulty')
        slots=request.form.get('available_slots')
        start_date=request.form.get('start_date')
        end_date=request.form.get('end_date')

        try:
            sd=None
            ed=None
            if start_date:
                sd=datetime.strptime(start_date.strip(), '%Y-%m-%d').date()
            if end_date:
                ed=datetime.strptime(end_date.strip(), '%Y-%m-%d').date()
            if sd and ed and sd > ed:
                msg='Start date must be before or equal to end date.'
                return render_template('create_trek.html',msg=msg,trek=t,page_title='Editing Trek',submit_text='Save Changes')
        except ValueError:
            msg='Invalid date format, use YYYY-MM-DD.'
            return render_template('create_trek.html',msg=msg,trek=t, page_title='Editing Trek',submit_text='Save Changes')

        try:
            t.name=name
            t.location=location
            t.difficulty=int(difficulty) if difficulty not in (None, '') else None
            t.available_slots=int(slots) if slots else t.available_slots
            t.start_date=sd
            t.end_date=ed
            staff_id=request.form.get('staff_id')
            if staff_id:
                staff_obj=db.session.query(staff_profile).filter(staff_profile.id==int(staff_id), staff_profile.status==1).first()
                if staff_obj:
                    t.assigned_staff_id=staff_obj.id
            db.session.commit()
            return redirect(url_for('main.admin_dashboard'))
        except Exception as e:
            db.session.rollback()
            msg=f'Error updating trek:{e}'

    return render_template('create_trek.html',msg=msg,trek=t,page_title='Editing Trek',submit_text='Save Changes',approved_staff=build_staff_option_list())


@bp.route('/trek/<int:trek_id>/book',methods=['GET','POST'])
def book_trek(trek_id):
    user_id=session.get('user_id')
    user_role=session.get('user_role')
    if not user_id or user_role!=2:
        return redirect(url_for('main.login'))

    t=db.session.query(trek).filter(trek.id==trek_id).first()
    if not t:
        return 'Trek not found',404
    if t.available_slots is None or t.available_slots<= 0:
        return redirect(url_for('main.user_dashboard'))

    user=db.session.query(user_credentials).filter(user_credentials.id==user_id,user_credentials.role==2).first()
    if not user:
        return redirect(url_for('main.login'))

    existing_booking=db.session.query(booking).filter(booking.user_id==user.id,booking.trek_id==t.id).first()
    if existing_booking:
        return redirect(url_for('main.user_dashboard'))

    try:
        b=booking(user_id=user.id,trek_id=t.id,booking_date=date.today().isoformat(),status='Booked')
        t.available_slots=t.available_slots-1
        db.session.add(b)
        db.session.commit()
    except Exception:
        db.session.rollback()

    return redirect(url_for('main.user_dashboard'))


@bp.route('/treks/<int:trek_id>/delete',methods=['GET','POST'])
def delete_trek(trek_id):
    t = db.session.query(trek).filter(trek.id==trek_id).first()
    if not t:
        return redirect(url_for('main.admin_dashboard'))
    try:
        db.session.query(booking).filter(booking.trek_id==t.id).delete()
        db.session.delete(t)
        db.session.commit()
    except Exception:
        db.session.rollback()
    return redirect(url_for('main.admin_dashboard'))
