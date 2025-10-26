# 🧮 De Tafels - Multiplication Practice App

A simple, child-friendly Flask web application for practicing multiplication tables (1-10). Designed for 10-year-olds to learn and master their "tafels" (Dutch for multiplication tables) in an engaging way.

## ✨ Features

- **Random Questions**: Practice with randomly generated multiplication questions from tables 1-10
- **Customizable Rounds**: Choose between 5, 10, 15, 20, or 30 questions per session
- **Time Tracking**: See how long it takes to complete each practice session
- **Instant Feedback**: Get immediate results with score and time
- **Task Wheel**: For imperfect scores, receive a fun "rad" (wheel) of tasks in JSON format
- **Motivational Rewards**: Celebrate perfect scores with encouraging messages
- **Session-Based**: No database required - uses Flask sessions for state management
- **Child-Friendly UI**: Colorful, modern, and easy-to-use interface

## 📋 Requirements

- Python 3.7+
- Flask 3.0.0
- Gunicorn (for production deployment)

## 🚀 Installation & Deployment

### Local Development

1. **Clone or download this repository**

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

   Or install Flask directly:
   ```bash
   pip install Flask==3.0.0
   ```

### Railway Deployment (Production)

Deploy to Railway with GitHub:

1. **Push to GitHub**:
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git branch -M main
   git remote add origin https://github.com/yourname/detafels.git
   git push -u origin main
   ```

2. **Deploy on Railway**:
   - Go to [railway.app](https://railway.app)
   - Log in with GitHub
   - Click **New Project** → **Deploy from GitHub**
   - Select your repository
   - Railway will automatically install dependencies and build your app
   - You'll get a public URL like `https://your-app.up.railway.app`

3. **Optional - Environment Variables**:
   - Go to your Railway project → **Settings** → **Variables**
   - Add a `SECRET_KEY` variable (generate one with Python: `python -c "import secrets; print(secrets.token_hex(16))"`)

The app is ready for deployment with `Procfile` and `requirements.txt` included!

## 🎮 Usage

1. **Start the Flask application**:
   ```bash
   python app.py
   ```

2. **Open your browser** and navigate to:
   ```
   http://localhost:5000
   ```

3. **Start practicing**:
   - Select how many questions you want to practice
   - Click "Start Oefenen!" to begin
   - Answer each multiplication question
   - View your results and feedback at the end

## 📁 Project Structure

```
detafels/
├── app.py                  # Main Flask application
├── requirements.txt        # Python dependencies
├── templates/
│   ├── index.html         # Homepage - question selection
│   ├── practice.html      # Practice page - questions
│   └── result.html        # Results page - score and feedback
├── static/
│   └── style.css          # Styling
├── README.md              # This file
├── roadmap.md             # Development roadmap
└── briefing.md            # Original project briefing
```

## 🎯 How It Works

### Routes

- **`/` (Homepage)**: Select the number of questions and start a new practice session
- **`/practice` (Practice Page)**: Answer multiplication questions one by one
- **`/result` (Results Page)**: View your score, time, and feedback
- **`/restart`**: Clear session and start over

### Session Management

The app uses Flask's session storage to track:
- Generated questions and correct answers
- User's submitted answers
- Current question index
- Start time for timing
- Session configuration

### Scoring System

- **Perfect Score (100%)**: Receive a motivational celebration message 🏆
- **Imperfect Score**: Get a JSON "rad" (wheel) with fun tasks and retry suggestions

Example Task Wheel:
```json
{
  "rad": [
    "Probeer 3 gemiste vragen opnieuw",
    "Spring 10 keer zo hoog je kan!",
    "Teken een grote smiley",
    "Doe 5 jumping jacks"
  ]
}
```

## 🎨 Features Highlights

### Child-Friendly Design
- Large, readable text and buttons
- Colorful gradient backgrounds
- Emoji integration for engagement
- Progress indicators
- Responsive design for tablets and phones

### Educational Features
- Covers all multiplication tables from 1 to 10
- Randomized questions to prevent memorization of order
- No duplicate questions in a single session
- Shows missed questions for review
- Encourages retry with fun activities

## 🛠️ Customization

### Modify Table Range
In `app.py`, the `index()` function sets the table range:
```python
tables = list(range(1, 11))  # Default: tables 1-10
```

You can modify this to focus on specific tables or extend the range.

### Add More Task Options
In `app.py`, edit the `generate_task_wheel()` function to add more fun tasks:
```python
fun_tasks = [
    "Jump 10 times",
    "Draw a smiley face",
    # Add your custom tasks here
]
```

### Adjust Styling
Modify `static/style.css` to change colors, fonts, or layout to match your preferences.

## 🧪 Testing

To test the application:

1. **Basic Flow**:
   - Select different question counts
   - Answer questions correctly and incorrectly
   - Verify score calculation
   - Check time tracking

2. **Edge Cases**:
   - Try accessing `/practice` without starting a session
   - Use browser back/forward buttons
   - Test with various answer types (numbers, text, empty)

3. **Visual Testing**:
   - Test on different screen sizes
   - Verify responsive design
   - Check emoji and special character rendering

## 🤝 Contributing

This is a simple educational project. Feel free to:
- Add more features (sound effects, animations, etc.)
- Improve the UI/UX
- Add support for other mathematical operations
- Create difficulty levels

## 📝 License

Free to use for educational purposes.

## 👨‍💻 Development

Built with:
- Python & Flask
- HTML5 & CSS3
- Vanilla JavaScript (minimal)
- Session-based state management

No external database or complex dependencies required - keeping it simple and easy to deploy!

---

**Veel succes met oefenen! (Good luck practicing!)** 🚀

