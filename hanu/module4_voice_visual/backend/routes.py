from flask import Blueprint, render_template, redirect, url_for, flash, jsonify, request, Response
from flask_login import login_required, current_user
from shared.database.models import Topic
from deep_translator import GoogleTranslator
import edge_tts
import asyncio
import io

module4_bp = Blueprint('module4', __name__)

VOICES = {
    'hi': 'hi-IN-SwaraNeural',
    'te': 'te-IN-ShrutiNeural',
    'en': 'en-US-JennyNeural'
}

@module4_bp.route('/text-to-speech/<topic_id>')
@login_required
def text_to_speech(topic_id):
    topic = Topic.objects(id=topic_id).first()
    if not topic:
        flash('Topic not found')
        return redirect(url_for('module1.dashboard'))
    if topic.user_id != str(current_user.id):
        flash('Access denied')
        return redirect(url_for('module1.dashboard'))
    return render_template('module4_voice_visual/frontend/audio_player.html', topic=topic)

@module4_bp.route('/api/synthesize/<topic_id>')
@login_required
def synthesize_speech(topic_id):
    topic = Topic.objects(id=topic_id).first()
    if not topic:
        return jsonify({'error': 'Topic not found'}), 404
    if topic.user_id != str(current_user.id):
        return jsonify({'error': 'Access denied'}), 403
    return jsonify({'text': topic.explanation, 'topic': topic.topic_name})

@module4_bp.route('/api/tts')
@login_required
def google_tts():
    text = request.args.get('text', '').strip()
    lang = request.args.get('lang', 'en')
    if not text:
        return jsonify({'error': 'No text provided'}), 400

    try:
        text = text[:3000]
        if lang != 'en':
            text = GoogleTranslator(source='en', target=lang).translate(text)

        voice = VOICES.get(lang, VOICES['en'])

        async def generate():
            mp3_fp = io.BytesIO()
            communicate = edge_tts.Communicate(text, voice)
            async for chunk in communicate.stream():
                if chunk['type'] == 'audio':
                    mp3_fp.write(chunk['data'])
            mp3_fp.seek(0)
            return mp3_fp.read()

        audio_data = asyncio.run(generate())
        return Response(audio_data, mimetype='audio/mpeg')
    except Exception as e:
        print(f'TTS Error: {e}')
        return jsonify({'error': str(e)}), 500
