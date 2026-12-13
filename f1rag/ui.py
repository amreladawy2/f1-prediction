"""
Pit Wall look and feel: an F1-style dark theme with animations (pure CSS / SVG, no extra packages).

Only presentation lives here; app.py calls these helpers and keeps all of its logic. Every animation is
switched off for people who ask their system for reduced motion.
"""
import html

import streamlit as st

RED = '#E10600'
INK = '#0B0B10'
PANEL = '#15151E'
PANEL_2 = '#1D1D28'
LINE = '#2C2C3A'
TEXT = '#F2F2F5'
MUTED = '#9A9AAE'
GREEN = '#00D26A'
GOLD = '#FFC23D'
TEAL = '#00A3E0'

# Node colours of the subgraph drawing, readable on the dark background.
LABEL_COLOURS = {'Driver': '#3671C6', 'Constructor': '#FF8000', 'Circuit': '#27A85A', 'Race': '#E10600',
                 'Season': '#9B59B6', 'Result': '#5C5C6E', 'Qualifying': '#00A3A3', 'PitStop': '#C9A400',
                 'Status': '#D6457A'}

CSS = r"""
<style>
@import url('https://fonts.googleapis.com/css2?family=Titillium+Web:ital,wght@0,300;0,400;0,600;0,700;0,900;1,400&display=swap');

:root {
  --f1-red: #E10600; --f1-ink: #0B0B10; --f1-panel: #15151E; --f1-panel2: #1D1D28; --f1-line: #2C2C3A;
  --f1-text: #F2F2F5; --f1-muted: #9A9AAE; --f1-green: #00D26A; --f1-gold: #FFC23D;
}
html, body, [class*="css"], .stApp, .stMarkdown, button, input, textarea, select {
  font-family: 'Titillium Web', 'Segoe UI', system-ui, sans-serif !important;
}
code, pre, .stCode * { font-family: 'JetBrains Mono', Consolas, 'Courier New', monospace !important; }

/* ---------- page background: dark carbon with a faint moving grid */
.stApp {
  background:
    radial-gradient(1200px 500px at 85% -10%, rgba(225,6,0,0.16), transparent 60%),
    radial-gradient(900px 400px at -10% 110%, rgba(0,163,224,0.08), transparent 60%),
    repeating-linear-gradient(135deg, rgba(255,255,255,0.018) 0 2px, transparent 2px 8px),
    var(--f1-ink);
}
header[data-testid="stHeader"] { background: transparent; }
[data-testid="stMainBlockContainer"], .block-container { padding-top: 2.2rem; max-width: 1380px; }

/* ---------- sidebar */
[data-testid="stSidebar"] {
  background: linear-gradient(180deg, #12121A 0%, #0E0E15 100%);
  border-right: 1px solid var(--f1-line);
}
[data-testid="stSidebar"]::before {          /* red stripe running down the edge */
  content: ""; position: absolute; top: 0; right: 0; width: 3px; height: 100%;
  background: linear-gradient(180deg, transparent, var(--f1-red), transparent);
  background-size: 100% 300%; animation: f1-stripe 6s linear infinite;
}
[data-testid="stSidebar"] h2, [data-testid="stSidebar"] h3 {
  text-transform: uppercase; letter-spacing: .12em; font-size: .82rem !important; color: var(--f1-muted);
  font-weight: 700;
}
[data-testid="stSidebar"] hr { border-color: var(--f1-line); }
.pw-brand { display: flex; align-items: center; gap: .7rem; margin: -.4rem 0 .4rem 0; }
.pw-brand .logo {
  width: 46px; height: 46px; border-radius: 10px; display: grid; place-items: center;
  background: linear-gradient(135deg, var(--f1-red), #7a0300); box-shadow: 0 0 18px rgba(225,6,0,.45);
  font-weight: 900; font-style: italic; color: white; font-size: 1.15rem; letter-spacing: -.04em;
  animation: f1-pulse 3.2s ease-in-out infinite;
}
.pw-brand .name { font-weight: 900; font-style: italic; font-size: 1.55rem; line-height: 1; color: var(--f1-text);
  text-transform: uppercase; letter-spacing: .02em; }
.pw-brand .sub { color: var(--f1-muted); font-size: .78rem; letter-spacing: .08em; text-transform: uppercase; }

/* view switch as two pills */
.st-key-view [role="radiogroup"] { display: flex; flex-direction: row; flex-wrap: nowrap; gap: .3rem;
  background: var(--f1-panel); padding: .3rem; border-radius: 999px; border: 1px solid var(--f1-line); width: 100% !important; box-sizing: border-box; }
.st-key-view, .st-key-view [data-testid="stRadio"], .st-key-view [data-testid="stRadio"] > div { width: 100% !important; }
.st-key-view [role="radiogroup"] > div { flex: 1 1 0; min-width: 0; }
.st-key-view [data-testid="stRadioOption"] { width: 100%; justify-content: center; margin: 0 !important;
  padding: .38rem .5rem; border-radius: 999px; transition: background .25s, box-shadow .25s; cursor: pointer; }
.st-key-view [data-testid="stRadioOption"] > div > div:first-child { display: none; }
.st-key-view [data-testid="stRadioOption"] p { font-weight: 600; white-space: nowrap; font-size: .9rem; }
.st-key-view [data-testid="stRadioOption"]:hover { background: rgba(225,6,0,.14); }
.st-key-view [data-selected="true"] [data-testid="stRadioOption"],
.st-key-view [data-testid="stRadioOption"][data-selected="true"] { background: var(--f1-red); box-shadow: 0 0 14px rgba(225,6,0,.55); }
.st-key-view [data-selected="true"] p { color: white; font-weight: 700; }

/* ---------- hero banner */
.pw-hero {
  position: relative; overflow: hidden; border-radius: 18px; padding: 1.6rem 1.8rem 1.4rem 1.8rem;
  margin-bottom: 1.1rem; border: 1px solid var(--f1-line);
  background: linear-gradient(110deg, #1a0606 0%, #15151E 45%, #101018 100%);
  box-shadow: 0 10px 40px rgba(0,0,0,.45), inset 0 1px 0 rgba(255,255,255,.04);
  animation: f1-rise .7s cubic-bezier(.2,.8,.2,1) both;
}
.pw-hero::before {                               /* speed lines streaming past */
  content: ""; position: absolute; inset: 0; pointer-events: none; opacity: .55;
  background: repeating-linear-gradient(100deg, transparent 0 46px, rgba(225,6,0,.22) 46px 48px, transparent 48px 120px);
  background-size: 240px 100%; animation: f1-speed 1.6s linear infinite;
  mask-image: linear-gradient(90deg, transparent 0%, black 55%, black 100%);
  -webkit-mask-image: linear-gradient(90deg, transparent 0%, black 55%, black 100%);
}
.pw-hero::after {                                /* chequered strip along the bottom */
  content: ""; position: absolute; left: 0; right: 0; bottom: 0; height: 8px; opacity: .85;
  background:
    conic-gradient(#fff 25%, #111 0 50%, #fff 0 75%, #111 0) 0 0 / 16px 16px;
  animation: f1-flag 2.4s linear infinite;
}
.pw-hero .kicker { position: relative; color: var(--f1-red); font-weight: 700; letter-spacing: .25em;
  text-transform: uppercase; font-size: .78rem; }
.pw-hero h1 { position: relative; margin: .15rem 0 .25rem 0; padding: 0; font-weight: 900; font-style: italic;
  text-transform: uppercase; font-size: clamp(1.6rem, 3vw, 2.5rem); line-height: 1.05; color: var(--f1-text);
  letter-spacing: .01em; }
.pw-hero h1 span { color: var(--f1-red); }
.pw-hero p { position: relative; color: var(--f1-muted); margin: 0 0 .5rem 0; max-width: calc(100% - 230px); }
.pw-hero { padding-bottom: 1.8rem !important; }
.pw-lights { position: absolute; right: 1.6rem; top: 1.4rem; display: flex; gap: .45rem; padding: .45rem .55rem;
  background: #07070a; border-radius: 10px; border: 1px solid #23232e; z-index: 1; }
.pw-lights i { width: 16px; height: 16px; border-radius: 50%; background: #2a0b0b; display: block;
  animation: f1-light 6s infinite; }
.pw-lights i:nth-child(2) { animation-delay: .5s; } .pw-lights i:nth-child(3) { animation-delay: 1s; }
.pw-lights i:nth-child(4) { animation-delay: 1.5s; } .pw-lights i:nth-child(5) { animation-delay: 2s; }
.pw-car { position: absolute; bottom: 12px; left: -80px; font-size: 1.6rem; filter: drop-shadow(0 0 6px rgba(225,6,0,.8));
  animation: f1-drive 7s cubic-bezier(.6,0,.3,1) infinite; transform: scaleX(-1); }
@media (max-width: 800px) { .pw-lights { display: none; } }

/* ---------- example question chips */
.st-key-chips button {
  border-radius: 999px !important; border: 1px solid var(--f1-line) !important; background: var(--f1-panel) !important;
  color: var(--f1-text) !important; font-size: .85rem !important; padding: .25rem .9rem !important; min-height: 0 !important;
  transition: transform .2s, border-color .2s, box-shadow .2s !important;
}
.st-key-chips button:hover { transform: translateY(-2px); border-color: var(--f1-red) !important;
  box-shadow: 0 6px 18px rgba(225,6,0,.25); }
.st-key-chips [data-testid="stHorizontalBlock"] { flex-wrap: wrap; gap: .45rem; }
.st-key-chips [data-testid="stColumn"] { width: auto !important; flex: 0 0 auto !important; min-width: 0 !important; }

/* ---------- chat */
[data-testid="stChatMessage"] {
  background: transparent; animation: f1-slide .45s cubic-bezier(.2,.8,.2,1) both; padding: .5rem 0;
}
[data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) > div:last-child,
[data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-user"]) > div:last-child {
  background: linear-gradient(90deg, rgba(225,6,0,.16), rgba(225,6,0,.04)); border: 1px solid rgba(225,6,0,.35);
  border-radius: 4px 14px 14px 14px; padding: .55rem .95rem; flex: 0 1 auto; font-weight: 600;
}
[data-testid="stChatMessageAvatarUser"], [data-testid="stChatMessageAvatarAssistant"],
[data-testid="stChatMessage"] > div:first-child img, [data-testid="stChatMessage"] > div:first-child > div {
  border-radius: 10px;
}
[data-testid="stChatInput"] { border-radius: 14px !important; border: 1px solid var(--f1-line) !important;
  background: var(--f1-panel) !important; transition: border-color .25s, box-shadow .25s; }
[data-testid="stChatInput"]:focus-within { border-color: var(--f1-red) !important;
  box-shadow: 0 0 0 3px rgba(225,6,0,.18), 0 0 24px rgba(225,6,0,.22) !important; }
[data-testid="stChatInputSubmitButton"] { background: var(--f1-red) !important; border-radius: 10px !important; }
[data-testid="stChatInputSubmitButton"] svg { color: white !important; fill: white !important; }
[data-testid="stBottomBlockContainer"], [data-testid="stBottom"] > div { background: transparent !important; }
[data-testid="stBottom"] { background: linear-gradient(180deg, transparent, var(--f1-ink) 40%) !important; }

/* model answer cards */
[class*="st-key-answer_card_"] {
  position: relative; background: linear-gradient(180deg, var(--f1-panel2), var(--f1-panel));
  border: 1px solid var(--f1-line); border-radius: 14px; padding: 1rem 1.1rem 1.1rem 1.1rem; overflow: hidden;
  transition: transform .25s, box-shadow .25s, border-color .25s; animation: f1-rise .55s cubic-bezier(.2,.8,.2,1) both;
}
[class*="st-key-answer_card_"]::before { content: ""; position: absolute; left: 0; top: 0; height: 3px; width: 100%;
  background: linear-gradient(90deg, var(--f1-red), #ff6a3d, transparent); transform-origin: left;
  animation: f1-sweep .9s cubic-bezier(.2,.8,.2,1) both; }
[class*="st-key-answer_card_"]:hover { transform: translateY(-3px); border-color: rgba(225,6,0,.55);
  box-shadow: 0 14px 34px rgba(0,0,0,.45), 0 0 0 1px rgba(225,6,0,.2); }
[class*="st-key-answer_card_1"] { animation-delay: .12s; }
[class*="st-key-answer_card_1"]::before { background: linear-gradient(90deg, #00A3E0, #6fd3ff, transparent); }
.pw-model { display: flex; align-items: center; gap: .55rem; margin-bottom: .35rem; }
.pw-model .badge { font-size: .68rem; font-weight: 700; letter-spacing: .12em; text-transform: uppercase;
  background: var(--f1-red); color: white; padding: .12rem .5rem; border-radius: 4px; font-style: italic; }
.pw-model .badge.b { background: #00A3E0; }
.pw-model .name { font-weight: 700; font-size: 1.05rem; color: var(--f1-text); }
.pw-model code { font-size: .72rem; color: var(--f1-muted); background: #0d0d13; border: 1px solid var(--f1-line); }
.pw-telemetry { display: flex; gap: .45rem; flex-wrap: wrap; margin: .2rem 0 .3rem 0; }
.pw-telemetry span { font-size: .72rem; color: var(--f1-muted); border: 1px solid var(--f1-line); border-radius: 999px;
  padding: .05rem .55rem; background: #0e0e14; font-variant-numeric: tabular-nums; }
.pw-telemetry span b { color: var(--f1-text); font-weight: 600; }

/* follow-up memory strip */
.pw-memstrip { display: flex; flex-wrap: wrap; gap: .35rem; align-items: center; margin: .1rem 0 .55rem 0;
  font-size: .8rem; color: var(--f1-muted); }
.pw-memstrip .tag { border-radius: 999px; padding: .05rem .6rem; border: 1px solid var(--f1-line); background: #101017; }
.pw-memstrip .tag.kept { border-color: rgba(0,163,224,.55); color: #8fd8ff; }
.pw-memstrip .tag.new { border-color: rgba(0,210,106,.55); color: #7af0b0; }
.pw-memstrip .lbl { text-transform: uppercase; letter-spacing: .12em; font-size: .68rem; font-weight: 700; }

/* refusal / clarify / prediction-turn banners: a coloured flag waving above the message */
[class*="st-key-flag_"] { border-radius: 12px; padding: .75rem 1rem .4rem 1rem; border: 1px solid var(--f1-line);
  background: var(--f1-panel); animation: f1-rise .5s both; }
[class*="st-key-flag_yellow"] { border-color: rgba(255,194,61,.5); background: linear-gradient(90deg, rgba(255,194,61,.09), var(--f1-panel) 40%); }
[class*="st-key-flag_blue"] { border-color: rgba(0,163,224,.5); background: linear-gradient(90deg, rgba(0,163,224,.09), var(--f1-panel) 40%); }
[class*="st-key-flag_chequered"] { border-color: rgba(255,255,255,.3); background: linear-gradient(90deg, rgba(255,255,255,.06), var(--f1-panel) 40%); }
.pw-flag { display: flex; gap: .7rem; align-items: center; }
.pw-flag .flag { flex: 0 0 auto; width: 30px; height: 20px; border-radius: 3px;
  animation: f1-wave 1.4s ease-in-out infinite; transform-origin: left center; }
.pw-flag.yellow .flag { background: var(--f1-gold); box-shadow: 0 0 14px rgba(255,194,61,.6); }
.pw-flag.blue .flag { background: #00A3E0; box-shadow: 0 0 14px rgba(0,163,224,.6); }
.pw-flag.chequered .flag { background: conic-gradient(#fff 25%, #111 0 50%, #fff 0 75%, #111 0) 0 0 / 10px 10px;
  box-shadow: 0 0 14px rgba(255,255,255,.35); }
.pw-flag .title { font-weight: 700; text-transform: uppercase; letter-spacing: .1em; font-size: .75rem; color: var(--f1-muted); }

/* ---------- expanders, tables, code, metrics */
[data-testid="stExpander"] details { border: 1px solid var(--f1-line) !important; border-radius: 12px !important;
  background: rgba(21,21,30,.75); transition: border-color .25s; }
[data-testid="stExpander"] details:hover { border-color: rgba(225,6,0,.45) !important; }
[data-testid="stExpander"] summary p { font-weight: 600; }
[data-testid="stExpander"] summary svg { color: var(--f1-red); }
[data-testid="stExpander"] details[open] > div { animation: f1-fade .4s both; }
[data-testid="stMetric"] { background: linear-gradient(180deg, var(--f1-panel2), var(--f1-panel)); border: 1px solid var(--f1-line);
  border-left: 3px solid var(--f1-red); border-radius: 12px; padding: .65rem .9rem; animation: f1-rise .5s both; }
[data-testid="stMetricLabel"] p { text-transform: uppercase; letter-spacing: .1em; font-size: .72rem !important; color: var(--f1-muted); }
[data-testid="stMetricValue"] { font-weight: 900; font-style: italic; }
.stCode, [data-testid="stCode"] pre { border-radius: 10px !important; border: 1px solid var(--f1-line); }
[data-testid="stTable"] table { font-size: .85rem; }
[data-testid="stTable"] td, [data-testid="stTable"] th { border-color: var(--f1-line) !important; }
[data-testid="stAlert"] { border-radius: 12px; animation: f1-fade .4s both; }
[data-testid="stTabs"] [role="tab"][aria-selected="true"] { color: var(--f1-red); }
[data-testid="stGraphVizChart"] { background: radial-gradient(circle at 50% 40%, #191925, #101017);
  border: 1px solid var(--f1-line); border-radius: 14px; padding: .4rem; }
[data-testid="stImage"] img, [data-testid="stPyplot"] img { border-radius: 12px; }

/* ---------- buttons */
.stButton > button, .stFormSubmitButton > button { border-radius: 10px; font-weight: 600; letter-spacing: .02em;
  transition: transform .15s, box-shadow .25s, border-color .25s; position: relative; overflow: hidden; }
.stButton > button:hover { transform: translateY(-1px); border-color: var(--f1-red); }
.stButton > button[kind="primary"], .stButton > button[data-testid="stBaseButton-primary"] {
  background: linear-gradient(90deg, #E10600, #ff3b1f); border: none; text-transform: uppercase; font-weight: 900;
  font-style: italic; letter-spacing: .12em; padding: .55rem 2.2rem; box-shadow: 0 8px 24px rgba(225,6,0,.35); }
.stButton > button[data-testid="stBaseButton-primary"]::after {   /* light sweep */
  content: ""; position: absolute; top: 0; left: -60%; width: 40%; height: 100%;
  background: linear-gradient(100deg, transparent, rgba(255,255,255,.45), transparent); animation: f1-shine 2.8s ease-in-out infinite; }
.stButton > button[data-testid="stBaseButton-primary"]:hover { box-shadow: 0 10px 30px rgba(225,6,0,.55); }

/* ---------- loading: a car crossing the line instead of a bare spinner */
[data-testid="stSpinner"] { position: relative; padding: .3rem 0 1.4rem 0; }
[data-testid="stSpinner"]::after { content: "🏎️"; position: absolute; left: 0; bottom: 0; font-size: 1.2rem;
  transform: scaleX(-1); animation: f1-spin-car 1.6s ease-in-out infinite; }
[data-testid="stSpinner"]::before { content: ""; position: absolute; left: 0; right: 0; bottom: .35rem; height: 2px;
  background: repeating-linear-gradient(90deg, var(--f1-line) 0 14px, transparent 14px 24px); }

/* ---------- prediction inputs: gray = values the user did not supply (meaning unchanged, dark-theme colours) */
[class*="st-key-fbox_"] { background: var(--f1-panel); border: 1px solid var(--f1-line); border-radius: 12px;
  padding: .55rem .75rem .2rem .75rem; transition: border-color .25s, box-shadow .25s; }
[class*="st-key-fbox_set_"] { border-left: 3px solid var(--f1-red); box-shadow: 0 0 0 1px rgba(225,6,0,.12); }
[class*="st-key-fbox_default_"] { border-left: 3px solid #4a4a5c; }
[class*="st-key-fbox_default_"] input { color: #8a8f98 !important; font-style: italic; }
[class*="st-key-fbox_default_"] label p { color: #8a8f98 !important; }
[class*="st-key-fbox_default_"] [data-testid="stCheckbox"] p { color: #8a8f98 !important; }
[class*="st-key-fbox_"]:hover { border-color: rgba(225,6,0,.45); }
.small-note { color: var(--f1-muted); font-size: 0.85rem; }

/* section headings */
.pw-section { display: flex; align-items: center; gap: .6rem; margin: 1.2rem 0 .5rem 0; }
.pw-section .bar { width: 5px; height: 1.3rem; background: var(--f1-red); border-radius: 2px; transform: skewX(-14deg); }
.pw-section .t { font-weight: 900; font-style: italic; text-transform: uppercase; letter-spacing: .06em; font-size: 1.15rem; }

/* ---------- prediction result: gauge + podium */
.pw-result { display: grid; grid-template-columns: 250px 1fr; gap: 1.4rem; align-items: center;
  background: linear-gradient(120deg, #1b0707, var(--f1-panel) 50%); border: 1px solid var(--f1-line);
  border-radius: 18px; padding: 1.2rem 1.4rem; animation: f1-rise .6s both; position: relative; overflow: hidden; }
.pw-result.win { border-color: rgba(255,194,61,.55); box-shadow: 0 0 40px rgba(255,194,61,.12); }
.pw-gauge { position: relative; width: 230px; height: 140px; }
.pw-gauge svg { width: 230px; height: 140px; }
.pw-gauge .arc { fill: none; stroke-width: 18; stroke-linecap: round; }
.pw-gauge .val { stroke-dasharray: 100; stroke-dashoffset: 100; animation: f1-gauge 1.6s cubic-bezier(.2,.8,.2,1) .2s forwards; }
.pw-gauge .num { position: absolute; left: 0; right: 0; top: 64px; text-align: center; font-weight: 900; font-style: italic;
  font-size: 2.3rem; color: var(--f1-text); font-variant-numeric: tabular-nums; }
.pw-gauge .num small { font-size: 1rem; color: var(--f1-muted); }
.pw-gauge .cap { position: absolute; left: 0; right: 0; top: 116px; text-align: center; font-size: .64rem; letter-spacing: .1em; white-space: nowrap;
  text-transform: uppercase; color: var(--f1-muted); }
.pw-verdict .who { color: var(--f1-muted); text-transform: uppercase; letter-spacing: .14em; font-size: .78rem; font-weight: 700; }
.pw-verdict .big { font-weight: 900; font-style: italic; text-transform: uppercase; font-size: clamp(1.6rem, 3.2vw, 2.6rem);
  line-height: 1.05; margin: .15rem 0 .35rem 0; }
.pw-verdict .big.win { background: linear-gradient(90deg, #FFC23D, #fff1c4, #FFC23D); background-size: 200% 100%;
  -webkit-background-clip: text; background-clip: text; color: transparent; animation: f1-gold 2.5s linear infinite; }
.pw-verdict .big.lose { color: var(--f1-text); }
.pw-verdict .meta { color: var(--f1-muted); font-size: .9rem; }
.pw-verdict .meta b { color: var(--f1-text); }
.pw-podium { display: flex; align-items: flex-end; gap: 6px; height: 74px; margin-top: .6rem; }
.pw-podium div { width: 46px; border-radius: 6px 6px 0 0; display: grid; place-items: start center; padding-top: 4px;
  font-weight: 900; font-style: italic; color: #111; transform-origin: bottom; animation: f1-grow .8s cubic-bezier(.2,.8,.2,1) both; }
.pw-podium .p1 { height: 72px; background: linear-gradient(#FFD86B, #C99A1A); animation-delay: .5s; }
.pw-podium .p2 { height: 54px; background: linear-gradient(#E6E6EE, #9a9aa8); animation-delay: .35s; }
.pw-podium .p3 { height: 40px; background: linear-gradient(#E8A06A, #9b5a2a); animation-delay: .65s; }
.pw-podium.off div { filter: grayscale(1) brightness(.45); }
.pw-confetti { position: absolute; inset: 0; pointer-events: none; overflow: hidden; }
.pw-confetti i { position: absolute; top: -12px; width: 7px; height: 12px; opacity: .9; animation: f1-confetti 3.2s linear infinite; }

/* ---------- keyframes */
@keyframes f1-rise { from { opacity: 0; transform: translateY(14px); } to { opacity: 1; transform: none; } }
@keyframes f1-slide { from { opacity: 0; transform: translateX(-16px); } to { opacity: 1; transform: none; } }
@keyframes f1-fade { from { opacity: 0; } to { opacity: 1; } }
@keyframes f1-sweep { from { transform: scaleX(0); } to { transform: scaleX(1); } }
@keyframes f1-speed { from { background-position: 0 0; } to { background-position: -240px 0; } }
@keyframes f1-flag { from { background-position: 0 0; } to { background-position: -32px 0; } }
@keyframes f1-stripe { from { background-position: 0 0; } to { background-position: 0 -300%; } }
@keyframes f1-pulse { 0%, 100% { box-shadow: 0 0 12px rgba(225,6,0,.35); } 50% { box-shadow: 0 0 26px rgba(225,6,0,.75); } }
@keyframes f1-light {
  0%, 4% { background: #2a0b0b; box-shadow: none; }
  6%, 55% { background: #ff1a10; box-shadow: 0 0 12px #ff1a10, 0 0 22px rgba(255,26,16,.6); }
  57%, 100% { background: #2a0b0b; box-shadow: none; }
}
@keyframes f1-drive { 0%, 45% { left: -80px; } 75%, 100% { left: calc(100% + 80px); } }
@keyframes f1-shine { 0% { left: -60%; } 55%, 100% { left: 130%; } }
@keyframes f1-spin-car { 0% { left: 0; } 50% { left: calc(100% - 2rem); } 100% { left: 0; } }
@keyframes f1-wave { 0%, 100% { transform: skewY(0); } 50% { transform: skewY(-6deg) scaleX(.95); } }
@keyframes f1-gauge { to { stroke-dashoffset: var(--off); } }
@keyframes f1-grow { from { transform: scaleY(0); } to { transform: scaleY(1); } }
@keyframes f1-gold { from { background-position: 0 0; } to { background-position: 200% 0; } }
@keyframes f1-confetti { 0% { transform: translateY(0) rotate(0); } 100% { transform: translateY(260px) rotate(540deg); opacity: 0; } }
@keyframes f1-count { from { --pw-n: 0; } }
@property --pw-n { syntax: '<integer>'; initial-value: 0; inherits: false; }
.pw-count { animation: f1-count 1.6s cubic-bezier(.2,.8,.2,1) .2s both; counter-reset: pwn var(--pw-n); }
.pw-count::before { content: counter(pwn); }

@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after { animation-duration: .001s !important; animation-iteration-count: 1 !important;
    transition: none !important; }
}

/* ---------- page-load intro: lights, then a big car races out */
.stApp:has(.pw-intro) [data-testid="stMain"] { z-index: 1000; }
.pw-intro { position: fixed; inset: 0; z-index: 99999; pointer-events: none; overflow: hidden;
  background: radial-gradient(ellipse at 50% 60%, #1a0505 0%, #07070a 70%);
  animation: f1-curtain 3.6s ease-in forwards; }
.pw-intro-lights { position: absolute; left: 50%; top: 22%; transform: translateX(-50%); display: flex; gap: 1.1rem;
  padding: 1rem 1.3rem; background: #050507; border: 2px solid #22222c; border-radius: 16px;
  box-shadow: 0 20px 60px rgba(0,0,0,.7); animation: f1-lightsbox 3.6s forwards; }
.pw-intro-lights i { width: 46px; height: 46px; border-radius: 50%; background: #2a0b0b; display: block;
  animation: f1-introlight 3.6s forwards; }
.pw-intro-go { position: absolute; left: 0; right: 0; top: 38%; text-align: center; font-weight: 900; font-style: italic;
  font-size: clamp(2rem, 6vw, 4.5rem); letter-spacing: .08em; color: #fff; opacity: 0;
  text-shadow: 0 0 30px rgba(225,6,0,.9); animation: f1-go 3.6s forwards; }
.pw-intro-car { position: absolute; top: 50%; left: 0; width: 78vw; max-width: 1100px; transform: translateX(-110%);
  animation: f1-introcar 3.6s cubic-bezier(.55,0,.25,1) forwards; }
.pw-intro-car svg { width: 100%; height: auto; filter: drop-shadow(0 18px 30px rgba(0,0,0,.8)) drop-shadow(0 0 24px rgba(225,6,0,.55)); }
.pw-intro-streaks b { position: absolute; left: 110%; height: 3px; border-radius: 3px; opacity: 0;
  background: linear-gradient(90deg, transparent, rgba(255,255,255,.85), rgba(225,6,0,.9));
  animation: f1-streak .9s ease-out forwards; }
.pw-intro-flag { position: absolute; left: 0; right: 0; bottom: 0; height: 26px; opacity: .8;
  background: conic-gradient(#fff 25%, #111 0 50%, #fff 0 75%, #111 0) 0 0 / 26px 26px; animation: f1-flag 1s linear infinite; }
@keyframes f1-introlight {
  0% { background: #2a0b0b; box-shadow: none; }
  3%, 48% { background: #ff1a10; box-shadow: 0 0 22px #ff1a10, 0 0 50px rgba(255,26,16,.7); }
  50%, 100% { background: #2a0b0b; box-shadow: none; }
}
@keyframes f1-lightsbox { 0%, 55% { opacity: 1; } 70%, 100% { opacity: 0; transform: translateX(-50%) translateY(-30px); } }
@keyframes f1-go { 0%, 47% { opacity: 0; transform: scale(.6); } 52% { opacity: 1; transform: scale(1.08); }
  62% { opacity: 1; transform: scale(1); } 72%, 100% { opacity: 0; transform: scale(1.4); } }
@keyframes f1-introcar { 0%, 46% { transform: translateX(-110%) skewX(0); }
  60% { transform: translateX(20vw) skewX(-4deg); } 64% { transform: translateX(22vw) skewX(0) translateY(-2px); }
  80%, 100% { transform: translateX(150vw) skewX(-8deg); } }
@keyframes f1-streak { from { opacity: .9; transform: translateX(0); } to { opacity: 0; transform: translateX(-250vw); } }
@keyframes f1-curtain { 0%, 78% { opacity: 1; visibility: visible; } 100% { opacity: 0; visibility: hidden; } }

/* ---------- F1 backdrop */
.pw-bg { position: fixed; inset: 0; z-index: 0; pointer-events: none; overflow: hidden; }
.pw-bg-track { position: absolute; inset: 0; width: 100%; height: 100%; opacity: .7; }
.pw-bg-line { stroke-dasharray: 260 2600; animation: f1-lap 14s linear infinite; }
.pw-bg-chk { position: absolute; right: -60px; top: -60px; width: 260px; height: 260px; opacity: .07; transform: rotate(18deg);
  background: conic-gradient(#fff 25%, transparent 0 50%, #fff 0 75%, transparent 0) 0 0 / 40px 40px; }
.pw-bg-car { position: absolute; width: 300px; opacity: .10; }
.pw-bg-car.a { right: 4%; bottom: 6%; transform: rotate(-4deg); }
.pw-bg-car.b { left: 22%; top: 12%; width: 220px; opacity: .06; transform: scaleX(-1) rotate(-3deg); }
[data-testid="stMain"], [data-testid="stBottom"] { position: relative; z-index: 1; }
[data-testid="stSidebar"] { z-index: 3; }
@keyframes f1-lap { from { stroke-dashoffset: 2860; } to { stroke-dashoffset: 0; } }

/* hero car (SVG) */
.pw-hero .pw-svgcar { position: absolute; bottom: 4px; left: -170px; width: 110px; z-index: 1;
  filter: drop-shadow(0 4px 10px rgba(225,6,0,.6)); animation: f1-drive2 7s cubic-bezier(.6,0,.3,1) infinite; }
@keyframes f1-drive2 { 0%, 45% { left: -170px; } 75%, 100% { left: calc(100% + 170px); } }
.pw-hero .pw-herocar { position: absolute; right: 1.4rem; bottom: 16px; width: 210px; opacity: .9; z-index: 0;
  filter: drop-shadow(0 6px 16px rgba(0,0,0,.6)); animation: f1-idle .18s ease-in-out infinite alternate; }
@keyframes f1-idle { from { transform: translateY(0); } to { transform: translateY(-1px); } }
@media (max-width: 1000px) { .pw-hero .pw-herocar { display: none; } }

/* icon strip */
.pw-icons { position: relative; display: flex; flex-wrap: wrap; gap: .45rem; margin-top: .35rem; z-index: 2; }
.pw-icons span { display: inline-flex; align-items: center; gap: .35rem; font-size: .78rem; color: var(--f1-text);
  background: rgba(10,10,15,.65); border: 1px solid var(--f1-line); border-radius: 999px; padding: .12rem .65rem .12rem .3rem;
  animation: f1-rise .5s both; }
.pw-icons span:nth-child(2) { animation-delay: .06s; } .pw-icons span:nth-child(3) { animation-delay: .12s; }
.pw-icons span:nth-child(4) { animation-delay: .18s; } .pw-icons span:nth-child(5) { animation-delay: .24s; }
.pw-icons span:nth-child(6) { animation-delay: .30s; }
.pw-icons i { font-style: normal; width: 1.45rem; height: 1.45rem; display: grid; place-items: center; border-radius: 50%;
  background: rgba(225,6,0,.18); font-size: .85rem; }
.pw-section .ic { font-size: 1.15rem; }

</style>
"""


