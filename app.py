from flask import Flask, render_template, request, redirect, url_for, flash, jsonify, session
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, UserMixin, login_user, logout_user, login_required, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime
import os
import math

# ─────────────────────────────────────────────
#  APP SETUP
# ─────────────────────────────────────────────
app = Flask(__name__)
app.config['SECRET_KEY']                  = 'danceverse-super-secret-2024'
app.config['SQLALCHEMY_DATABASE_URI']     = 'sqlite:///danceverse.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db            = SQLAlchemy(app)
login_manager = LoginManager(app)
login_manager.login_view = 'login'

# ─────────────────────────────────────────────
#  DATABASE MODELS
# ─────────────────────────────────────────────
class User(UserMixin, db.Model):
    id            = db.Column(db.Integer, primary_key=True)
    name          = db.Column(db.String(120), nullable=False)
    email         = db.Column(db.String(150), unique=True, nullable=False)
    password_hash = db.Column(db.String(256))
    phone         = db.Column(db.String(15))
    city          = db.Column(db.String(80))
    state         = db.Column(db.String(80))
    bookings      = db.relationship('Booking', backref='user', lazy=True)
    reviews       = db.relationship('Review',  backref='user', lazy=True)

class Academy(db.Model):
    id          = db.Column(db.Integer, primary_key=True)
    name        = db.Column(db.String(150), nullable=False)
    address     = db.Column(db.String(300))
    city        = db.Column(db.String(80), nullable=False)
    state       = db.Column(db.String(80), nullable=False)
    phone       = db.Column(db.String(15))
    email       = db.Column(db.String(150))
    latitude    = db.Column(db.Float,  default=0.0)
    longitude   = db.Column(db.Float,  default=0.0)
    rating      = db.Column(db.Float,  default=0.0)
    is_verified = db.Column(db.Boolean, default=False)
    description = db.Column(db.Text)
    image_url   = db.Column(db.String(400))
    video_url   = db.Column(db.String(400))
    classes     = db.relationship('DanceClass', backref='academy', lazy=True)
    reviews     = db.relationship('Review',     backref='academy', lazy=True)
    bookings    = db.relationship('Booking',    backref='academy', lazy=True)

class DanceClass(db.Model):
    id          = db.Column(db.Integer, primary_key=True)
    academy_id  = db.Column(db.Integer, db.ForeignKey('academy.id'), nullable=False)
    style       = db.Column(db.String(80))
    level       = db.Column(db.String(50))
    age_group   = db.Column(db.String(30), default='All Ages')
    timing      = db.Column(db.String(120))
    fee_monthly = db.Column(db.Integer, default=0)
    fee_demo    = db.Column(db.Integer, default=0)
    duration    = db.Column(db.String(40))
    instructor  = db.Column(db.String(100))
    seats_left  = db.Column(db.Integer, default=10)
    bookings    = db.relationship('Booking', backref='dance_class', lazy=True)

class Booking(db.Model):
    id           = db.Column(db.Integer, primary_key=True)
    user_id      = db.Column(db.Integer, db.ForeignKey('user.id'),        nullable=False)
    class_id     = db.Column(db.Integer, db.ForeignKey('dance_class.id'), nullable=False)
    academy_id   = db.Column(db.Integer, db.ForeignKey('academy.id'),     nullable=False)
    booking_date = db.Column(db.String(20))
    booking_type = db.Column(db.String(20), default='demo')
    status       = db.Column(db.String(20), default='confirmed')
    created_at   = db.Column(db.DateTime,   default=datetime.utcnow)

class Review(db.Model):
    id         = db.Column(db.Integer, primary_key=True)
    user_id    = db.Column(db.Integer, db.ForeignKey('user.id'),    nullable=False)
    academy_id = db.Column(db.Integer, db.ForeignKey('academy.id'), nullable=False)
    rating     = db.Column(db.Integer, nullable=False)
    comment    = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# ─────────────────────────────────────────────
#  HAVERSINE
# ─────────────────────────────────────────────
def haversine(lat1, lon1, lat2, lon2):
    R = 6371
    d_lat = math.radians(lat2 - lat1)
    d_lon = math.radians(lon2 - lon1)
    a = (math.sin(d_lat / 2) ** 2 +
         math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) *
         math.sin(d_lon / 2) ** 2)
    return R * 2 * math.asin(math.sqrt(a))

# ─────────────────────────────────────────────
#  ROUTES
# ─────────────────────────────────────────────

# ── HOME
@app.route('/')
def index():
    featured = Academy.query.filter_by(is_verified=True).limit(6).all()
    styles   = [r[0] for r in db.session.query(DanceClass.style).distinct().all()]
    return render_template('index.html', academies=featured, styles=styles)

# ── SEARCH
@app.route('/search')
def search():
    state     = request.args.get('state', '')
    city      = request.args.get('city',  '')
    style     = request.args.get('style', '')
    age_group = request.args.get('age_group', '')
    q = Academy.query
    if state:
        q = q.filter(Academy.state.ilike(f'%{state}%'))
    if city:
        q = q.filter(Academy.city.ilike(f'%{city}%'))
    if style or age_group:
        q = q.join(DanceClass)
        if style:
            q = q.filter(DanceClass.style.ilike(f'%{style}%'))
        if age_group:
            q = q.filter(DanceClass.age_group == age_group)
    academies   = q.distinct().all()
    states      = [r[0] for r in db.session.query(Academy.state).distinct().all()]
    cities      = [r[0] for r in db.session.query(Academy.city).distinct().all()]
    styles_list = [r[0] for r in db.session.query(DanceClass.style).distinct().all()]
    age_groups  = ['Kids (5–12)', 'Teens (13–17)', 'Adults (18+)', 'All Ages']
    return render_template('search.html', academies=academies,
                           states=states, cities=cities, styles=styles_list,
                           age_groups=age_groups,
                           sel_state=state, sel_city=city,
                           sel_style=style, sel_age=age_group)

