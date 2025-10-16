import io, sys, sqlite3, traceback, base64
from datetime import datetime
from flask import Flask, render_template, request, jsonify
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

app = Flask(__name__, static_folder="static", template_folder="templates")

DB_FILE = "history.db"

# Initialize DB
def init_db():
    conn = sqlite3.connect(DB_FILE)
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            code TEXT,
            output TEXT,
            timestamp TEXT
        )
    """)
    conn.commit()
    conn.close()

init_db()

@app.route("/")
def index():
    return render_template("index.html")

# Run Python code
@app.route("/run", methods=["POST"])
def run_code():
    data = request.get_json()
    code = data.get("code", "")
    stdin_data = data.get("stdin", "")

    old_stdout = sys.stdout
    sys.stdout = io.StringIO()
    sys.stdin = io.StringIO(stdin_data)

    images = []
    try:
        # Provide plt and safe input function
        def safe_input(prompt=""):
            return sys.stdin.readline().strip()
        exec(code, {"plt": plt, "input": safe_input, "__name__": "__main__"})

        output = sys.stdout.getvalue()

        # Save plots as base64
        figs = [plt.figure(n) for n in plt.get_fignums()]
        for fig in figs:
            img_io = io.BytesIO()
            fig.savefig(img_io, format="png")
            img_io.seek(0)
            img_b64 = base64.b64encode(img_io.read()).decode("utf-8")
            images.append(f"data:image/png;base64,{img_b64}")
            plt.close(fig)

        # Save history
        conn = sqlite3.connect(DB_FILE)
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO history (code, output, timestamp) VALUES (?, ?, ?)",
            (code, output, datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
        )
        conn.commit()
        conn.close()

        result = {"output": output, "images": images}

    except Exception:
        result = {"error": traceback.format_exc()}

    finally:
        sys.stdout = old_stdout

    return jsonify(result)

# History endpoints
@app.route("/history", methods=["GET"])
def history():
    conn = sqlite3.connect(DB_FILE)
    cur = conn.cursor()
    cur.execute("SELECT id, code, output, timestamp FROM history ORDER BY id DESC LIMIT 10")
    rows = cur.fetchall()
    conn.close()
    return jsonify([{"id": r[0], "code": r[1], "output": r[2], "timestamp": r[3]} for r in rows])

@app.route("/delete/<int:entry_id>", methods=["DELETE"])
def delete_history(entry_id):
    conn = sqlite3.connect(DB_FILE)
    cur = conn.cursor()
    cur.execute("DELETE FROM history WHERE id=?", (entry_id,))
    conn.commit()
    conn.close()
    return jsonify({"status": "deleted"})

@app.route("/restore/<int:entry_id>", methods=["GET"])
def restore_history(entry_id):
    conn = sqlite3.connect(DB_FILE)
    cur = conn.cursor()
    cur.execute("SELECT code FROM history WHERE id=?", (entry_id,))
    row = cur.fetchone()
    conn.close()
    if row:
        return jsonify({"code": row[0]})
    return jsonify({"error": "Not found"}), 404

if __name__ == "__main__":
    app.run(debug=True)
