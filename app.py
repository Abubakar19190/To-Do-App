from flask import Flask, render_template, request, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app = Flask(__name__)
app.secret_key = "your_secret_key_here"  # Needed for flash messages
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///tasks.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# ---------------- Database Model ----------------
class Task(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    name = db.Column(db.String(100))
    deadline = db.Column(db.DateTime, nullable=True)
    completed = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

# ---------------- Utility Function ----------------
def check_deadlines(tasks):
    overdue = []
    now = datetime.now()
    for task in tasks:
        if task.deadline and not task.completed and task.deadline < now:
            overdue.append(task)
    return overdue

# ---------------- Routes ----------------
@app.route('/', methods=['GET'])
def index():
    tasks = Task.query.order_by(Task.created_at.desc()).all()
    overdue = check_deadlines(tasks)
    return render_template(
        "diary.html",  # Make sure this file is inside /templates/
        tasks=tasks,
        overdue_count=len(overdue),
        current_time=datetime.now()
    )

@app.route("/add", methods=["POST"])
def add_task():
    title = request.form.get("title")
    name = request.form.get("name")
    deadline_str = request.form.get("deadline")

    if not title:
        flash("Task title is required!", "error")
        return redirect(url_for("index"))

    if deadline_str:
        try:
            deadline = datetime.strptime(deadline_str, '%Y-%m-%dT%H:%M')
        except ValueError:
            flash("Invalid deadline format!", "error")
            return redirect(url_for("index"))
    else:
        deadline = None

    new_task = Task(
        title=title,
        name=name,
        deadline=deadline,
        completed=False
    )

    db.session.add(new_task)
    db.session.commit()
    return redirect(url_for("index"))

# ✅ Mark task complete (POST request only)
@app.route('/complete/<int:task_id>', methods=["POST"])
def mark_complete(task_id):
    task = Task.query.get_or_404(task_id)
    task.completed = True
    db.session.commit()
    return redirect(url_for('index'))

# ✅ Delete task (POST request only)
@app.route('/delete/<int:task_id>', methods=["POST"])
def delete_task(task_id):
    task = Task.query.get_or_404(task_id)
    db.session.delete(task)
    db.session.commit()
    return redirect(url_for('index'))

# ---------------- Run the App ----------------
if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)
