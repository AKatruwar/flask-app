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


_STYLE = """
:root {
  --bg-start: #f9fafb; --bg-end: #e9eff5; --text: #0f172a;
  --muted: #475569; --card: #ffffff; --border: #dbe2ea;
  --accent: #1d4ed8; --accent-soft: #dbeafe;
}
* { box-sizing: border-box; }
body {
  margin: 0; min-height: 100vh;
  font-family: "Avenir Next", "Segoe UI", sans-serif;
  color: var(--text);
  background: linear-gradient(160deg, var(--bg-start), var(--bg-end));
  display: grid; place-items: center; padding: 1.5rem;
}
main {
  width: min(560px, 100%);
  background: rgba(255,255,255,0.85);
  border: 1px solid var(--border); border-radius: 16px;
  box-shadow: 0 16px 40px rgba(15,23,42,0.08);
  padd  padd  padd  padd  padd  padd  padd  padd  padd  padd  padd  pade: clamp(1.5rem,3vw,2rem); letter-spacing: -0.02em; }
p  { margin: 0.75rem 0 0; color: var(--muted); line-height: 1.6; }p  { margin: 0.75rem 0 0; color: var(--muted); line-headding: 0.25rem 0.65rem; font-size: 0.9rem; border-radius: 999px;
  background: var(--accent-soft); color: var(--accent); font-weight: 600;
}
nav { margin-top: 1.5rem; display: flex; flex-wrap: wrap; gap: 0.75rem; }
a {
  text-decoration: none; color: var(--accent); background: #fff;
  border: 1px solid var(--border); border-radius: 10px;
  padding: 0.45rem 0.75rem; font-weight: 600;
  transition: transform 120ms ease, box-shadow 120ms ease;
}
a:hover { transform: translateY(-1px); box-shadow: 0 8px 18px rgba(29,78,216,0.15); }
table { width: 100%; border-collapse: collapse; margin-top: 1rem; }
ththth { text-align: left; padding: 0.6rem 0.75rem; border-bottom: 1px solid var(--border); }
th { background: var(--accent-soft); color: var(--accent); font-weight: 600; }
.badge {
  display: inline-block; padding: 0.15rem 0.5rem; border-radius: 999px;
  font-size: 0.8rem; font-weight: 600;
}
.done   { background: #dcfce7; color: #15803d; }
.todo   { background: #fef9c3; color: #854d0e; }
"""


def _page(title: str, body: str, nav_links: list[tuple[str, str]]) -> str:
    links = "".join(f'<a href="{href}">{label}</a>' for label, href in nav_links)
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <style>{_STYLE}</style>
</head>
<body>
  <main>
    {body}
    <nav>{links}</nav>
  </main>
</body>
</html>"""


@app.route("/")
def index():
    payload = {"message": "Task Tracker API", "version": "1.0.0"}
    if _wants_html():
        body = """
        <h1>Task Tracker API</h1>
        <p>A simple API for managing lightweight task lists.</p>
        <span class="tag">v1.0.0</span>
        """
        return _page(
            "Task Tracker API",
            body,
            [("View Tasks", "/tasks"), ("Health Check", "/health"), ("About", "/about")],
        )
    return jsonify(payload)


@app.route("/about")
def about():
    payload = {"app": "Task Tracker API", "version": "1.0.0", "author": "AKatruwar"}
    if _wants_html():
        body = """
        <h1>About</h1>
        <p>
          <strong>Task Tracker API</strong> is a lightweight REST service for managing
          personal task lists. Built with Flask &amp; Gunicorn, containerised with Docker,
          and deployed          and deployedlatform.
        </p>
        <span class="tag">v1.0.       >
        <table>
          <thead><tr><th>Field</th><th>Value</th></tr></  ead>
          <tbody>
            <tr><td>Author</td><td>AKatruwar</td></tr>
            <tr><td>Framework</td><td>Fl            <tr><td>Framework</tr><td>Server</td><td>Gunicorn 23</td></tr>
            <tr><td>Runtime</td><td>Python 3.12</td></tr>
            <tr><td>Platform</td><td>DigitalOcean App Platform</td></tr>            <tbody>
        </table>
        """
        return _page(
            "About – Task Tracker A                 body,
            [("← Home", "/"), ("View Tasks", "/ta            [("← Home", "/"), ("View Tasks", "/ta            [("← Home", "/"),route("/tasks", methods=["GET"])
def get_tasks():
    if _wants_html():
        rows = "".join(
            f"""<tr>
              <td>{t["id"]}</td>
              <td>{t["title"]}</td>
              <td><span class="badge {'done' if t['done'] else 'todo'}">
                {'✓ Done' if t['done'] else '⏳ Todo'}
              </span></td>
            </tr>"""
            for t in tasks
        )
        body = f"""
        <h1>Tasks</h1>
        <table>
          <thead><tr><th>#</th><th>Title</th><th>Status</th></tr></thead>
          <tbody>{rows}</tbody>
        </table>
        """
        return _page("Tasks – Task Tracker", body, [("← Home", "/"), ("About", "/about")        return _page("Tasks – Task Tracker", body, [("← Home", "/"), ("About", "/abou    data = request.get_json()
    if not data or "titl    if not data or "titl    if not data or "titl    if nos required"}), 400
    task = {"id": len(tasks) + 1, "title": data["title"], "done": False}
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
