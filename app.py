from flask import Flask, jsonify, request

app = Flask(__name__)

tasks = [
    {"id": 1, "title": "Buy groceries", "done": False},
    {"id": 2, "title": "Walk the dog", "done": True},
]


def _wants_html() -> bool:
    """Return True when the client explicitly prefers HTML over JSON."""
    accepts_html = request.accept_mimetypes.accept_html
    accepts_json = request.accept_mimetypes.accept_json
    html_quality = request.accept_mimetypes["text/html"]
    json_quality = request.accept_mimetypes["application/json"]
    return accepts_html and (not accepts_json or html_quality >= json_quality)


@app.route("/")
def index():
    payload = {"message": "Task Tracker API", "version": "1.0.0"}

    if _wants_html():
        return """<!doctype html>
<html lang=\"en\">
<head>
  <meta charset=\"utf-8\">
  <meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">
  <title>Task Tracker API</title>
  <style>
    :root {
      --bg-start: #f9fafb;
      --bg-end: #e9eff5;
      --text: #0f172a;
      --muted: #475569;
      --card: #ffffff;
      --border: #dbe2ea;
      --accent: #1d4ed8;
      --accent-soft: #dbeafe;
    }

    * {
      box-sizing: border-box;
    }

    body {
      margin: 0;
      min-height: 100vh;
      font-family: "Avenir Next", "Segoe UI", sans-serif;
      color: var(--text);
      background: linear-gradient(160deg, var(--bg-start), var(--bg-end));
      display: grid;
      place-items: center;
      padding: 1.5rem;
    }

    main {
      width: min(560px, 100%);
      background: rgba(255, 255, 255, 0.85);
      border: 1px solid var(--border);
      border-radius: 16px;
      box-shadow: 0 16px 40px rgba(15, 23, 42, 0.08);
      padding: 2rem;
      backdrop-filter: blur(4px);
    }

    h1 {
      margin: 0;
      font-size: clamp(1.5rem, 3vw, 2rem);
      letter-spacing: -0.02em;
    }

    p {
      margin: 0.75rem 0 0;
      color: var(--muted);
      line-height: 1.6;
    }

    .tag {
      display: inline-block;
      margin-top: 1rem;
      padding: 0.25rem 0.65rem;
      font-size: 0.9rem;
      border-radius: 999px;
      background: var(--accent-soft);
      color: var(--accent);
      font-weight: 600;
    }

    nav {
      margin-top: 1.5rem;
      display: flex;
      flex-wrap: wrap;
      gap: 0.75rem;
    }

    a {
      text-decoration: none;
      color: var(--accent);
      background: #fff;
      border: 1px solid var(--border);
      border-radius: 10px;
      padding: 0.45rem 0.75rem;
      font-weight: 600;
      transition: transform 120ms ease, box-shadow 120ms ease;
    }

    a:hover {
      transform: translateY(-1px);
      box-shadow: 0 8px 18px rgba(29, 78, 216, 0.15);
    }
  </style>
</head>
<body>
  <main>
    <h1>Task Tracker API</h1>
    <p>A simple API for managing lightweight task lists. Use the links below to inspect endpoints.</p>
    <span class=\"tag\">v1.0.0</span>
    <nav>
      <a href=\"/tasks\">View Tasks</a>
      <a href=\"/about\">About</a>
      <a href=\"/health\">Health Check</a>
    </nav>
  </main>
</body>
</html>"""

    return jsonify(payload)


@app.route("/about")
def about():
    return """<!doctype html>
<html lang=\"en\">
<head>
  <meta charset=\"utf-8\">
  <meta name=\"viewport\" content=\"width=device-width, initial-scale=1\">
  <title>About - Task Tracker API</title>
  <style>
    body {
      margin: 0;
      min-height: 100vh;
      font-family: "Avenir Next", "Segoe UI", sans-serif;
      color: #0f172a;
      background: linear-gradient(160deg, #f9fafb, #e9eff5);
      display: grid;
      place-items: center;
      padding: 1.5rem;
    }
    main {
      width: min(560px, 100%);
      background: rgba(255, 255, 255, 0.85);
      border: 1px solid #dbe2ea;
      border-radius: 16px;
      box-shadow: 0 16px 40px rgba(15, 23, 42, 0.08);
      padding: 2rem;
    }
    h1 { margin: 0; font-size: clamp(1.5rem, 3vw, 2rem); }
    p { color: #475569; line-height: 1.6; }
    a {
      text-decoration: none;
      color: #1d4ed8;
      background: #fff;
      border: 1px solid #dbe2ea;
      border-radius: 10px;
      padding: 0.45rem 0.75rem;
      font-weight: 600;
      display: inline-block;
      margin-top: 1rem;
    }
  </style>
</head>
<body>
  <main>
    <h1>About Task Tracker</h1>
    <p>This is a tiny Flask service that exposes a JSON API for managing tasks. It was deployed to a DigitalOcean Droplet using Docker Compose.</p>
    <a href=\"/\">&larr; Back home</a>
  </main>
</body>
</html>"""


@app.route("/tasks", methods=["GET"])
def get_tasks():
    return jsonify(tasks)


@app.route("/tasks", methods=["POST"])
def create_task():
    data = request.get_json()
    if not data or "title" not in data:
        return jsonify({"error": "title is required"}), 400
    task = {
        "id": len(tasks) + 1,
        "title": data["title"],
        "done": False,
    }
    tasks.append(task)
    return jsonify(task), 201


@app.route("/tasks/<int:task_id>", methods=["PATCH"])
def update_task(task_id):
    task = next((t for t in tasks if t["id"] == task_id), None)
    if task is None:
        return jsonify({"error": "task not found"}), 404
    data = request.get_json()
    task["done"] = data.get("done", task["done"])
    task["title"] = data.get("title", task["title"])
    return jsonify(task)


@app.route("/health")
def health():
    return jsonify({"status": "ok"})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)
