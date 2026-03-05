from datetime import datetime, timedelta
import os
import json
import base64
import pandas as pd

from flask import Flask, render_template, url_for, request, flash, redirect, jsonify
from flask_frozen import Freezer
from flask_flatpages import FlatPages
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user, current_user
from flask_admin import Admin, AdminIndexView, expose
from flask_admin.contrib.sqla import ModelView
from flask_mail import Mail, Message
from google import genai
from groq import Groq
from dotenv import load_dotenv

# --- CONFIGURATION ---
load_dotenv()

app = Flask(__name__)
app.config.from_object(__name__)
app.config['FLATPAGES_EXTENSION'] = '.md'
app.config['FREEZER_RELATIVE_URLS'] = True
app.config['FREEZER_DESTINATION_IGNORE'] = ['.git*', 'CNAME']
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024
app.secret_key = os.getenv('SECRET_KEY', 'super_secret_key_lea_web')

# Email Config
app.config['MAIL_SERVER'] = os.getenv('MAIL_SERVER', 'smtp.gmail.com')
app.config['MAIL_PORT'] = int(os.getenv('MAIL_PORT', 587))
app.config['MAIL_USE_TLS'] = os.getenv('MAIL_USE_TLS', 'True') == 'True'
app.config['MAIL_USERNAME'] = os.getenv('MAIL_USERNAME')
app.config['MAIL_PASSWORD'] = os.getenv('MAIL_PASSWORD')
app.config['MAIL_DEFAULT_SENDER'] = os.getenv('MAIL_USERNAME')

# Database Config
app.config['SQLALCHEMY_DATABASE_URI'] = 'mssql+pymssql://localhost:1433/LeaWeb'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Initialize Extensions
db = SQLAlchemy(app)
mail = Mail(app)
pages = FlatPages(app)
login_manager = LoginManager(app)
login_manager.login_view = 'login'

# AI Clients
GENAI_API_KEY = os.getenv("GENAI_API_KEY")
gemini_client = genai.Client(api_key=GENAI_API_KEY) if GENAI_API_KEY else None

# --- MODELS ---

class User(UserMixin, db.Model):
    __tablename__ = 'Users'
    user_id = db.Column(db.Integer, primary_key=True)
    user_name = db.Column(db.String(150), unique=True, nullable=False)
    password = db.Column(db.String(255), nullable=False)
    email = db.Column(db.String(150), unique=True, nullable=False)
    is_admin = db.Column(db.Boolean, default=False)

    def get_id(self):
        return str(self.user_id)
    
    @property
    def avatar_url(self):
        return f"https://ui-avatars.com/api/?name={self.user_name}&background=0D8ABC&color=fff"

class UserLog(db.Model):
    __tablename__ = 'User_log'
    user_id = db.Column(db.Integer, db.ForeignKey('Users.user_id'), primary_key=True)
    activity = db.Column(db.String(50), primary_key=True)
    activate_at = db.Column(db.DateTime, primary_key=True, default=datetime.utcnow)

class ContactSubmission(db.Model):
    __tablename__ = 'Contact_submission'
    submission_id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('Users.user_id'), nullable=True)
    full_name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), nullable=False)
    dashboard_name = db.Column(db.String(200))
    note = db.Column(db.Text)
    status = db.Column(db.String(50), default='chưa liên hệ')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class Challenge(db.Model):
    __tablename__ = 'Challenge'
    challenge_id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    category = db.Column(db.String(100))
    description = db.Column(db.Text)
    data = db.Column(db.NVARCHAR) 
    expected_value = db.Column(db.String(100))
    target_cell = db.Column(db.String(10))

class UserChallengeProgress(db.Model):
    __tablename__ = 'User_Challenge_Progress'
    user_id = db.Column(db.Integer, db.ForeignKey('Users.user_id'), primary_key=True)
    finished_challenge_id = db.Column(db.Integer, db.ForeignKey('Challenge.challenge_id'), primary_key=True)
    finished_time = db.Column(db.DateTime, primary_key=True, default=datetime.utcnow)

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# --- ADMIN CONFIGURATION ---

class AdminAuthMixin:
    """Mixin to handle authentication for Admin views."""
    def is_accessible(self):
        return current_user.is_authenticated and current_user.is_admin

    def inaccessible_callback(self, name, **kwargs):
        return redirect(url_for('login'))

