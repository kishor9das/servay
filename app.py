# -*- coding: utf-8 -*-
import html, json, os, re, uuid, urllib.parse
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="সার্ভে ফরম", page_icon="📝", layout="centered")

BASE = os.path.dirname(os.path.abspath(__file__))
Q_FILE = os.path.join(BASE, "questions.json")
D_DIR = os.path.join(BASE, "drafts")
os.makedirs(D_DIR, exist_ok=True)

DEFAULT = {
    "title": "তথ্য সংগ্রহ ফরম",
    "wa": "8801852792728",
    "q": [
        {"id": "name_bn", "text": "Your Name Bangla", "type": "text", "req": True, "opts": [], "if": None},
        {"id": "f_en", "text": "Fathers Name English", "type": "text", "req": True, "opts": [], "if": None},
        {"id": "f_bn", "text": "Fathers Name Bangla", "type": "text", "req": True, "opts": [], "if": None},
        {"id": "m_en", "text": "Mothers Name English", "type": "text", "req": True, "opts": [], "if": None},
        {"id": "m_bn", "text": "Mothers Name Bangla", "type": "text", "req": True, "opts": [], "if": None},
        {"id": "addr", "text": "Address (Bangla)", "type": "textarea", "req": True, "opts": [], "if": None},
        {"id": "rocket", "text": "Rocket Mobile Number (মোট 12 সংখ্যা)", "type": "text", "req": True, "digits": 12,
         "ph": "12 সংখ্যার নম্বর লিখুন", "opts": [], "if": None},
    ],
}
TYPES = {"text": "ছোট লেখা", "textarea": "বড় লেখা", "choice": "একটি পছন্দ", "multi": "একাধিক পছন্দ", "rating": "রেটিং (১-৫)"}

st.markdown("""
<style>
.stApp{background:linear-gradient(135deg,#fff6dc,#ffe7a3,#ffd98a,#fff6dc);background-size:300% 300%;animation:bg 16s ease infinite}
@keyframes bg{0%,100%{background-position:0 50%}50%{background-position:100% 50%}}
@keyframes slideA{from{opacity:0;transform:translateX(45px) scale(.98)}to{opacity:1;transform:none}}
@keyframes slideB{from{opacity:0;transform:translateX(45px) scale(.98)}to{opacity:1;transform:none}}
@keyframes shk0{25%{transform:translateX(-10px)}75%{transform:translateX(10px)}}
@keyframes shk1{25%{transform:translateX(-10px)}75%{transform:translateX(10px)}}
@keyframes pop{0%{transform:scale(.6);opacity:0}70%{transform:scale(1.05)}100%{transform:scale(1);opacity:1}}
@keyframes bounce{0%,100%{transform:translateY(0)}50%{transform:translateY(-14px)}}
@keyframes shine{to{background-position:200% 0}}
@keyframes drop{from{opacity:0;transform:translateY(-18px)}to{opacity:1;transform:none}}
@keyframes rp{to{transform:scale(8);opacity:0}}
.block-container{max-width:680px;padding-top:2rem}
#MainMenu,footer,header[data-testid="stHeader"]{visibility:hidden}
.hd{font-size:2rem;font-weight:700;margin-bottom:14px;background:linear-gradient(90deg,#e0860b,#ff7a45,#e0860b);background-size:200% 100%;-webkit-background-clip:text;background-clip:text;color:transparent;animation:shine 4s linear infinite,drop .6s ease}
.bn{font-size:3rem;text-align:center;animation:bounce 1.1s ease-in-out infinite}
.rp{position:fixed;width:14px;height:14px;margin:-7px;border-radius:50%;background:rgba(245,166,35,.55);pointer-events:none;animation:rp .6s ease-out forwards;z-index:99999}
.st-key-box{border-radius:20px;box-shadow:0 12px 32px rgba(224,134,11,.22)}
[data-testid="stProgress"] [role="progressbar"]>div,.stProgress>div>div>div>div{background:linear-gradient(90deg,#ffcf5a,#f5a623,#ff7a45,#ffcf5a)!important;background-size:200% 100%;animation:shine 2s linear infinite;transition:width .6s ease}
.stTextInput input,.stTextArea textarea,.stMultiSelect div[data-baseweb="select"]>div{border-radius:14px!important;transition:box-shadow .2s,border .2s}
.stTextInput input:focus,.stTextArea textarea:focus{box-shadow:0 0 0 4px rgba(245,166,35,.3)!important}
div[role="radiogroup"] label{background:#fffdf4;border:2px solid #f0d98f;border-radius:14px;padding:8px 14px;margin:3px 0;cursor:pointer;transition:transform .15s,box-shadow .2s,background .2s}
div[role="radiogroup"] label:hover{transform:translateY(-2px);box-shadow:0 8px 20px rgba(224,134,11,.25)}
div[role="radiogroup"] label:has(input:checked){background:linear-gradient(135deg,#ffe49a,#ffc65a);border-color:#f5a623}
.stButton>button,.stLinkButton>a,.stDownloadButton>button{border-radius:14px;font-weight:600;border:2px solid #f0d98f;transition:transform .15s,box-shadow .2s}
.stButton>button:hover,.stLinkButton>a:hover{transform:translateY(-2px);box-shadow:0 8px 20px rgba(224,134,11,.3)}
.stButton>button:active{transform:scale(.96)}
.stButton>button[kind="primary"],.stLinkButton>a[kind="primary"]{background:linear-gradient(135deg,#ffd36b,#f5a623);color:#3b2c08;border:0;box-shadow:0 6px 16px rgba(224,134,11,.35)}
.stLinkButton>a{background:#25d366;color:#fff!important;border:0;padding:.7rem 1rem}
@media (prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}}
</style>
""", unsafe_allow_html=True)
# ক্লিক করলে ঢেউয়ের মতো ইফেক্ট
components.html("""<script>try{const p=window.parent;if(!p.__rp){p.__rp=1;p.document.addEventListener('pointerdown',e=>{const r=p.document.createElement('span');r.className='rp';r.style.left=e.clientX+'px';r.style.top=e.clientY+'px';p.document.body.appendChild(r);setTimeout(()=>r.remove(),650)})}}catch(e){}</script>""", height=0)