def _flat(h):
    """One line of HTML: indented or blank lines would otherwise turn into Markdown code blocks."""
    return ''.join(line.strip() for line in h.splitlines())


# An original side-view F1 car silhouette (not any team's livery).
CAR_SVG = ("<svg class='{cls}' viewBox='0 0 260 70' xmlns='http://www.w3.org/2000/svg'>"
           "<g transform='translate(260 0) scale(-1 1)'>"   # nose on the right: drives left to right
           "<path d='M8 44 L30 44 L34 36 L70 34 L96 26 L118 24 L128 14 L140 14 L146 24 L176 26 L206 30 "
           "L214 18 L246 16 L248 22 L226 24 L224 40 L232 46 L8 50 Z' fill='{body}'/>"
           "<path d='M4 50 L40 50 L40 54 L2 54 Z' fill='{body}'/>"
           "<path d='M124 24 Q134 10 150 22' stroke='#111' stroke-width='3' fill='none'/>"
           "<circle cx='136' cy='19' r='5' fill='#FFC23D'/>"
           "<path d='M96 30 L176 30' stroke='rgba(255,255,255,.55)' stroke-width='2'/>"
           "<circle cx='60' cy='50' r='15' fill='#0d0d0d' stroke='#333' stroke-width='3'/>"
           "<circle cx='60' cy='50' r='5' fill='{rim}'/>"
           "<circle cx='206' cy='50' r='16' fill='#0d0d0d' stroke='#333' stroke-width='3'/>"
           "<circle cx='206' cy='50' r='5' fill='{rim}'/></g></svg>")


