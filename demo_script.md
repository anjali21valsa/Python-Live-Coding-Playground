# Demo Script — CodeForge (Python Real-time Coding Playground)

## 2-3 minute demo outline

1. **Introduction (10s)**
   - "Hello, I'm [Your Name]. This is CodeForge — a real-time Python coding playground built with Flask and Socket.IO."

2. **UI tour (30s)**
   - Show split layout: editor (CodeMirror) left, console right.
   - Mention run button, shortcuts (Ctrl+Enter, Ctrl+S), history and rooms for collaboration.

3. **Live coding (60s)**
   - Type/paste a small snippet that prints numbers or computes Fibonacci.
   - Run with Ctrl+Enter; output appears live in console. Show error handling by introducing a small bug.
   - Open another browser window, join same room, and show edits syncing in real-time.

4. **Save & history (20s)**
   - Save snippet, open history, load snippet back. Show copy/share.

5. **Architecture & safety (30s)**
   - Explain Flask backend, Socket.IO for real-time, safe runner using subprocess with resource limits.
   - Mention limitations and production improvements (containerized runner, auth).

6. **Q&A readiness**
   - Be prepared to answer: how you prevent malicious code, scaling approach, and how you implemented real-time sync.