class SecureModelView(AdminAuthMixin, ModelView):
    pass

class MyAdminIndexView(AdminAuthMixin, AdminIndexView):
    @expose('/')
    def index(self):
        user_count = User.query.count()
        
        # Calculate Average Streak
        users = User.query.all()
        today = datetime.utcnow().date()
        total_streak = 0
        
        for u in users:
            logs = UserLog.query.filter_by(user_id=u.user_id).all()
            if not logs: continue
            
            dates = sorted({l.activate_at.date() for l in logs}, reverse=True)
            streak = 0
            if dates and (dates[0] == today or dates[0] == today - timedelta(days=1)):
                streak = 1
                for i in range(len(dates) - 1):
                    if dates[i] - dates[i+1] == timedelta(days=1):
                        streak += 1
                    else:
                        break
            total_streak += streak

        avg_streak = round(total_streak / user_count, 1) if user_count > 0 else 0

        # Stats
        contact_total = ContactSubmission.query.count()
        contact_pending = ContactSubmission.query.filter_by(status='chưa liên hệ').count()
        challenge_count = Challenge.query.count()
        total_finished = UserChallengeProgress.query.count()
        avg_challenges = round(total_finished / user_count, 1) if user_count > 0 else 0

        return self.render('admin/dashboard.html',
                           user_count=user_count,
                           avg_streak=avg_streak,
                           contact_total=contact_total,
                           contact_pending=contact_pending,
                           contact_replied=contact_total - contact_pending,
                           challenge_count=challenge_count,
                           avg_challenges_per_user=avg_challenges)

admin = Admin(app, name='LeaWeb Admin', index_view=MyAdminIndexView())
admin.add_view(SecureModelView(User, db.session))
admin.add_view(SecureModelView(ContactSubmission, db.session))
admin.add_view(SecureModelView(Challenge, db.session))

# --- AUTHROUTES ---

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')
        
        if User.query.filter((User.user_name == username) | (User.email == email)).first():
            flash('Tài khoản hoặc Email đã tồn tại', 'error')
        else:
            is_admin = User.query.count() == 0
            new_user = User(user_name=username, email=email, password=password, is_admin=is_admin)
            db.session.add(new_user)
            db.session.commit()
            flash('Đăng ký thành công! Vui lòng đăng nhập.', 'success')
            return redirect(url_for('login'))
    return render_template('base/register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        user = User.query.filter_by(user_name=request.form.get('username')).first()
        if user and user.password == request.form.get('password'):
            login_user(user)
            db.session.add(UserLog(user_id=user.user_id, activity='log_in'))
            db.session.commit()
            return redirect('/admin') if user.is_admin else redirect(url_for('home'))
        flash('Sai thông tin đăng nhập', 'error')
    return render_template('base/login.html')

@app.route('/logout')
@login_required
def logout():
    db.session.add(UserLog(user_id=current_user.user_id, activity='log_out'))
    db.session.commit()
    logout_user()
    return redirect(url_for('home'))

@app.route('/api/log-activity', methods=['POST'])
def log_activity_api():
    if current_user.is_authenticated:
        activity = request.json.get('activity', 'log_out')
        db.session.add(UserLog(user_id=current_user.user_id, activity=activity))
        db.session.commit()
    return {"status": "logged"}

# --- CHALLENGE ROUTES ---

@app.route('/api/save-progress', methods=['POST'])
@login_required
def save_progress():
    data = request.json
    cid, status = data.get('challenge_id'), data.get('status')

    db.session.add(UserLog(user_id=current_user.user_id, activity='submit'))
    
    if status == 'Passed':
        if not UserChallengeProgress.query.filter_by(user_id=current_user.user_id, finished_challenge_id=cid).first():
            db.session.add(UserChallengeProgress(user_id=current_user.user_id, finished_challenge_id=cid))
    
    db.session.commit()
    return jsonify({'ok': True})

@app.route('/api/recommend-chart', methods=['POST'])
def recommend_chart():
    groq_key = os.getenv("GROQ_API_KEY")
    if not groq_key:
        return jsonify({'error': 'GROQ API key missing'}), 500
    
    try:
        client = Groq(api_key=groq_key)
        data = request.json
        
        prompt = f"""
        You are a data visualization expert.
        Dataset columns: {data.get('fields', [])}
        User goal: {data.get('goal', '')}
        
        Return ONLY a JSON object:
        {{
            "chart_type": "bar|line|scatter|pie|donut|bubble|histogram|box|violin|heatmap|density_heatmap|scatter3d|mesh3d|funnel|waterfall",
            "x_axis": "column_name",
            "y_axis": "column_name",
            "z_axis": "column_name_or_empty",
            "explanation": "Brief reasoning.",
            "how_to_read": "Simple reading guide."
        }}
        """

        completion = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": "You are a helpful assistant that outputs JSON."},
                {"role": "user", "content": prompt}
            ],
            response_format={"type": "json_object"}
        )
        return jsonify(json.loads(completion.choices[0].message.content))

    except Exception as e:
        return jsonify({'error': f"Groq Error: {str(e)}"}), 500

