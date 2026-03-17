import os
import json
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

def _get_client():
    return Groq(api_key=os.getenv('GROQ_API_KEY'))

def _call_groq(prompt):
    client = _get_client()
    model = os.getenv('GROQ_MODEL', 'llama-3.3-70b-versatile')
    response = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content.strip()

def get_prompt_for_level(topic, academic_level, lang='en'):
    lang_instruction = {
        'hi': 'Respond entirely in Hindi language.',
        'te': 'Respond entirely in Telugu language.',
        'en': ''
    }.get(lang, '')
    level_prompts = {
        'elementary': f'Explain {topic} in very simple terms for an elementary school student. Use easy words and fun examples. {lang_instruction}',
        'middle_school': f'Explain {topic} for a middle school student. Use clear language and relatable examples. {lang_instruction}',
        'high_school': f'Explain {topic} for a high school student. Include key concepts and some technical details. {lang_instruction}',
        'undergraduate': f'Explain {topic} for an undergraduate student. Include detailed concepts, theories, and applications. {lang_instruction}',
        'graduate': f'Explain {topic} at a graduate level. Include advanced concepts, research perspectives, and critical analysis. {lang_instruction}'
    }
    return level_prompts.get(academic_level, level_prompts['high_school'])

def generate_explanation(topic, academic_level, lang='en'):
    try:
        prompt = get_prompt_for_level(topic, academic_level, lang)
        return _call_groq(prompt)
    except Exception as e:
        error_message = str(e)
        if 'quota' in error_message.lower() or 'rate_limit' in error_message.lower():
            return "<p><strong>Error:</strong> Groq API rate limit exceeded. Please wait and try again.</p>"
        elif 'invalid' in error_message.lower() or 'auth' in error_message.lower():
            return "<p><strong>Error:</strong> Invalid Groq API key.</p>"
        else:
            return f"<p><strong>Error:</strong> {error_message}</p>"

def generate_summary(topic, explanation):
    try:
        prompt = f"""From this explanation of '{topic}', extract exactly 3 key takeaways.
Return ONLY a JSON array of 3 strings, no markdown, no extra text.
Example: ["Point 1", "Point 2", "Point 3"]

Explanation: {explanation[:2000]}"""
        result = _call_groq(prompt)
        result = result.strip().strip('`').replace('json', '').strip()
        return json.loads(result)
    except:
        return [f"{topic} is an important concept.", "Understanding this helps in advanced studies.", "Practice and application are key to mastery."]

def generate_related_topics(topic, academic_level):
    try:
        prompt = f"""List exactly 5 topics related to '{topic}' suitable for {academic_level} level.
Return ONLY a JSON array of 5 short topic names, no markdown, no extra text.
Example: ["Topic 1", "Topic 2", "Topic 3", "Topic 4", "Topic 5"]"""
        result = _call_groq(prompt)
        result = result.strip().strip('`').replace('json', '').strip()
        return json.loads(result)
    except:
        return ["Introduction to " + topic, "Advanced " + topic, "History of " + topic, topic + " Applications", topic + " Examples"]

def generate_flashcards(topic, explanation, academic_level):
    try:
        prompt = f"""Create exactly 6 flashcards about '{topic}' for {academic_level} level.
Return ONLY a JSON array, no markdown:
[
  {{"front": "Question or term", "back": "Answer or definition"}},
  ...
]
Explanation: {explanation[:2000]}"""
        result = _call_groq(prompt)
        result = result.strip().strip('`').replace('json', '').strip()
        return json.loads(result)
    except:
        return []

def generate_quiz(topic, explanation, academic_level):
    try:
        prompt = f"""Create exactly 5 multiple choice questions about '{topic}' for {academic_level} level based on this explanation.
Return ONLY a JSON array with this exact format, no markdown:
[
  {{"question": "Q?", "options": ["A", "B", "C", "D"], "answer": 0}},
  ...
]
The 'answer' field is the index (0-3) of the correct option.

Explanation: {explanation[:2000]}"""
        result = _call_groq(prompt)
        result = result.strip().strip('`').replace('json', '').strip()
        return json.loads(result)
    except:
        return []