def car(cls='pw-svgcar', body='#E10600', rim='#FFC23D'):
    return CAR_SVG.format(cls=cls, body=body, rim=rim)


# An invented circuit (not a real track), drawn once as a fixed page background with a glowing car lapping it.
TRACK = ("M120 520 C 80 420, 140 330, 260 330 L 520 330 C 600 330, 620 250, 560 210 L 470 150 "
         "C 430 120, 470 60, 540 70 L 900 110 C 1010 122, 1060 200, 1000 270 L 930 350 "
         "C 890 400, 940 450, 1010 460 L 1180 480 C 1260 490, 1270 600, 1190 620 L 300 660 "
         "C 200 665, 150 600, 120 520 Z")


def background():
    """Fixed, non-interactive F1 backdrop behind everything: circuit map, racing line, lapping car, chequered
    corner and two parked car silhouettes."""
    body = f"""<div class='pw-bg' aria-hidden='true'>
      <svg class='pw-bg-track' viewBox='0 0 1400 760' preserveAspectRatio='xMidYMid slice'>
        <defs>
          <filter id='pwglow'><feGaussianBlur stdDeviation='4' result='b'/><feMerge><feMergeNode in='b'/><feMergeNode in='SourceGraphic'/></feMerge></filter>
          <pattern id='pwchk' width='24' height='24' patternUnits='userSpaceOnUse'><rect width='12' height='12' fill='#fff'/><rect x='12' y='12' width='12' height='12' fill='#fff'/></pattern>
        </defs>
        <path d='{TRACK}' fill='none' stroke='#1e1e2a' stroke-width='34' stroke-linejoin='round'/>
        <path d='{TRACK}' fill='none' stroke='#2b2b3a' stroke-width='2' stroke-dasharray='18 14'/>
        <path class='pw-bg-line' d='{TRACK}' fill='none' stroke='#E10600' stroke-width='3' filter='url(#pwglow)'/>
        <rect x='292' y='640' width='12' height='40' fill='url(#pwchk)' opacity='.6'/>
        <g filter='url(#pwglow)'>
          <circle r='9' fill='#FFC23D'><animateMotion dur='14s' repeatCount='indefinite' rotate='auto' path='{TRACK}'/></circle>
          <circle r='7' fill='#00A3E0'><animateMotion dur='14s' begin='-1.1s' repeatCount='indefinite' path='{TRACK}'/></circle>
          <circle r='7' fill='#E10600'><animateMotion dur='14s' begin='-2.3s' repeatCount='indefinite' path='{TRACK}'/></circle>
        </g>
        <text x='1180' y='720' fill='#2b2b3a' font-size='22' font-weight='900' font-style='italic' letter-spacing='6'>PIT WALL CIRCUIT</text>
      </svg>
      <div class='pw-bg-chk'></div>
      {car('pw-bg-car a', '#E10600', '#FFC23D')}
      {car('pw-bg-car b', '#00A3E0', '#ffffff')}
    </div>"""
    st.markdown(_flat(body), unsafe_allow_html=True)


