from flask import Blueprint, render_template, redirect, url_for, request, flash
from flask_login import login_required, current_user
from shared.database.models import User, Topic, DailyActivity
from datetime import date, timedelta

module2_bp = Blueprint('module2', __name__)

@module2_bp.route('/profile', methods=['GET', 'POST'])
@login_required
def profile():
    if request.method == 'POST':
        current_user.academic_level = request.form.get('academic_level')
        age = request.form.get('age')
        if age:
            current_user.age = int(age)
        current_user.board = request.form.get('board') or None
        current_user.class_grade = request.form.get('class_grade') or None
        current_user.save()
        flash('Profile updated successfully')
        return redirect(url_for('module2.profile'))

    uid = str(current_user.id)
    total_topics = Topic.objects(user_id=uid).count()

    # Build 52-week activity map
    today = date.today()
    start = today - timedelta(weeks=52)
    activities = DailyActivity.objects(user_id=uid, date__gte=start.isoformat())
    activity_map = {a.date: a.topics_count for a in activities}

    # Build calendar grid: list of weeks (each week = list of 7 days)
    calendar = []
    current_day = start - timedelta(days=start.weekday())  # align to Monday
    while current_day <= today:
        week = []
        for _ in range(7):
            count = activity_map.get(current_day.isoformat(), 0)
            week.append({'date': current_day.isoformat(), 'count': count})
            current_day += timedelta(days=1)
        calendar.append(week)

    active_days = sum(1 for v in activity_map.values() if v > 0)

    # Max streak
    max_streak = streak = 0
    for i in range((today - start).days + 1):
        d = (start + timedelta(days=i)).isoformat()
        if activity_map.get(d, 0) > 0:
            streak += 1
            max_streak = max(max_streak, streak)
        else:
            streak = 0

    return render_template('module2_user_data/frontend/profile.html',
                           total_topics=total_topics,
                           calendar=calendar,
                           active_days=active_days,
                           max_streak=max_streak)

@module2_bp.route('/topic-history')
@login_required
def topic_history():
    topics = Topic.objects(user_id=str(current_user.id)).order_by('-created_at')
    return render_template('module2_user_data/frontend/topic_history_new.html', topics=topics)

@module2_bp.route('/topic/<topic_id>')
@login_required
def view_topic(topic_id):
    topic = Topic.objects(id=topic_id).first()
    if not topic:
        flash('Topic not found')
        return redirect(url_for('module2.topic_history'))
    if topic.user_id != str(current_user.id):
        flash('Access denied')
        return redirect(url_for('module2.topic_history'))
    return render_template('module2_user_data/frontend/view_topic.html', topic=topic)