# ---------- ফাইল সংরক্ষণ ----------
def load_cfg():
    try:
        with open(Q_FILE, encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return json.loads(json.dumps(DEFAULT))


def save_cfg(cfg):
    with open(Q_FILE, "w", encoding="utf-8") as f:
        json.dump(cfg, f, ensure_ascii=False, indent=2)


def draft_path(sid):
    return os.path.join(D_DIR, sid + ".json")


def load_draft(sid):
    try:
        with open(draft_path(sid), encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return {}


def save_draft():
    try:
        with open(draft_path(st.session_state.sid), "w", encoding="utf-8") as f:
            json.dump({"a": st.session_state.ans, "i": st.session_state.idx}, f, ensure_ascii=False)
    except Exception:
        pass


# ---------- সেশন ----------
sid = st.query_params.get("s", "")
if not re.fullmatch(r"[a-z0-9]{6,20}", sid or ""):
    sid = uuid.uuid4().hex[:12]
    st.query_params["s"] = sid
if "init" not in st.session_state:
    d = load_draft(sid)
    st.session_state.update(sid=sid, ans=d.get("a", {}), idx=d.get("i", 0), init=True, just_finished=False)


def empty(v):
    return v is None or (isinstance(v, str) and not v.strip()) or v == []


def is_vis(q, cfg, ans, depth=0):
    c = q.get("if")
    if not c or not c.get("id"):
        return True
    if depth > 20:
        return False
    p = next((x for x in cfg["q"] if x["id"] == c["id"]), None)
    if not p or not is_vis(p, cfg, ans, depth + 1):
        return False
    v = ans.get(c["id"])
    return (c["val"] in v) if isinstance(v, list) else v == c["val"]


def build_msg(cfg, vis, ans):
    lines = ["*%s*" % cfg["title"]]
    for i, q in enumerate(vis, 1):
        a = ans.get(q["id"])
        if empty(a):
            continue
        if isinstance(a, list):
            a = ", ".join(a)
        elif q["type"] == "rating":
            a = "%s/5 ⭐" % a
        lines.append("\n%d. %s\n➤ %s" % (i, q["text"], a))
    return "\n".join(lines)


# ---------- সার্ভে ----------
BN = str.maketrans("০১২৩৪৫৬৭৮৯", "0123456789")


def clean_digits(x):
    return re.sub(r"[\s\-]", "", str(x)).translate(BN)


def head(title, anim):
    st.markdown("<style>.st-key-box{animation:%s}</style><div class='hd'>%s</div>" % (anim, html.escape(title)), unsafe_allow_html=True)


def survey(cfg):
    ans = st.session_state.ans
    vis = [q for q in cfg["q"] if is_vis(q, cfg, ans)]
    idx = max(0, min(st.session_state.idx, len(vis)))
    st.session_state.idx = idx
    if idx >= len(vis):
        head(cfg["title"], "pop .6s ease")
        return done(cfg, vis, ans)
    head(cfg["title"], "slide%s .45s ease" % "AB"[idx % 2])

    q = vis[idx]
    pct = int(idx / len(vis) * 100)
    box = st.container(border=True, key="box")
    box.progress(pct / 100, text="প্রশ্ন %d / %d  •  %d%% সম্পন্ন" % (idx + 1, len(vis), pct))
    box.markdown("### " + q["text"] + (" :red[*]" if q.get("req") else ""))
    key, cur, t, opts = "w_" + q["id"], ans.get(q["id"]), q["type"], q.get("opts", [])
    ph = q.get("ph", "এখানে লিখুন...")
    with box:
        if t == "textarea":
            val = st.text_area("উত্তর", value=cur or "", key=key, height=140, placeholder=ph, label_visibility="collapsed")
        elif t == "choice":
            val = st.radio("উত্তর", opts, index=opts.index(cur) if cur in opts else None, key=key, label_visibility="collapsed")
        elif t == "multi":
            val = st.multiselect("উত্তর", opts, default=[x for x in (cur or []) if x in opts], key=key, label_visibility="collapsed")
        elif t == "rating":
            val = st.radio("উত্তর", [1, 2, 3, 4, 5], index=(int(cur) - 1) if cur else None, format_func=lambda n: "★" * n, horizontal=True, key=key, label_visibility="collapsed")
        else:
            val = st.text_input("উত্তর", value=cur or "", key=key, placeholder=ph, label_visibility="collapsed")
        err = st.empty()
        c1, c2 = st.columns(2)
        back = c1.button("← পিছনে", disabled=idx == 0, use_container_width=True)
        nxt = c2.button("শেষ করুন ✓" if idx == len(vis) - 1 else "পরের প্রশ্ন →", type="primary", use_container_width=True)

    if back:
        ans[q["id"]] = val.strip() if isinstance(val, str) else val
        st.session_state.idx = idx - 1
        save_draft()
        st.rerun()
    if nxt:
        val = val.strip() if isinstance(val, str) else val
        problem = None
        if q.get("req") and empty(val):
            problem = "এই প্রশ্নের উত্তর দেওয়া জরুরি।"
        elif q.get("digits") and not empty(val):
            d = clean_digits(val)
            if d.isdigit() and len(d) == int(q["digits"]):
                val = d
            else:
                problem = "ঠিক %d সংখ্যার নম্বর দিন (শুধু সংখ্যা)।" % int(q["digits"])
        if problem:
            st.session_state.shk = st.session_state.get("shk", 0) + 1
            with err.container():
                st.error(problem)
                st.markdown("<style>.st-key-box{animation:shk%d .4s}</style>" % (st.session_state.shk % 2), unsafe_allow_html=True)
            return
        ans[q["id"]] = val
        st.session_state.idx = idx + 1
        nv = [x for x in cfg["q"] if is_vis(x, cfg, ans)]
        st.session_state.just_finished = st.session_state.idx >= len(nv)
        save_draft()
        st.rerun()


def done(cfg, vis, ans):
    text = build_msg(cfg, vis, ans)
    url = "https://wa.me/%s?text=%s" % (re.sub(r"\D", "", str(cfg["wa"])), urllib.parse.quote(text))
    box = st.container(border=True, key="box")
    box.markdown("<div class='bn'>🎉</div>", unsafe_allow_html=True)
    box.progress(1.0, text="100% সম্পন্ন")
    box.success("ধন্যবাদ! হোয়াটসঅ্যাপ খুলছে... না খুললে নিচের সবুজ বাটনে চাপুন।")
    box.text(text)
    box.link_button("📲 WhatsApp-এ পাঠান", url, use_container_width=True)
    if st.session_state.just_finished:
        st.session_state.just_finished = False
        components.html("<script>try{window.top.location.href=%s;}catch(e){}</script>" % json.dumps(url), height=0)
    c1, c2 = box.columns(2)
    if c1.button("← সম্পাদনা", use_container_width=True):
        st.session_state.idx = max(0, len(vis) - 1)
        save_draft()
        st.rerun()
    if c2.button("নতুন করে শুরু", use_container_width=True):
        st.session_state.ans, st.session_state.idx = {}, 0
        try:
            os.remove(draft_path(st.session_state.sid))
        except Exception:
            pass
        st.rerun()


# ---------- বিল্ডার ----------
def admin_password():
    try:
        return st.secrets["ADMIN_PASSWORD"]
    except Exception:
        return "admin123"


def builder(cfg):
    if not st.session_state.get("auth"):
        pw = st.text_input("অ্যাডমিন পাসওয়ার্ড", type="password")
        if st.button("প্রবেশ", type="primary"):
            if pw == admin_password():
                st.session_state.auth = True
                st.rerun()
            else:
                st.error("পাসওয়ার্ড ভুল।")
        return
    if "work" not in st.session_state:
        st.session_state.work = json.loads(json.dumps(cfg))
    w = st.session_state.work
    w["title"] = st.text_input("ফরমের শিরোনাম", w["title"])
    w["wa"] = st.text_input("হোয়াটসঅ্যাপ নম্বর (দেশের কোডসহ)", w["wa"])
    for i, q in enumerate(w["q"]):
        with st.expander("প্রশ্ন %d: %s" % (i + 1, q["text"][:40]), expanded=False):
            k = q["id"]
            q["text"] = st.text_input("প্রশ্ন", q["text"], key="t_" + k)
            tk = list(TYPES)
            q["type"] = st.selectbox("ধরন", tk, index=tk.index(q["type"]), format_func=lambda x: TYPES[x], key="ty_" + k)
            q["req"] = st.checkbox("বাধ্যতামূলক", q.get("req", False), key="r_" + k)
            if q["type"] == "text":
                q["digits"] = int(st.number_input("ঠিক কত সংখ্যা হতে হবে? (0 = সীমা নেই)", 0, 30, int(q.get("digits", 0)), key="dg_" + k))
            if q["type"] in ("choice", "multi"):
                raw = st.text_area("অপশন (প্রতি লাইনে একটি)", "\n".join(q.get("opts", [])), key="o_" + k)
                q["opts"] = [x.strip() for x in raw.split("\n") if x.strip()]
            prev = [p["id"] for p in w["q"][:i]]
            cur = (q.get("if") or {}).get("id", "")
            ids = [""] + prev
            sel = st.selectbox("কখন দেখাবে?", ids, index=ids.index(cur) if cur in ids else 0,
                               format_func=lambda x: "সবসময় দেখাও" if x == "" else next(p["text"][:40] for p in w["q"] if p["id"] == x), key="c_" + k)
            if sel:
                old = q["if"]["val"] if q.get("if") and q["if"]["id"] == sel else ""
                par = next(p for p in w["q"] if p["id"] == sel)
                if par.get("opts"):
                    vo = [""] + par["opts"]
                    v = st.selectbox("এই উত্তর হলে দেখাবে", vo, index=vo.index(old) if old in vo else 0, format_func=lambda x: "— বাছুন —" if x == "" else x, key="cv_" + k)
                else:
                    v = st.text_input("এই উত্তর হলে দেখাবে", old, key="cv_" + k)
                q["if"] = {"id": sel, "val": v}
            else:
                q["if"] = None
            a, b, c = st.columns(3)
            if a.button("↑ উপরে", key="up_" + k) and i > 0:
                w["q"][i - 1], w["q"][i] = w["q"][i], w["q"][i - 1]
                st.rerun()
            if b.button("↓ নিচে", key="dn_" + k) and i < len(w["q"]) - 1:
                w["q"][i + 1], w["q"][i] = w["q"][i], w["q"][i + 1]
                st.rerun()
            if c.button("✕ মুছুন", key="de_" + k):
                w["q"].pop(i)
                st.rerun()
    a, b = st.columns(2)
    if a.button("+ নতুন প্রশ্ন", use_container_width=True):
        w["q"].append({"id": "q" + uuid.uuid4().hex[:6], "text": "নতুন প্রশ্ন", "type": "text", "req": False, "opts": [], "if": None})
        st.rerun()
    if b.button("💾 সংরক্ষণ করুন", type="primary", use_container_width=True):
        save_cfg(w)
        st.success("সংরক্ষিত হয়েছে। এখন থেকে সবাই নতুন প্রশ্ন দেখবে।")
    st.download_button("questions.json ব্যাকআপ ডাউনলোড", json.dumps(w, ensure_ascii=False, indent=2), "questions.json", use_container_width=True)
    if st.button("ডিফল্টে ফিরুন", use_container_width=True):
        st.session_state.work = json.loads(json.dumps(DEFAULT))
        st.rerun()


# ---------- চালু ----------
cfg = load_cfg()
if st.query_params.get("admin") == "1":
    t1, t2 = st.tabs(["📝 ফরম", "⚙ বিল্ডার"])
    with t1:
        survey(cfg)
    with t2:
        builder(cfg)
else:
    survey(cfg)
