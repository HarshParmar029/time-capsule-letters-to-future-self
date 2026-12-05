"""
web_app.py - Web version of Time Capsule (Flask). Same Capsule class and capsules.json file.
Course : PWP | Student: Harsh Parmar | Enrollment: 92500133012
Run    : python web_app.py   then open http://127.0.0.1:5000
A locked message is NEVER sent to the browser. The server checks the date on every open.
"""
import json
import io
from flask import Flask, request, redirect, send_file, render_template_string
import capsule as cp

app = Flask(__name__)
state = {"capsules": None, "error": "", "info": ""}


def get_capsules():
    if state["capsules"] is None:
        state["capsules"], _ = cp.load_capsules()
    return state["capsules"]


PAGE = """<!doctype html><html><head><meta charset="utf-8"><title>Time Capsule</title>
<meta name="viewport" content="width=device-width,initial-scale=1">
<style>
*{box-sizing:border-box}body{margin:0;font-family:'Segoe UI',Arial,sans-serif;background:linear-gradient(135deg,#1c1e53,#3b2f7a 55%,#6a4c93);color:#212529;min-height:100vh}
.w{max-width:980px;margin:auto;padding:22px}
.top{text-align:center;color:#fff}.top h1{margin:0;font-size:38px}.top small{opacity:.8}
.card{background:#fff;border-radius:16px;padding:20px;margin:16px 0;box-shadow:0 6px 18px #0004}
.next{border-left:8px solid #f59f00;background:#fff9db}
h3{margin:0 0 12px}.row{display:flex;gap:10px;flex-wrap:wrap}
input,textarea{padding:11px;font-size:15px;border:1px solid #ced4da;border-radius:8px;flex:1;min-width:180px;font-family:inherit}
textarea{width:100%;min-height:90px;margin:8px 0}
button,.btn{padding:11px 18px;font-size:15px;border:0;border-radius:8px;background:#5f3dc4;color:#fff;cursor:pointer;text-decoration:none;display:inline-block}
.btn.g{background:#2f9e44}.btn.s{padding:8px 14px;font-size:14px}.btn.o{background:#e8590c}
.msg{padding:12px 16px;border-radius:10px;margin:12px 0}.err{background:#ffe3e3;color:#c92a2a}.ok{background:#d3f9d8;color:#2b8a3e}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(270px,1fr));gap:14px}
.cap{border-radius:14px;padding:16px;border:2px solid;background:#fff}
.cap.L{border-color:#f59f00;background:#fff9db}.cap.R{border-color:#2f9e44;background:#ebfbee}
.tag{display:inline-block;padding:3px 12px;border-radius:20px;font-size:13px;font-weight:bold;color:#fff}
.L .tag{background:#e8590c}.R .tag{background:#2f9e44}
.big{font-size:44px;text-align:center}.cap h4{margin:8px 0 4px;font-size:18px}.cap p{margin:4px 0;color:#495057}
.msgbox{background:#fff;border:2px dashed #2f9e44;border-radius:12px;padding:16px;white-space:pre-wrap;font-size:17px;margin-top:8px}
</style></head><body><div class="w">
<div class="top"><h1>⏳ Time Capsule</h1><small>Letters to Your Future Self | PWP | Harsh Parmar | 92500133012</small></div>
{% if error %}<div class="msg err">⚠ {{error}}</div>{% endif %}
{% if info %}<div class="msg ok">✔ {{info}}</div>{% endif %}
{% if opened %}<div class="card"><h3>📬 {{opened.title}}</h3>
<small>Unlocked on {{opened.date_text()}}</small><div class="msgbox">{{opened.message}}</div>
<p><a class="btn s" href="/">Close</a></p></div>{% endif %}
{% if nxt %}<div class="card next"><h3>🔔 Next capsule to unlock</h3>
<b>{{nxt.title}}</b> opens on <b>{{nxt.date_text()}}</b>, in <b>{{days_text(nxt.days_remaining())}}</b>.</div>{% endif %}
<div class="card"><h3>✍ Create a capsule</h3>
<form method="post" action="/create"><div class="row">
<input name="title" placeholder="Title" required>
<input name="unlock" placeholder="Unlock date DD-MM-YYYY" required></div>
<textarea name="message" placeholder="Write your message to your future self..." required></textarea>
<button>🔒 Seal capsule</button></form></div>
<div class="card"><h3>📦 All capsules ({{caps|length}})</h3>
{% if caps %}<div class="grid">{% for i, c in caps %}
<div class="cap {{'R' if c.is_ready() else 'L'}}"><div class="big">{{'📬' if c.is_ready() else '🔒'}}</div>
<span class="tag">{{c.status()}}</span><h4>{{c.title}}</h4>
<p>Unlock date: <b>{{c.date_text()}}</b></p>
{% if c.is_ready() %}<p><a class="btn s g" href="/open/{{i}}">Open message</a></p>
{% else %}<p>Come back in <b>{{days_text(c.days_remaining())}}</b></p>
<p><a class="btn s o" href="/open/{{i}}">Try to open</a></p>{% endif %}</div>{% endfor %}</div>
{% else %}<p>No capsules yet. Create your first one above.</p>{% endif %}</div>
<div class="card"><h3>💾 Download</h3><a class="btn g" href="/download">⬇ Download capsules.json</a>
<p><small>Limitation: the lock works only inside the program. Anyone who opens the saved file can read the messages, so do not store private information.</small></p></div>
</div></body></html>"""


def render_page(opened=None):
    caps = get_capsules()
    err, info = state["error"], state["info"]
    state["error"] = state["info"] = ""
    return render_template_string(PAGE, caps=list(enumerate(caps)), nxt=cp.next_to_unlock(caps),
                                  error=err, info=info, opened=opened, days_text=cp.days_text)


@app.route("/")
def home():
    return render_page()


@app.route("/create", methods=["POST"])
def create():
    try:
        cp.create_capsule(get_capsules(), request.form["title"], request.form["message"], request.form["unlock"])
        cp.save_capsules(get_capsules())
        state["info"] = "Capsule sealed."
    except ValueError as error:
        state["error"] = str(error)
    return redirect("/")


@app.route("/open/<int:i>")
def open_capsule(i):
    caps = get_capsules()
    if not 0 <= i < len(caps):
        state["error"] = "Capsule not found."
        return redirect("/")
    c = caps[i]
    if c.is_ready():                    # date checked again on every open
        return render_page(opened=c)
    state["error"] = f"'{c.title}' is locked. Come back in {cp.days_text(c.days_remaining())}."
    return redirect("/")


@app.route("/download")
def download():
    data = json.dumps([c.to_dict() for c in get_capsules()], indent=2, ensure_ascii=False)
    return send_file(io.BytesIO(data.encode("utf-8")), mimetype="application/json",
                     as_attachment=True, download_name="capsules.json")


if __name__ == "__main__":
    app.run(debug=False)
