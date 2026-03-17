from flask import Blueprint, render_template, redirect, url_for, request, flash
from flask_login import login_required, current_user
from shared.database.models import Topic
from shared.utils.openai_client import generate_explanation as get_ai_explanation, generate_summary, generate_related_topics, generate_quiz, generate_flashcards

module3_bp = Blueprint('module3', __name__)

@module3_bp.route('/generate-explanation', methods=['POST'])
@login_required
def generate_explanation():
    topic_name = request.form.get('topic')
    if not topic_name:
        flash('Please enter a topic')
        return redirect(url_for('module1.dashboard'))

    explanation_lang = request.form.get('explanation_lang', 'en')
    explanation = get_ai_explanation(topic_name, current_user.academic_level, explanation_lang)
    summary = generate_summary(topic_name, explanation)
    related = generate_related_topics(topic_name, current_user.academic_level)

    topic = Topic(
        user_id=str(current_user.id),
        topic_name=topic_name,
        explanation=explanation,
        summary=str(summary),
        related_topics=related,
        academic_level=current_user.academic_level
    )
    topic.save()

    # Increment daily activity
    from shared.database.models import DailyActivity
    from datetime import date
    today_str = date.today().isoformat()
    uid = str(current_user.id)
    activity = DailyActivity.objects(user_id=uid, date=today_str).first()
    if activity:
        activity.update(inc__topics_count=1)
    else:
        DailyActivity(user_id=uid, date=today_str, visits=0, topics_count=1).save()

    return render_template('module3_ai_processing/frontend/explanation.html',
                         topic=topic, summary=summary, related_topics=related)

@module3_bp.route('/explanation/<topic_id>')
@login_required
def view_explanation(topic_id):
    topic = Topic.objects(id=topic_id).first()
    if not topic:
        flash('Topic not found')
        return redirect(url_for('module1.dashboard'))
    if topic.user_id != str(current_user.id):
        flash('Access denied')
        return redirect(url_for('module1.dashboard'))
    import ast
    try:
        summary = ast.literal_eval(topic.summary) if topic.summary else []
    except:
        summary = []
    return render_template('module3_ai_processing/frontend/explanation.html',
                         topic=topic, summary=summary, related_topics=topic.related_topics or [])

@module3_bp.route('/quiz/<topic_id>')
@login_required
def quiz(topic_id):
    topic = Topic.objects(id=topic_id).first()
    if not topic:
        flash('Topic not found')
        return redirect(url_for('module1.dashboard'))
    if topic.user_id != str(current_user.id):
        flash('Access denied')
        return redirect(url_for('module1.dashboard'))
    questions = generate_quiz(topic.topic_name, topic.explanation, topic.academic_level)
    return render_template('module3_ai_processing/frontend/quiz.html', topic=topic, questions=questions)

@module3_bp.route('/flashcards/<topic_id>')
@login_required
def flashcards(topic_id):
    topic = Topic.objects(id=topic_id).first()
    if not topic:
        flash('Topic not found')
        return redirect(url_for('module1.dashboard'))
    if topic.user_id != str(current_user.id):
        flash('Access denied')
        return redirect(url_for('module1.dashboard'))
    cards = generate_flashcards(topic.topic_name, topic.explanation, topic.academic_level)
    return render_template('module3_ai_processing/frontend/flashcards.html', topic=topic, cards=cards)
