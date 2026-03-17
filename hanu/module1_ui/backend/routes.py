from flask import Blueprint, render_template, redirect, url_for, request, flash
from flask_login import login_user, logout_user, login_required, current_user
from shared.database.models import User
from shared.utils.syllabus import get_syllabus_for_level, get_random_suggestions, get_syllabus_for_board_class, get_important_topics, SCHOOL_LEVELS

module1_bp = Blueprint('module1', __name__)

@module1_bp.route('/')
def home():
    return render_template('module1_ui/frontend/home.html')

@module1_bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        user = User.objects(username=username).first()
        if user and user.check_password(password):
            login_user(user)
            return redirect(url_for('module1.dashboard'))
        flash('Invalid credentials')
    return render_template('module1_ui/frontend/login.html')

@module1_bp.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')
        academic_level = request.form.get('academic_level', 'high_school')
        age = request.form.get('age', 18)
        board = request.form.get('board') or None
        class_grade = request.form.get('class_grade') or None

        if User.objects(username=username).first():
            flash('Username already exists')
            return redirect(url_for('module1.register'))
        if User.objects(email=email).first():
            flash('Email already registered')
            return redirect(url_for('module1.register'))

        user = User(username=username, email=email, academic_level=academic_level,
                    age=int(age), board=board, class_grade=class_grade)
        user.set_password(password)
        user.save()
        login_user(user)
        return redirect(url_for('module1.dashboard'))
    return render_template('module1_ui/frontend/register.html')

@module1_bp.route('/dashboard')
@login_required
def dashboard():
    from shared.database.models import Topic, DailyActivity
    from datetime import datetime, date

    # Record daily visit
    today_str = date.today().isoformat()
    uid = str(current_user.id)
    activity = DailyActivity.objects(user_id=uid, date=today_str).first()
    if activity:
        activity.update(inc__visits=1)
    else:
        DailyActivity(user_id=uid, date=today_str, visits=1, topics_count=0).save()

    today_start = datetime.combine(date.today(), datetime.min.time())
    today_topics = Topic.objects(user_id=uid, created_at__gte=today_start).order_by('-created_at')
    total_topics = Topic.objects(user_id=uid).count()

    is_school = current_user.academic_level in SCHOOL_LEVELS
    board_syllabus = {}
    important_topics = []
    suggestions = []

    if is_school and current_user.board and current_user.class_grade:
        board_syllabus = get_syllabus_for_board_class(current_user.board, current_user.class_grade)
        important_topics = get_important_topics(current_user.board, current_user.class_grade)
    else:
        suggestions = get_random_suggestions(current_user.academic_level, 5)

    return render_template('module1_ui/frontend/dashboard_new.html',
                           today_topics=today_topics,
                           total_topics=total_topics,
                           is_school=is_school,
                           board_syllabus=board_syllabus,
                           important_topics=important_topics,
                           suggestions=suggestions)

@module1_bp.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('module1.home'))
