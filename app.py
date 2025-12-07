from flask import Flask, render_template, request, redirect, session, url_for

app = Flask(__name__)
app.secret_key = "your_secret_key"  # needed for session

# Store users in a dict: username -> password
users = {}
# Store tasks per user: username -> list of tasks
tasks = {}

@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")
        if username in users and users[username] == password:
            session["username"] = username
            return redirect("/todo")
        else:
            error = "Invalid username or password"
            return render_template("login.html", error=error)
    return render_template("login.html")


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")
        if username in users:
            error = "Username already exists"
            return render_template("register.html", error=error)
        users[username] = password
        tasks[username] = []
        return redirect("/")
    return render_template("register.html")


@app.route("/todo", methods=["GET", "POST"])
def todo():
    if "username" not in session:
        return redirect("/")
    user = session["username"]
    if request.method == "POST":
        task_text = request.form.get("task")
        if task_text:
            tasks[user].append({"text": task_text, "done": False})
    return render_template("todo.html", tasks=tasks[user], username=user)


@app.route("/complete/<int:index>")
def complete(index):
    user = session.get("username")
    if user and 0 <= index < len(tasks[user]):
        tasks[user][index]["done"] = True
    return redirect("/todo")


@app.route("/delete/<int:index>")
def delete(index):
    user = session.get("username")
    if user and 0 <= index < len(tasks[user]):
        tasks[user].pop(index)
    return redirect("/todo")


@app.route("/logout")
def logout():
    session.pop("username", None)
    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)