# --- CONTACT & PUBLIC ROUTES ---

@app.route('/contact/', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        user_id = current_user.user_id if current_user.is_authenticated else None
        new_sub = ContactSubmission(
            user_id=user_id,
            full_name=request.form.get('fullname'),
            email=request.form.get('email'),
            dashboard_name=request.form.get('dashboard_name'),
            note=request.form.get('description')
        )
        db.session.add(new_sub)
        db.session.commit()

        try:
            msg = Message(
                subject=f"New Dashboard Request from {request.form.get('fullname')}",
                recipients=[app.config['MAIL_USERNAME']],
                body=f"Name: {request.form.get('fullname')}\nEmail: {request.form.get('email')}\nDashboard: {request.form.get('dashboard_name')}\nNote: {request.form.get('description')}"
            )
            screenshot_data = request.form.get('dashboard_screenshot')
            if screenshot_data and ',' in screenshot_data:
                header, encoded = screenshot_data.split(',', 1)
                msg.attach("dashboard_preview.pdf", "application/pdf", base64.b64decode(encoded))
            
            mail.send(msg)
            flash("Gửi yêu cầu thành công!")
        except Exception as e:
            print(f"Email error: {e}")
            flash("Đã lưu yêu cầu nhưng không gửi được email.")

        return redirect(url_for('contact'))
    return render_template('pages/contact.html')

@app.route('/profile')
@login_required
def profile():
    # Streak Logic
    logs = UserLog.query.filter_by(user_id=current_user.user_id).all()
    streak = 0
    chart_dates, chart_hours = [], []
    
    if logs:
        logs_by_date = {}
        for l in logs:
            logs_by_date.setdefault(l.activate_at.date(), []).append(l.activate_at)
        
        sorted_dates = sorted(logs_by_date.keys(), reverse=True)
        today = datetime.utcnow().date()
        
        if sorted_dates and (sorted_dates[0] == today or sorted_dates[0] == (today - timedelta(days=1))):
            streak = 1
            streak_dates = [sorted_dates[0]]
            for i in range(len(sorted_dates)-1):
                if sorted_dates[i] - sorted_dates[i+1] == timedelta(days=1):
                    streak += 1
                    streak_dates.append(sorted_dates[i+1])
                else: break
            
            for d in reversed(streak_dates):
                times = logs_by_date[d]
                duration = (max(times) - min(times)).total_seconds() / 3600 if len(times) > 1 else 0.1
                chart_dates.append(d.strftime('%d/%m'))
                chart_hours.append(round(duration, 2))

    # Ranking
    ranking = db.session.query(
        User.user_id, User.user_name,
        db.func.count(UserChallengeProgress.finished_challenge_id).label('score')
    ).outerjoin(UserChallengeProgress, User.user_id == UserChallengeProgress.user_id) \
     .group_by(User.user_id, User.user_name) \
     .order_by(db.text('score DESC')).all()
    
    ranking_list = [{'user_id': r.user_id, 'user_name': r.user_name, 'score': r.score, 
                     'avatar_url': f"https://ui-avatars.com/api/?name={r.user_name}&background=0D8ABC&color=fff"} 
                    for r in ranking]

    # History
    history = []
    for h in UserChallengeProgress.query.filter_by(user_id=current_user.user_id).order_by(UserChallengeProgress.finished_time.desc()).all():
        c = Challenge.query.get(h.finished_challenge_id)
        if c: history.append({'title': c.name, 'date': h.finished_time, 'status': 'Passed', 'id': c.challenge_id})

    return render_template('pages/user_dashboard.html', 
                         user=current_user, streak=streak, 
                         rank=next((i+1 for i, r in enumerate(ranking_list) if r['user_id'] == current_user.user_id), len(ranking_list) + 1),
                         passed=len(history), total=Challenge.query.count(), history=history,
                         progress=int(len(history)/Challenge.query.count()*100) if Challenge.query.count() else 0,
                         chart_dates=json.dumps(chart_dates), chart_hours=json.dumps(chart_hours),
                         top_users=ranking_list[:10],
                         contacts=ContactSubmission.query.filter_by(user_id=current_user.user_id).order_by(ContactSubmission.created_at.desc()).all())

# --- HELPER & GENERIC ROUTES ---

def get_dataset_preview(filename, limit=10):
    try:
        path = os.path.join(app.root_path, 'static', 'Data', filename)
        if os.path.exists(path):
            df = pd.read_csv(path)
            return {'columns': df.columns.tolist(), 'rows': df.head(limit).values.tolist()}
    except Exception as e:
        print(f"Dataset Error: {e}")
    return None

@app.route('/')
@app.route('/home')
def home():
    return render_template('pages/home.html')

@app.route('/portfolio/')
def portfolio():
    projects = [p for p in pages if p.path.startswith('portfolio/')]
    tools = {t for p in projects if 'tools' in p.meta for t in p.meta['tools']}
    return render_template('pages/portfolio.html', projects=projects, tools=sorted(list(tools)))

# Helper for Portfolio Projects
def render_project(path, csv_file, template_name):
    page = pages.get(path)
    dataset = get_dataset_preview(csv_file)
    return render_template(template_name, page=page, dataset=dataset)

@app.route('/portfolio/airbnb')
def airbnb_project():
    return render_project('portfolio/AirBnB', 'AirBnB booking.csv', 'portfolio/AirBnB.html')

@app.route('/portfolio/croma')
def croma_project():
    return render_project('portfolio/Croma', 'croma_products_cleaned.csv', 'portfolio/Croma.html')

@app.route('/portfolio/samsung_price')
def samsung_price_project():
    return render_project('portfolio/Samsung_Price', 'Final_Price_Analysis.csv', 'portfolio/Samsung_Price.html')

@app.route('/portfolio/uber_booking')
def uber_booking_project():
    return render_project('portfolio/Uber_Booking', 'Uber ride.csv', 'portfolio/Uber_Booking.html')

@app.route('/portfolio/<path:path>/')
def page(path):
    return render_template('pages/page.html', page=pages.get_or_404(path))

@app.route('/excel-challenge/')
def excel_challenge_list():
    c = Challenge.query.order_by(Challenge.challenge_id).first()
    return redirect(url_for('excel_challenge_detail', challenge_id=c.challenge_id)) if c else render_template('pages/excel_challenge.html', challenge=None)

@app.route('/excel-challenge/<int:challenge_id>')
def excel_challenge_detail(challenge_id):
    c = Challenge.query.get_or_404(challenge_id)
    
    challenge_dict = {
        'challenge_id': c.challenge_id, 'title': c.name, 'category': c.category,
        'description': c.description, 'target_cell': c.target_cell,
        'initial_data': json.loads(c.data) if c.data else [],
        'expected_value': json.loads(c.expected_value) if c.expected_value and c.expected_value.startswith(('[', '{')) else c.expected_value
    }

    all_challenges = Challenge.query.order_by(Challenge.challenge_id).all()
    ids = [ch.challenge_id for ch in all_challenges]
    curr_idx = ids.index(c.challenge_id)
    
    passed_ids = {p.finished_challenge_id for p in UserChallengeProgress.query.filter_by(user_id=current_user.user_id).all()} if current_user.is_authenticated else set()
    categories = sorted({row.category for row in db.session.query(Challenge.category).distinct() if row.category})

    return render_template('pages/excel_challenge.html', 
                         challenge=challenge_dict, all_challenges=all_challenges,
                         prev_id=ids[curr_idx - 1] if curr_idx > 0 else None,
                         next_id=ids[curr_idx + 1] if curr_idx < len(ids) - 1 else None,
                         passed_ids=passed_ids, categories=categories)

if __name__ == '__main__':
    app.run(debug=True, port=8000)
