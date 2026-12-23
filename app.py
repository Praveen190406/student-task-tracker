
from flask import Flask, request, redirect
from html import escape

app = Flask(__name__)

tasks = []
next_id = 1

@app.route("/", methods=["GET", "POST"])
def home():
    global next_id

    if request.method == "POST":
        action = request.form.get("action")

        if action == "add":
            task = request.form.get("task", "").strip()

            if task:
                tasks.append({
                    "id": next_id,
                    "name": task,
                    "completed": False
                })
                next_id += 1

        elif action == "complete":
            task_id = int(request.form.get("task_id"))

            for task in tasks:
                if task["id"] == task_id:
                    task["completed"] = True

        elif action == "delete":
            task_id = int(request.form.get("task_id"))

            tasks[:] = [
                task for task in tasks
                if task["id"] != task_id
            ]

        return redirect("/")

    items = ""

    for task in tasks:
        name = escape(task["name"])

        if task["completed"]:
            status = "Completed"
            task_style = "text-decoration:line-through;color:gray;"
            button = ""
        else:
            status = "Pending"
            task_style = ""
            button = f"""
            <form method="post">
                <input type="hidden" name="action" value="complete">
                <input type="hidden" name="task_id" value="{task['id']}">
                <button class="complete">Complete</button>
            </form>
            """

        items += f"""
        <li>
            <span style="{task_style}">{name} - {status}</span>
            {button}
            <form method="post">
                <input type="hidden" name="action" value="delete">
                <input type="hidden" name="task_id" value="{task['id']}">
                <button class="delete">Delete</button>
            </form>
        </li>
        """

    return f"""
    <html>
    <head>
        <title>Student Task Tracker</title>
        <style>
            body {{
                font-family: Arial;
                background: #F0FDF4;
                margin: 40px;
            }}

            .container {{
                background: white;
                max-width: 500px;
                margin: auto;
                padding: 25px;
                border-radius: 10px;
            }}

            h1 {{ color: #166534; }}

            input {{
                padding: 10px;
                border: 1px solid #ccc;
                border-radius: 5px;
            }}

            button {{
                padding: 10px;
                color: white;
                border: none;
                border-radius: 5px;
                cursor: pointer;
            }}

            .add {{ background: #16A34A; }}
            .complete {{ background: #16A34A; }}
            .delete {{ background: #DC2626; }}

            li {{
                background: #DCFCE7;
                padding: 12px;
                margin: 8px 0;
                border-radius: 5px;
                display: flex;
                align-items: center;
                gap: 8px;
                flex-wrap: wrap;
            }}

            li span {{ flex: 1; }}
            form {{ display: inline; }}
        </style>
    </head>

    <body>
        <div class="container">
            <h1>Student Task Tracker</h1>
            <p>Manage your daily tasks</p>

            <form method="post">
                <input type="hidden" name="action" value="add">
                <input name="task" placeholder="Enter a task" required>
                <button class="add">Add Task</button>
            </form>

            <h2>My Tasks</h2>
            <ul>{items}</ul>
        </div>
    </body>
    </html>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
