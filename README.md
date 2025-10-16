# CodeForge — Python Real-time Coding Playground

This is a **Python-only**, ready-to-run real-time coding playground built for local use and demonstrations.
It includes:
- Flask backend with Socket.IO (real-time edits & run result streaming)
- Bootstrap + CodeMirror frontend (served by Flask)
- Safe-ish execution of Python snippets using subprocess with timeouts and resource limits (Unix)
- SQLite snippet persistence with history and share/copy features
- Polished UI suitable for demos (dark/light themes, run animation, avatars, sidebar)

## Included
- `app/` — Flask app, routes, socket handlers, utils, models, and templates
- `static/` — CSS, JS, images, icons, CodeMirror theme links
- `requirements.txt` — Python dependencies
- `demo_script.md` — Presentation script
- `docs/` — architecture, installation, and security notes

## Quick start (Windows / macOS / Linux)
1. Create and activate Python environment (optional):
```bash
conda create -n playground python=3.10 -y
conda activate playground
```
2. Install dependencies:
```bash
pip install -r requirements.txt
```
3. Initialize the DB:
```bash
python -m app.setup_db
```
4. Run the app (uses eventlet):
```bash
python app.py
```
Open http://127.0.0.1:5000 in your browser.

## Notes
- This project is intended for local/demo use. Do not expose to the public without proper sandboxing and authentication.
- For production-grade sandboxing, consider containerized execution per-run (Docker, Firecracker) and authentication/authorization.
