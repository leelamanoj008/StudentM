from flask import Blueprint, render_template, redirect, url_for, request, flash, jsonify
from flask_login import login_required, current_user
from shared.database.models import Reminder, StudyPlan
from datetime import datetime, date, timedelta

module5_bp = Blueprint('module5', __name__)

@module5_bp.route('/reminders')
@login_required
def reminders():
    user_reminders = Reminder.objects(user_id=str(current_user.id)).order_by('scheduled_time')
    now = datetime.utcnow()
    return render_template('module5_reminders/frontend/reminders.html', reminders=user_reminders, now=now)

@module5_bp.route('/add-reminder', methods=['POST'])
@login_required
def add_reminder():
    message = request.form.get('message')
    scheduled_date = request.form.get('scheduled_date')
    scheduled_time = request.form.get('scheduled_time')
    reminder_type = request.form.get('reminder_type', 'study')

    if not message or not scheduled_date or not scheduled_time:
        flash('All fields are required')
        return redirect(url_for('module5.reminders'))

    scheduled_datetime = datetime.strptime(f"{scheduled_date} {scheduled_time}", "%Y-%m-%d %H:%M")
    reminder = Reminder(
        user_id=str(current_user.id),
        message=f"[{reminder_type.upper()}] {message}",
        scheduled_time=scheduled_datetime
    )
    reminder.save()
    flash('Reminder created successfully')
    return redirect(url_for('module5.reminders'))

@module5_bp.route('/delete-reminder/<reminder_id>')
@login_required
def delete_reminder(reminder_id):
    reminder = Reminder.objects(id=reminder_id).first()
    if not reminder:
        flash('Reminder not found')
        return redirect(url_for('module5.reminders'))
    if reminder.user_id != str(current_user.id):
        flash('Access denied')
        return redirect(url_for('module5.reminders'))
    reminder.delete()
    flash('Reminder deleted')
    return redirect(url_for('module5.reminders'))

@module5_bp.route('/study-planner', methods=['GET', 'POST'])
@login_required
def study_planner():
    tomorrow = (date.today() + timedelta(days=1)).isoformat()
    plan_date = request.args.get('date', tomorrow)

    if request.method == 'POST':
        plan_date = request.form.get('plan_date', tomorrow)
        topics = request.form.getlist('topic')
        time_slots = request.form.getlist('time_slot')
        subjects = request.form.getlist('subject')
        notes = request.form.get('notes', '')

        items = [{'topic': t, 'time_slot': ts, 'subject': s, 'done': False}
                 for t, ts, s in zip(topics, time_slots, subjects) if t.strip()]

        plan = StudyPlan.objects(user_id=str(current_user.id), plan_date=plan_date).first()
        if plan:
            plan.topics = items
            plan.notes = notes
        else:
            plan = StudyPlan(user_id=str(current_user.id), plan_date=plan_date, topics=items, notes=notes)
        plan.save()
        flash('Study plan saved!')
        return redirect(url_for('module5.study_planner', date=plan_date))

    plan = StudyPlan.objects(user_id=str(current_user.id), plan_date=plan_date).first()
    return render_template('module5_reminders/frontend/study_planner.html',
                           plan=plan, plan_date=plan_date, tomorrow=tomorrow)

@module5_bp.route('/study-planner/toggle/<plan_id>/<int:index>')
@login_required
def toggle_topic(plan_id, index):
    plan = StudyPlan.objects(id=plan_id).first()
    if plan and plan.user_id == str(current_user.id):
        plan.topics[index]['done'] = not plan.topics[index].get('done', False)
        plan.save()
    return redirect(request.referrer or url_for('module5.study_planner'))
