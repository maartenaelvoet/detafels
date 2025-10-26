"""
De Tafels - Multiplication Practice Flask App
A simple web application for practicing multiplication tables (1-10)
"""

from flask import Flask, render_template, request, session, redirect, url_for
import random
import time
import secrets
import os

app = Flask(__name__)

# ============================================================================
# SECURITY CONFIGURATION
# ============================================================================

# Use environment variable for secret key in production, generate random for local dev
app.secret_key = os.environ.get('SECRET_KEY', secrets.token_hex(16))

# Production security settings
# Disable debug mode in production
app.config['DEBUG'] = os.environ.get('FLASK_ENV') != 'production'

# Secure cookie settings
app.config.update(
    SESSION_COOKIE_HTTPONLY=True,
    SESSION_COOKIE_SECURE=os.environ.get('FLASK_ENV') == 'production',  # HTTPS only in production
    SESSION_COOKIE_SAMESITE='Lax',
)

# Enable CSRF protection (will be initialized after routes are defined)
try:
    from flask_seasurf import SeaSurf
    csrf = SeaSurf(app)
except ImportError:
    # Fallback if flask-seasurf not installed
    csrf = None

# Enable HTTPS enforcement and security headers
try:
    from flask_talisman import Talisman
    
    # Content Security Policy for XSS protection
    csp = {
        'default-src': "'self'",
        'script-src': "'self' 'unsafe-inline'",  # unsafe-inline needed for inline scripts
        'style-src': "'self' 'unsafe-inline'",   # unsafe-inline needed for inline styles
        'img-src': "'self' data:",
        'font-src': "'self'",
    }
    
    talisman = Talisman(
        app,
        force_https=os.environ.get('FLASK_ENV') == 'production',  # Only enforce HTTPS in production
        content_security_policy=csp,
        strict_transport_security=True,
        strict_transport_security_max_age=31536000,
        content_security_policy_nonce_in=['script-src', 'style-src'],
    )
except ImportError:
    # Fallback if flask-talisman not installed
    talisman = None


# ============================================================================
# HELPER FUNCTIONS
# ============================================================================

def generate_questions(num_questions, tables=None):
    """
    Generate random multiplication questions.
    
    Args:
        num_questions: Number of questions to generate
        tables: List of table numbers to include (default: 1-10)
    
    Returns:
        List of question dictionaries with 'question' and 'answer' keys
    """
    if tables is None:
        tables = list(range(1, 11))  # Default: tables 1-10
    
    questions = []
    seen = set()  # Avoid duplicate questions
    
    while len(questions) < num_questions:
        num1 = random.choice(tables)
        num2 = random.choice(tables)
        
        # Ensure no duplicates (consider 2×3 same as 3×2)
        question_key = tuple(sorted([num1, num2]))
        if question_key in seen and len(seen) < len(tables) * len(tables):
            continue
        
        seen.add(question_key)
        questions.append({
            'question': f"{num1} × {num2}",
            'answer': num1 * num2
        })
    
    return questions


def generate_task_wheel(missed_questions):
    """
    Generate a JSON "rad" (wheel) of tasks for students who didn't score 100%.
    
    Args:
        missed_questions: List of questions that were answered incorrectly
    
    Returns:
        Dictionary with "rad" key containing list of tasks
    """
    fun_tasks = [
        "Spring 10 keer zo hoog je kan!",
        "Teken een grote smiley",
        "Doe 5 jumping jacks",
        "Zing een liedje",
        "Maak een grappig gezicht",
        "Tel tot 20 en terug",
        "Dans voor 30 seconden"
    ]
    
    tasks = []
    
    # Add a retry task for missed questions
    if missed_questions:
        retry_count = min(3, len(missed_questions))
        tasks.append(f"Probeer {retry_count} gemiste vragen opnieuw")
    
    # Add random fun tasks
    num_fun_tasks = min(3, len(fun_tasks))
    tasks.extend(random.sample(fun_tasks, num_fun_tasks))
    
    return {"rad": tasks}


def generate_reward_wheel():
    """
    Generate a JSON "rad" (wheel) of rewards for students who scored 100%.
    
    Returns:
        Dictionary with "rad" key containing list of rewards
    """
    rewards = [
        "Je krijgt een high-five! ✋",
        "We bestellen iets bij Joost Arijs! 🍕",
        "Je mag een dansje doen! 💃",
        "Je mag 5 min YouTube kijken! 📺",
        "Je mag een spelletje spelen! 🎮",
        "Iets kiezen in de AH! 🛒",
        "Iets kiezen in de Action! 🎨",
        "Een chocolaatje! 🍫"
    ]
    
    return {"rad": rewards}


def calculate_score(questions, user_answers):
    """
    Calculate the user's score.
    
    Args:
        questions: List of question dictionaries
        user_answers: List of user's answers
    
    Returns:
        Tuple of (correct_count, total_count, missed_questions)
    """
    correct = 0
    missed = []
    
    for i, question in enumerate(questions):
        if i < len(user_answers):
            try:
                user_answer = int(user_answers[i])
                if user_answer == question['answer']:
                    correct += 1
                else:
                    missed.append(question)
            except (ValueError, TypeError):
                missed.append(question)
    
    return correct, len(questions), missed


