"""Streamlit frontend for the Mental Health Signal API (main.py).

Run:  streamlit run streamlit_app.py
Use a local backend:  set the API_BASE environment variable, e.g. http://127.0.0.1:8000
"""
import math
import os

import requests
import streamlit as st

API_BASE = os.getenv("API_BASE", "http://127.0.0.1:8000").rstrip("/")

COUNTRIES = ["India", "USA", "Canada", "Australia", "UK", "Germany", "Mexico", "Turkey", "France"]

PLATFORMS = [
    "Facebook", "Instagram", "Snapchat", "Twitter", "YouTube", "TikTok",
    "LinkedIn", "LINE", "KakaoTalk", "VKontakte", "WhatsApp", "WeChat",
]

st.set_page_config(page_title="Mental Health Signal", page_icon="🌿", layout="wide")

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,500;1,9..144,500&family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500;700&display=swap');

.stApp { background: radial-gradient(1200px 600px at 85% -10%, #F4F8F3 0%, transparent 55%), #EEF2EE; color: #182420; }
[data-testid="stHeader"] { background: transparent; }
.block-container { max-width: 1180px; padding-top: 3.5rem; }
.stApp p, .stApp label, .stApp input, .stApp button { font-family: 'Inter', sans-serif; }

.eyebrow { display: inline-block; font: 500 12px 'JetBrains Mono', monospace; letter-spacing: .14em;
  text-transform: uppercase; color: #21594A; background: #E4EFE9; padding: 5px 12px; border-radius: 100px; }
.title { font-family: 'Fraunces', Georgia, serif; font-weight: 500; font-size: clamp(2.4rem, 5vw, 3.6rem);
  line-height: 1.05; margin: 18px 0 14px; color: #163D33; }
.title em { color: #21594A; }
.subtitle { max-width: 560px; color: #4A5850; margin-bottom: 20px; }

[data-testid="stForm"] { background: #fff; border: 1px solid #D6DED5; border-radius: 22px; padding: 28px 32px;
  box-shadow: 0 12px 28px -8px rgba(24,36,32,.10); }
.legend { display: flex; align-items: center; gap: 10px; font-weight: 600; font-size: 13px; margin: 8px 0 4px; }
.legend span { font: 500 11px 'JetBrains Mono', monospace; color: #21594A; background: #E4EFE9;
  width: 22px; height: 22px; border-radius: 6px; display: inline-flex; align-items: center; justify-content: center; }
.divider { border-top: 1px solid #D6DED5; margin: 10px 0; }

[data-testid="stFormSubmitButton"] button { background: #21594A; border: none; color: #fff; border-radius: 8px; padding: .7rem 1.6rem; }
[data-testid="stFormSubmitButton"] button:hover { background: #163D33; color: #fff; }
[data-testid="stFormSubmitButton"] button p { font-weight: 600; }

/* sticky result column */
[data-testid="stColumn"]:has(.result-card) { position: sticky; top: 4rem; align-self: flex-start; }
.result-card { background: linear-gradient(165deg, #163D33 0%, #21594A 100%); border-radius: 22px; min-height: 520px;
  padding: 40px 32px; display: flex; flex-direction: column; align-items: center; justify-content: center;
  text-align: center; color: #EAF3EE; box-shadow: 0 20px 40px -12px rgba(22,61,51,.20); }
.result-card { margin-bottom: 10px; }
.result-card p { margin: 0; color: #EAF3EE; }
.gauge { width: 100%; max-width: 260px; }
.big { font-family: 'Fraunces', Georgia, serif; font-style: italic; font-size: 20px; margin: 8px 0 !important; }
.result-card .muted { font-size: 14px; color: rgba(234,243,238,.85); max-width: 260px; }
.score { font: 700 52px 'JetBrains Mono', monospace; color: #fff; }
.score small { font-size: 16px; font-weight: 400; color: rgba(234,243,238,.55); }
.err { width: 44px; height: 44px; border-radius: 50%; border: 1.5px solid #FF9B95; color: #FF9B95;
  display: flex; align-items: center; justify-content: center; font-weight: 700; margin-bottom: 16px; }
.fill { animation: sweep 1.1s cubic-bezier(.22,1,.36,1); }
@keyframes sweep { from { stroke-dashoffset: 314; } }
.footer { text-align: center; font-size: 12.5px; color: #6B7A71; margin-top: 24px; }

/* Readable colours even if the viewer's theme is dark */
.stApp [data-testid="stWidgetLabel"] p { color: #2F3F37 !important; font-weight: 600; font-size: 13px; }
[data-testid="stForm"] [data-baseweb="input"], [data-testid="stForm"] [data-baseweb="base-input"],
[data-testid="stForm"] [data-baseweb="select"] > div, [data-testid="stForm"] [data-testid="stNumberInputContainer"],
[data-testid="stForm"] [data-testid="stSelectbox"] [role="group"] {
  background: #F4F7F4 !important; border-color: #C9D5C8 !important; color: #182420 !important; }
[data-testid="stForm"] input { background: transparent !important; color: #182420 !important; -webkit-text-fill-color: #182420; }
[data-testid="stForm"] input::placeholder { color: #6B7A71 !important; -webkit-text-fill-color: #6B7A71; }
[data-testid="stForm"] [data-baseweb="select"] *, [data-testid="stForm"] [data-testid="stSelectbox"] svg { color: #182420; }
[data-baseweb="popover"] ul, [data-baseweb="popover"] li, [role="listbox"], [role="option"] {
  background-color: #fff !important; color: #182420 !important; }
[role="option"]:hover, [role="option"][data-focused] { background-color: #E4EFE9 !important; }
[data-testid="stNumberInputContainer"] button { display: none; }
[data-testid="stForm"] [data-testid="stButtonGroup"] button { background: #F4F7F4 !important; border-color: #C9D5C8 !important; min-height: 44px; }
[data-testid="stForm"] [data-testid="stButtonGroup"] button p { color: #2F3F37 !important; font-weight: 600; }
[data-testid="stForm"] [data-testid="stButtonGroup"] button:is([kind$="Active"], [aria-checked="true"], [aria-pressed="true"], [data-selected]) {
  background: #21594A !important; border-color: #21594A !important; }
[data-testid="stForm"] [data-testid="stButtonGroup"] button:is([kind$="Active"], [aria-checked="true"], [aria-pressed="true"], [data-selected]) p { color: #fff !important; }
[data-testid="stFormSubmitButton"] button { width: 100%; min-height: 48px; margin-top: 8px; }
[data-testid="stFormSubmitButton"] button p { color: #fff !important; }
.stButton button { background: #fff !important; border: 1.5px solid #21594A !important; min-height: 44px; }
.stButton button p { color: #163D33 !important; font-weight: 600; }
.scale { display: flex; gap: 8px; margin-top: 24px; flex-wrap: wrap; justify-content: center; }
.scale span { font-size: 11.5px; padding: 4px 10px; border-radius: 100px; border: 1px solid rgba(255,255,255,.22); }
.scale span.on { background: #fff; color: #163D33; font-weight: 700; }
</style>
"""


def gauge(score=None):
    """Semi-circular 0-10 gauge as inline SVG (no blank lines, for st.markdown)."""
    arc = "M 30 140 A 100 100 0 0 1 210 140"
    stroke = 'fill="none" stroke-width="14" stroke-linecap="round"'
    ticks = ""
    for i in range(0, 11, 2):
        a = math.pi * (1 - i / 10)
        ticks += (
            f'<line x1="{120 + 100 * math.cos(a):.1f}" y1="{140 - 100 * math.sin(a):.1f}" '
            f'x2="{120 + 90 * math.cos(a):.1f}" y2="{140 - 90 * math.sin(a):.1f}" '
            'stroke="rgba(255,255,255,0.3)" stroke-width="1.5"/>'
        )
    fill = ""
    if score is not None:
        offset = 314 * (1 - max(0, min(10, score)) / 10)
        fill = (
            '<defs><linearGradient id="g" x1="0%" y1="0%" x2="100%" y2="0%">'
            '<stop offset="0%" stop-color="#D9534F"/><stop offset="45%" stop-color="#E3B341"/>'
            '<stop offset="100%" stop-color="#4C9A78"/></linearGradient></defs>'
            f'<path class="fill" d="{arc}" {stroke} stroke="url(#g)" stroke-dasharray="314" '
            f'stroke-dashoffset="{offset:.1f}"/><circle cx="120" cy="140" r="5" fill="#fff"/>'
        )
    return (
        '<svg class="gauge" viewBox="0 0 240 160">'
        f'<path d="{arc}" {stroke} stroke="rgba(255,255,255,0.14)"/>{fill}{ticks}</svg>'
    )


def band_for(score):
    if score < 4:
        return "Signal: strained", ("Your responses suggest elevated strain right now. Small shifts in "
                                    "sleep or screen time can go a long way.")
    if score < 7:
        return "Signal: balanced", "Your rhythm looks fairly steady, with some room to recover and reset."
    return "Signal: strong", "Your habits point to a well-supported, resilient baseline. Keep it up."


def card(inner):
    return f'<div class="result-card">{inner}</div>'


def scale(active):
    """Three score bands, with the current one highlighted."""
    bands = [("strained", "Strained 0–4"), ("balanced", "Balanced 4–7"), ("strong", "Strong 7–10")]
    pills = "".join(f'<span class="{"on" if key in active else ""}">{text}</span>' for key, text in bands)
    return f'<div class="scale">{pills}</div>'


def result_html(result):
    if result is None:
        return card(gauge() + '<p class="big">Your score will appear here</p>'
                    '<p class="muted">Fill in the form and submit to generate a predicted '
                    'mental health score from 0–10.</p>')
    if "error" in result:
        title, copy = result["error"]
        return card(f'<div class="err">!</div><p class="big">{title}</p><p class="muted">{copy}</p>')
    score = result["score"]
    label, context = band_for(score)
    return card(gauge(score) + f'<div class="score">{score:.2f}<small>/10</small></div>'
                f'<p class="big">{label}</p><p class="muted">{context}</p>' + scale(label))


def predict(payload):
    """Call the API. Returns {'score': float} or {'error': (title, message)}."""
    try:
        # Long timeout: a sleeping server can take a while to wake up
        res = requests.post(f"{API_BASE}/predict", json=payload, timeout=90)
    except requests.RequestException:
        return {"error": ("Can't reach the server",
                          "Make sure the backend is running, then try again.")}
    if res.status_code == 422:
        try:
            fields = ", ".join(str(e["loc"][-1]) for e in res.json()["detail"])
        except (ValueError, KeyError, TypeError, IndexError):
            fields = "unknown"
        return {"error": ("Check your inputs", f"The API rejected these fields: {fields}")}
    if not res.ok:
        return {"error": ("Prediction failed", f"The API responded with status {res.status_code}.")}
    try:
        return {"score": float(res.json()["predicted_mental_health_score"])}
    except (ValueError, KeyError, TypeError):
        return {"error": ("Unexpected response", "The score was missing or malformed.")}


def legend(number, text):
    st.markdown(f'<div class="legend"><span>{number}</span>{text}</div>', unsafe_allow_html=True)


def hours(label):
    return st.number_input(f"{label} (hrs)", min_value=0.0, max_value=24.0, value=None, step=0.1,
                           format="%.1f", placeholder="0.0 hrs")


st.markdown(CSS, unsafe_allow_html=True)
st.markdown(
    '<span class="eyebrow">Student Wellness Analytics</span>'
    '<div class="title">Mental Health <em>Signal</em></div>'
    '<div class="subtitle">A quick read on how habits, screen time, and stress are trending — '
    'modeled from your daily rhythm, not a diagnosis.</div>',
    unsafe_allow_html=True,
)

form_col, result_col = st.columns([1.5, 1], gap="medium")

with form_col, st.form("predict-form", enter_to_submit=False):
    legend("01", "Profile")
    c1, c2, c3 = st.columns(3)
    with c1:
        age = st.number_input("Age", min_value=10, max_value=100, value=None, step=1, placeholder="e.g. 21")
    with c2:
        gender = st.selectbox("Gender", ["Male", "Female"], index=None, placeholder="Select")
    with c3:
        country = st.selectbox("Country", COUNTRIES, index=None, placeholder="Select or type",
                               accept_new_options=True, help="Not listed? Type it anyway.")

    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
    legend("02", "Academic &amp; Digital Habits")
    c1, c2 = st.columns(2)
    with c1:
        academic_level = st.selectbox("Academic level", ["High School", "Undergraduate", "Graduate"],
                                      index=None, placeholder="Select")
        purpose = st.selectbox("Primary purpose", ["Networking", "Education", "Entertainment", "News"],
                               index=None, placeholder="Select")
        unlocks = st.number_input("Daily phone unlocks", min_value=0, value=None, step=1, placeholder="e.g. 60")
    with c2:
        platform = st.selectbox("Most-used platform", PLATFORMS, index=None, placeholder="Select")
        usage = hours("Avg. daily screen time")

    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
    legend("03", "Lifestyle &amp; Stress")
    c1, c2, c3 = st.columns(3)
    with c1:
        study = hours("Study / day")
    with c2:
        activity = hours("Activity / day")
    with c3:
        sleep = hours("Sleep / night")
    stress = st.segmented_control("Perceived stress level", ["Low", "Medium", "High", "Very High"],
                                  width="stretch")

    submitted = st.form_submit_button("Read my signal", width="stretch")

with result_col:
    panel = st.empty()
    reset_slot = st.empty()

if submitted:
    values = {
        "age": age, "gender": gender, "country": (country or "").strip() or None,
        "academic_level": academic_level, "most_used_platform": platform,
        "purpose_of_use": purpose, "avg_daily_usage_hours": usage, "daily_unlocks": unlocks,
        "study_hours": study, "physical_activity_hours": activity,
        "sleep_hours_per_night": sleep, "stress_level": stress,
    }
    missing = [k.replace("_", " ") for k, v in values.items() if v is None]
    if missing:
        st.session_state.result = {"error": ("Check your inputs", "Still needed: " + ", ".join(missing))}
    else:
        panel.markdown(card('<p class="big">Reading the signal…</p>'
                            '<p class="muted">Running your habits through the model.</p>'),
                       unsafe_allow_html=True)
        st.session_state.result = predict(values)

result = st.session_state.get("result")
panel.markdown(result_html(result), unsafe_allow_html=True)

if result is not None:
    label = "Try again" if "error" in result else "Run another read"
    reset_slot.button(label, on_click=lambda: st.session_state.pop("result", None), width="stretch")

st.markdown(
    '<div class="footer">Built for informational purposes only — this is not a clinical assessment. '
    "If you're struggling, please talk to someone you trust.</div>",
    unsafe_allow_html=True,
)