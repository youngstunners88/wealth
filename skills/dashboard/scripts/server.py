import os
import json
from flask import Flask, render_template_string, request
from datetime import datetime

app = Flask(__name__)

AUDIT_LOG_PATH = os.getenv("AUDIT_LOG_PATH", "/root/.openclaw/workspace/workspaces/healthcare/audit.log")
MEMORY_DIR = os.getenv("MEMORY_DIR", "/root/.openclaw/workspace/memory")

def read_recent_audit(lines=20):
    try:
        with open(AUDIT_LOG_PATH, "r") as f:
            all_lines = f.readlines()
        # Return last lines
        return [line.strip() for line in all_lines[-lines:] if line.strip()]
    except Exception as e:
        return [f"Error reading audit log: {e}"]

def list_memory_files():
    try:
        files = os.listdir(MEMORY_DIR)
        files = [f for f in files if f.endswith(".md")]
        files.sort(reverse=True)
        return files
    except Exception as e:
        return [f"Error listing memory: {e}"]

@app.route("/")
def index():
    audit = read_recent_audit(20)
    memory_files = list_memory_files()
    template = """
    <!doctype html>
    <title>OpenClaw Healthcare Dashboard</title>
    <h1>OpenClaw Healthcare Swarm Dashboard</h1>
    <h2>Recent Audit Log (last 20 entries)</h2>
    <pre>{{ audit }}</pre>
    <h2>Memory Log Files</h2>
    <ul>
    {% for f in memory_files %}
        <li><a href="/memory/{{ f }}">{{ f }}</a></li>
    {% endfor %}
    </ul>
    <h2>System Time</h2>
    <p>{{ now }}</p>
    """
    return render_template_string(template, audit="\n".join(audit), memory_files=memory_files, now=datetime.utcnow().isoformat()+"Z")

@app.route("/memory/<path:filename>")
def memory_file(filename):
    # basic protection
    if ".." in filename or filename.startswith("/"):
        return "Invalid filename", 400
    path = os.path.join(MEMORY_DIR, filename)
    try:
        with open(path, "r") as f:
            content = f.read()
        return f"<pre>{content}</pre>"
    except Exception as e:
        return f"Error reading file: {e}", 500

if __name__ == "__main__":
    # Run on all interfaces, port 5000
    app.run(host="0.0.0.0", port=int(os.getenv("DASHBOARD_PORT", "5000")), debug=False)