# ============================================================================
# ROUTES
# ============================================================================

@app.route('/', methods=['GET', 'POST'])
def index():
    """Homepage - select number of questions and start practice."""
    if request.method == 'POST':
        # Get user selections
        num_questions = int(request.form.get('num_questions', 10))
        
        # Optional: get selected tables (default to 1-10)
        # For simplicity, using all tables 1-10
        tables = list(range(1, 11))
        
        # Generate questions
        questions = generate_questions(num_questions, tables)
        
        # Initialize session
        session['questions'] = questions
        session['user_answers'] = []
        session['current_index'] = 0
        session['start_time'] = time.time()
        session['num_questions'] = num_questions
        
        return redirect(url_for('practice'))
    
    return render_template('index.html')


@app.route('/practice', methods=['GET', 'POST'])
def practice():
    """Practice page - display questions and handle answers."""
    # Check if session is initialized
    if 'questions' not in session:
        return redirect(url_for('index'))
    
    if request.method == 'POST':
        # Store user's answer
        answer = request.form.get('answer', '')
        session['user_answers'].append(answer)
        session['current_index'] += 1
        session.modified = True
        
        # Check if we're done
        if session['current_index'] >= len(session['questions']):
            return redirect(url_for('result'))
        
        # Continue to next question
        return redirect(url_for('practice'))
    
    # GET request - show current question
    current_index = session['current_index']
    questions = session['questions']
    
    if current_index >= len(questions):
        return redirect(url_for('result'))
    
    current_question = questions[current_index]
    
    return render_template('practice.html',
                         question=current_question['question'],
                         current=current_index + 1,
                         total=len(questions))


@app.route('/result')
def result():
    """Result page - show score, time, and feedback."""
    # Check if session has data
    if 'questions' not in session or 'start_time' not in session:
        return redirect(url_for('index'))
    
    # Calculate results
    questions = session['questions']
    user_answers = session['user_answers']
    start_time = session['start_time']
    num_questions = session.get('num_questions', len(questions))
    
    correct, total, missed = calculate_score(questions, user_answers)
    elapsed_time = int(time.time() - start_time)
    
    # Format time nicely
    minutes = elapsed_time // 60
    seconds = elapsed_time % 60
    time_str = f"{minutes}m {seconds}s" if minutes > 0 else f"{seconds}s"
    
    # Calculate time limit based on number of questions
    # Ratio: 30 questions = 90 seconds, so 1 question = 3 seconds
    time_limit = num_questions * 3
    
    # Generate feedback
    is_perfect = (correct == total)
    within_time_limit = elapsed_time <= time_limit
    qualifies_for_reward = is_perfect and within_time_limit
    
    # Generate wheel based on performance
    if qualifies_for_reward:
        wheel_data = generate_reward_wheel()
    else:
        wheel_data = generate_task_wheel(missed)
    
    # Store wheel data in session for spinwheel page
    session['task_wheel'] = wheel_data
    
    # Format time limit for display
    time_limit_minutes = time_limit // 60
    time_limit_seconds = time_limit % 60
    time_limit_str = f"{time_limit_minutes}m {time_limit_seconds}s" if time_limit_minutes > 0 else f"{time_limit_seconds}s"
    
    return render_template('result.html',
                         correct=correct,
                         total=total,
                         time_str=time_str,
                         is_perfect=is_perfect,
                         within_time_limit=within_time_limit,
                         qualifies_for_reward=qualifies_for_reward,
                         time_limit_str=time_limit_str,
                         task_wheel=wheel_data,
                         missed=missed)


@app.route('/restart')
def restart():
    """Clear session and restart."""
    session.clear()
    return redirect(url_for('index'))


@app.route('/spinwheel')
def spinwheel():
    """Spin wheel page - interactive wheel for fun tasks or prizes."""
    # Check if there's a task wheel in the session (from a recent test)
    task_wheel = session.get('task_wheel', None)
    
    # If no task wheel in session, generate a default one
    if not task_wheel:
        task_wheel = {
            "rad": [
                "Spring 10 keer zo hoog je kan!",
                "Teken een grote smiley",
                "Doe 5 jumping jacks",
                "Zing een liedje",
                "Maak een grappig gezicht",
                "Tel tot 20 en terug",
                "Dans voor 30 seconden",
                "Geef iemand een high five"
            ]
        }
    
    return render_template('spinwheel.html', task_wheel=task_wheel)


@app.route('/statistics')
def statistics():
    """Statistics page - view all results and progress."""
    return render_template('statistics.html')


# ============================================================================
# MAIN
# ============================================================================

if __name__ == '__main__':
    # Respect FLASK_ENV environment variable for debug mode
    # In production, use FLASK_ENV=production to disable debug mode
    debug_mode = os.environ.get('FLASK_ENV') != 'production'
    app.run(debug=debug_mode, port=8000)