def chip_icons():
    return ['🏆', '🔁', '🏁', '⚔️', '🔮']


FEATURE_ICONS = {'grid_pos': '🚦', 'pitlane_start': '🛠️', 'quali_gap_pct': '⏱️', 'grid_minus_quali': '↕️',
                 'drv_podium_5': '🏆', 'drv_finish_5': '🏁', 'drv_starts': '🧑‍✈️', 'con_podium_5': '🥇',
                 'con_mech_10': '🔧', 'drv_rank_before': '📈', 'con_rank_before': '🏭', 'home_race': '🏠'}


def icon_strip(items):
    pills = ''.join(f"<span><i>{i}</i>{html.escape(t)}</span>" for i, t in items)
    st.markdown(f"<div class='pw-icons'>{pills}</div>", unsafe_allow_html=True)



def intro():
    """Once per browser session: start lights, then a big F1 car races across the screen and the curtain lifts."""
    lights = ''.join(f"<i style='animation-delay:{0.25 + k * 0.28:.2f}s'></i>" for k in range(5))
    streaks = ''.join(f"<b style='top:{12 + k * 9}%;animation-delay:{1.55 + (k % 4) * 0.05:.2f}s;width:{30 + (k * 13) % 40}vw'></b>"
                      for k in range(9))
    body = f"""<div class='pw-intro' aria-hidden='true'>
      <div class='pw-intro-lights'>{lights}</div>
      <div class='pw-intro-go'>LIGHTS OUT</div>
      <div class='pw-intro-streaks'>{streaks}</div>
      <div class='pw-intro-car'>{car('pw-introsvg', '#E10600', '#FFC23D')}</div>
      <div class='pw-intro-flag'></div>
    </div>"""
    st.markdown(_flat(body), unsafe_allow_html=True)


