# Intentionally VULNERABLE training app - do NOT deploy on a real network.
import subprocess
from flask import Flask, request, render_template_string

app = Flask(__name__)

PAGE = """
<!doctype html>
<html>
<head><title>NetCheck - Ping Utility</title>
<style>
 body{font-family:monospace;background:#111;color:#0f0;max-width:800px;margin:40px auto;padding:0 16px}
 input,button{font-family:monospace;padding:6px;font-size:1em}
 pre{background:#000;border:1px solid #0f0;padding:10px;white-space:pre-wrap}
</style></head>
<body>
 <h1>NetCheck v1.0</h1>
 <p>Enter a host to check if it is online.</p>
 <form method="POST">
  <input name="host" placeholder="127.0.0.1" size="40" value="{{ host }}">
  <button type="submit">Ping</button>
 </form>
 {% if output %}<h3>Result:</h3><pre>{{ output }}</pre>{% endif %}
 <!-- TODO: sanitize user input before release -->
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def index():
    host, output = "", ""
    if request.method == "POST":
        host = request.form.get("host", "")
        # VULNERABILITY: user input is passed directly to a shell
        cmd = f"ping -c 2 {host}"
        try:
            output = subprocess.run(cmd, shell=True, capture_output=True,
                                    text=True, timeout=10).stdout
        except subprocess.TimeoutExpired:
            output = "Request timed out."
    return render_template_string(PAGE, host=host, output=output)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
