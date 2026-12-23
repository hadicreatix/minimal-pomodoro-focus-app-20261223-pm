"""Generates a standalone single-file HTML Pomodoro timer web app."""
HTML_TEMPLATE = """<!doctype html>
<html lang="en">
<head><meta charset="utf-8"><title>Focus Timer</title></head>
<body style="font-family:sans-serif;background:#0f172a;color:#f8fafc;display:grid;place-items:center;height:100vh">
  <div><h1 id="clock">25:00</h1><button onclick="start()">Start</button></div>
  <script>
    let sec = 1500, timer = null;
    function start(){ if(timer) return; timer = setInterval(()=>{ if(sec>0) sec--; document.getElementById('clock').textContent = Math.floor(sec/60)+':'+String(sec%60).padStart(2,'0'); }, 1000); }
  </script>
</body>
</html>"""


def render_html() -> str:
    return HTML_TEMPLATE