def inject():
    st.markdown(CSS, unsafe_allow_html=True)


def brand():
    st.markdown("<div class='pw-brand'><div class='logo'>PW</div><div><div class='name'>Pit Wall</div>"
                "<div class='sub'>F1 Graph-RAG · Milestone 3</div></div></div>", unsafe_allow_html=True)


def hero(kicker, title_html, sub, icons=None):
    strip = ''
    if icons:
        strip = "<div class='pw-icons'>" + ''.join(f"<span><i>{i}</i>{html.escape(t)}</span>" for i, t in icons) + "</div>"
    body = f"""<div class='pw-hero'>
      <div class='pw-lights'><i></i><i></i><i></i><i></i><i></i></div>
      <div class='kicker'>{kicker}</div><h1>{title_html}</h1><p>{sub}</p>
      {car()}{car('pw-herocar', '#E10600', '#FFC23D')}{strip}</div>"""
    st.markdown(_flat(body), unsafe_allow_html=True)


def section(title, icon=''):
    st.markdown(f"<div class='pw-section'><div class='bar'></div><span class='ic'>{icon}</span><div class='t'>{html.escape(title)}</div></div>",
                unsafe_allow_html=True)


def model_header(label, model_id, slot):
    badge = 'Car 1' if slot == 0 else 'Car 2'
    st.markdown(f"<div class='pw-model'><span class='badge{' b' if slot else ''}'>{badge}</span>"
                f"<span class='name'>🤖 {html.escape(label)}</span><code>{html.escape(model_id)}</code></div>",
                unsafe_allow_html=True)


