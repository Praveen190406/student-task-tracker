
from flask import Flask, request, redirect

app = Flask(__name__)
tasks = []

@app.route("/", methods=["GET", "POST"])
def home():

    if request.method == "POST":
        task = request.form.get("task", "").strip()

        if task:
            tasks.append(task)

        return redirect("/")

    items = "".join(f"<li>{task}</li>" for task in tasks)

    return f"""
    <html>
    <head>
        <title>Student Task Tracker</title>
        <style>
            body {{
                font-family: Arial;
                background-color: #F0FDF4;
                margin: 40px;
            }}

            .container {{
                background: white;
                max-width: 500px;
                margin: auto;
                padding: 25px;
                border-radius: 10px;
            }}

            h1 {{
                color: #166534;
            }}

            input {{
                padding: 10px;
                width: 65%;
                border: 1px solid #ccc;
                border-radius: 5px;
            }}

            button {{
                padding: 10px;
                background: #16A34A;
                color: white;
                border: none;
                border-radius: 5px;
                cursor: pointer;
            }}

            li {{
                background: #DCFCE7;
                padding: 12px;
                margin: 8px 0;
                border-radius: 5px;
            }}
        </style>
    </head>

    <body>
        <div class="container">
            <h1>Student Task Tracker</h1>
            <p>Manage your daily tasks</p>

            <form method="post">
                <input name="task" placeholder="Enter a task" required>
                <button type="submit">Add Task</button>
            </form>

            <h2>My Tasks</h2>
            <ul>{items}</ul>
        </div>
    </body>
    </html>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
