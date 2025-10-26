briefing.md 
Here is a compact and practical briefing for building a "tafels" (multiplication tables) practice Flask app, designed for easy development and review—especially suited for a developer using Cursor or similar IDEs.

***

### Flask App Briefing: Multiplication Practice ("Tafels")

#### Overview

Build a simple Python Flask web application to help a 10-year-old practice multiplication ("tafels") for numbers 1 through 10. The app should support flexible question counts, track the user's score and time spent, and provide feedback and tasks (in JSON) if the score is not perfect.

***

#### Features & Requirements

- **Multiplication Practice:**  
  Prompt random questions between selected table numbers (1–10).  
  Example: “2 × 8 = ?” requires the answer “16” in a form field.

- **Customizable Rounds:**  
  User selects the number of questions before starting.

- **Timing:**  
  Track time per practice session (use server-side timing).

- **Result & Feedback:**  
  At the end of the round or time limit, display:
  - Final score (number correct/total)
  - Time taken
  - If not 100% correct: show a JSON object with a “rad” (circle) of tasks for retry or fun assignments
  - If perfect: display a motivational reward message

- **No Persistent Database:**  
  Use Flask’s `session` storage for per-user tracking across requests—do not use an external database.

- **Minimal Dependencies:**  
  Only require Flask; avoid front-end frameworks unless necessary.

***

#### Structure

1. **Homepage**  
   - Select number of questions (and optionally which tables, default 1–10).
   - “Start” button initiates the session.

2. **Practice Page**  
   - Present questions one at a time.
   - Form field for answers.
   - Button to submit answers.
   - Track correct/incorrect submissions.

3. **Result Page**  
   - Show score, time, and relevant feedback.
   - JSON “rad” of next steps or tasks if the user did not score 100%.
   - Motivational reward if perfect score.

***

#### Technical Hints

- **Routing:**  
  `/` (home) → `/practice` → `/result`

- **State Management:**  
  Use `session` for:
  - List of questions and user answers
  - Start/end time tracking
  - Current score

- **Timing:**  
  Record Unix timestamp at session start; calculate elapsed seconds at completion.

- **Task Wheel JSON Example:**  
  ```json
  {
    "rad": [
      "Jump 10 times",
      "Draw a smiley face",
      "Try two missed questions again"
    ]
  }
  ```

- **Reward Example:**  
  “Congratulations! You mastered all tafels! 🏆”

***

#### Files/Folders Example

- `app.py`
- `templates/`
  - `index.html`
  - `practice.html`
  - `result.html`
- (Optional) `static/` for simple CSS

***

Please keep logic as simple as possible—single `app.py` file preferred—using clear comments and minimal third-party code. All per-user state should be session-based; no external storage necessary.