def telemetry(items):
    """items: [(label, value)] shown as small pills under an answer."""
    icons = {'latency': '⏱️', 'tokens': '🔢', '': '💾'}
    pills = ''.join(f"<span>{icons.get(k, '')} {html.escape(k)} <b>{html.escape(str(v))}</b></span>" for k, v in items)
    st.markdown(f"<div class='pw-telemetry'>{pills}</div>", unsafe_allow_html=True)


def memory_strip(kept, new):
    k = ''.join(f"<span class='tag kept'>{html.escape(x)}</span>" for x in kept) or "<span class='tag'>nothing</span>"
    n = ''.join(f"<span class='tag new'>{html.escape(x)}</span>" for x in new) or "<span class='tag'>nothing</span>"
    st.markdown(f"<div class='pw-memstrip'><span class='lbl'>Follow-up · kept from memory</span>{k}"
                f"<span class='lbl'>· new in this message</span>{n}</div>", unsafe_allow_html=True)


def flag_open(kind, title):
    """Start of a coloured-flag banner (yellow = out of scope, blue = clarify, chequered = prediction)."""
    st.markdown(f"<div class='pw-flag {kind}'><div class='flag'></div><div class='title'>{html.escape(title)}</div></div>",
                unsafe_allow_html=True)


def prediction_banner(prob, podium, threshold, who, actual_text=None):
    pct = max(0.0, min(100.0, prob * 100))
    off = 100 - pct
    thr = max(0.0, min(1.0, threshold))
    # threshold tick on the semicircle (path from (20,120) to (210,120), radius 95, centre (115,120))
    import math
    ang = math.pi * (1 - thr)
    tx, ty = 115 + 95 * math.cos(ang), 120 - 95 * math.sin(ang)
    tx2, ty2 = 115 + 72 * math.cos(ang), 120 - 72 * math.sin(ang)
    colour = GOLD if podium else (RED if pct < 50 else '#FF8A3D')
    confetti = ''
    if podium:
        cols = ['#FFC23D', '#E10600', '#ffffff', '#00A3E0', '#00D26A']
        confetti = "<div class='pw-confetti'>" + ''.join(
            f"<i style='left:{(i * 37) % 100}%;background:{cols[i % 5]};animation-delay:{(i * 0.23) % 3:.2f}s;"
            f"animation-duration:{2.4 + (i % 4) * .4:.1f}s'></i>" for i in range(26)) + "</div>"
    big = ("PODIUM" if podium else "No podium")
    act = f"<div class='meta' style='margin-top:.35rem'>{actual_text}</div>" if actual_text else ''
    body = f"""<div class='pw-result {'win' if podium else ''}'>{confetti}
      <div class='pw-gauge'>
        <svg viewBox='0 0 230 140'>
          <defs><linearGradient id='pwg' x1='0' x2='1'><stop offset='0' stop-color='#E10600'/>
            <stop offset='.6' stop-color='#FF8A3D'/><stop offset='1' stop-color='{colour}'/></linearGradient></defs>
          <path class='arc' d='M20 120 A95 95 0 0 1 210 120' stroke='#262633'/>
          <path class='arc val' pathLength='100' d='M20 120 A95 95 0 0 1 210 120' stroke='url(#pwg)'
                style='--off:{off:.2f}'/>
          <line x1='{tx:.1f}' y1='{ty:.1f}' x2='{tx2:.1f}' y2='{ty2:.1f}' stroke='#ffffff' stroke-width='3' stroke-dasharray='4 3'/>
        </svg>
        <div class='num'><span class='pw-count' style='--pw-n:{round(pct)}'></span><small>%</small></div>
        <div class='cap'>podium chance · dashes = threshold</div>
      </div>
      <div class='pw-verdict'><div class='who'>{html.escape(who)}</div>
        <div class='big {'win' if podium else 'lose'}'>{big}</div>
        <div class='meta'>Model output <b>{prob * 100:.1f} %</b> against a decision threshold of <b>{threshold * 100:.0f} %</b>.</div>
        <div class='pw-podium {'' if podium else 'off'}'><div class='p2'>2</div><div class='p1'>1</div><div class='p3'>3</div></div>
        {act}
      </div></div>"""
    st.markdown(_flat(body), unsafe_allow_html=True)


def mpl_style():
    """Dark matplotlib defaults that match the page."""
    import matplotlib as mpl
    mpl.rcParams.update({
        'figure.facecolor': PANEL, 'axes.facecolor': PANEL, 'savefig.facecolor': PANEL,
        'axes.edgecolor': LINE, 'axes.labelcolor': MUTED, 'axes.titlecolor': TEXT, 'axes.titleweight': 'bold',
        'xtick.color': MUTED, 'ytick.color': TEXT, 'text.color': TEXT, 'grid.color': LINE,
        'axes.spines.top': False, 'axes.spines.right': False, 'axes.grid': True, 'axes.grid.axis': 'x',
        'grid.alpha': .6, 'axes.axisbelow': True, 'font.family': ['Titillium Web', 'DejaVu Sans'],
    })