# ── MAP API
@app.route('/api/academies')
def api_academies():
    state     = request.args.get('state', '')
    city      = request.args.get('city',  '')
    style     = request.args.get('style', '')
    age_group = request.args.get('age_group', '')
    q = Academy.query
    if state:
        q = q.filter(Academy.state.ilike(f'%{state}%'))
    if city:
        q = q.filter(Academy.city.ilike(f'%{city}%'))
    if style or age_group:
        q = q.join(DanceClass)
        if style:
            q = q.filter(DanceClass.style.ilike(f'%{style}%'))
        if age_group:
            q = q.filter(DanceClass.age_group == age_group)
    return jsonify([{
        'id':         a.id,
        'name':       a.name,
        'city':       a.city,
        'state':      a.state,
        'lat':        a.latitude,
        'lng':        a.longitude,
        'rating':     a.rating,
        'verified':   a.is_verified,
        'image':      a.image_url,
        'styles':     list({c.style for c in a.classes}),
        'age_groups': list({c.age_group for c in a.classes})
    } for a in q.distinct().all()])

# ── NEAREST API
@app.route('/api/nearest')
def api_nearest():
    try:
        user_lat  = float(request.args.get('lat'))
        user_lng  = float(request.args.get('lng'))
        limit     = int(request.args.get('limit', 10))
        age_group = request.args.get('age_group', '')
    except (TypeError, ValueError):
        return jsonify({'error': 'lat and lng are required'}), 400
    q = Academy.query.filter(
        Academy.latitude  != 0.0,
        Academy.longitude != 0.0
    )
    if age_group:
        q = q.join(DanceClass)
        q = q.filter(DanceClass.age_group == age_group)
    results = []
    for a in q.distinct().all():
        dist = haversine(user_lat, user_lng, a.latitude, a.longitude)
        results.append({
            'id':         a.id,
            'name':       a.name,
            'city':       a.city,
            'state':      a.state,
            'lat':        a.latitude,
            'lng':        a.longitude,
            'rating':     a.rating,
            'verified':   a.is_verified,
            'image':      a.image_url,
            'distance':   round(dist, 1),
            'styles':     list({c.style for c in a.classes}),
            'age_groups': list({c.age_group for c in a.classes})
        })
    results.sort(key=lambda x: x['distance'])
    return jsonify(results[:limit])

# ── ACADEMY DETAIL
@app.route('/academy/<int:aid>')
def academy_detail(aid):
    a       = Academy.query.get_or_404(aid)
    classes = DanceClass.query.filter_by(academy_id=aid).all()
    reviews = Review.query.filter_by(academy_id=aid).order_by(Review.id.desc()).all()
    return render_template('academy.html', academy=a, classes=classes, reviews=reviews)

# ── BOOK CLASS
@app.route('/book/<int:cid>', methods=['GET','POST'])
@login_required
def book(cid):
    cls     = DanceClass.query.get_or_404(cid)
    academy = Academy.query.get(cls.academy_id)
    if request.method == 'POST':
        b = Booking(
            user_id      = current_user.id,
            class_id     = cid,
            academy_id   = academy.id,
            booking_date = request.form.get('date'),
            booking_type = request.form.get('type', 'demo')
        )
        db.session.add(b)
        db.session.commit()
        flash('🎉 Booking Confirmed! See you on the dance floor!', 'success')
        return redirect(url_for('dashboard'))
    return render_template('booking.html', cls=cls, academy=academy)

# ── AUTH
@app.route('/register', methods=['GET','POST'])
def register():
    if request.method == 'POST':
        if User.query.filter_by(email=request.form['email']).first():
            flash('Email already exists. Please login.', 'danger')
            return redirect(url_for('login'))
        u = User(name=request.form['name'], email=request.form['email'],
                 phone=request.form.get('phone',''),
                 password_hash=generate_password_hash(request.form['password']))
        db.session.add(u)
        db.session.commit()
        login_user(u)
        flash('Welcome to Dance Verse! 🕺', 'success')
        return redirect(url_for('index'))
    return render_template('register.html')

@app.route('/login', methods=['GET','POST'])
def login():
    if request.method == 'POST':
        u = User.query.filter_by(email=request.form['email']).first()
        if u and check_password_hash(u.password_hash, request.form['password']):
            login_user(u)
            return redirect(url_for('dashboard'))
        flash('Wrong email or password.', 'danger')
    return render_template('login.html')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('index'))

# ── DASHBOARD
@app.route('/dashboard')
@login_required
def dashboard():
    bookings = Booking.query.filter_by(user_id=current_user.id)\
                            .order_by(Booking.created_at.desc()).all()
    return render_template('dashboard.html', bookings=bookings)

# ── REVIEW
@app.route('/review/<int:aid>', methods=['POST'])
@login_required
def add_review(aid):
    r = Review(user_id=current_user.id, academy_id=aid,
               rating=int(request.form.get('rating', 5)),
               comment=request.form.get('comment', ''))
    db.session.add(r)
    a     = Academy.query.get(aid)
    all_r = Review.query.filter_by(academy_id=aid).all()
    a.rating = sum(x.rating for x in all_r) / len(all_r)
    db.session.commit()
    flash('Review submitted! ⭐', 'success')
    return redirect(url_for('academy_detail', aid=aid))

# ─────────────────────────────────────────────
#  ENTRY POINT
# ─────────────────────────────────────────────
if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True, host='0.0.0.0', port=5000)