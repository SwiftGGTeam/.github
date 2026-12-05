#!/usr/bin/env python3
"""生成组织 README（profile/README.md）用的图片。

每张图先写成一个 HTML 页面，再用无头 Chrome 以 2 倍分辨率截图，
输出到上一级目录 profile/assets/，文件名与 README 中引用的一致。

用法：
    python3 gen.py                 # 重新生成全部图片
    python3 gen.py team footer     # 只生成指定的几张

需要本机安装 Google Chrome；可以用环境变量 CHROME 指定其他路径。
文字使用系统字体 SF Pro / 苹方，所以请在 macOS 上运行。
"""
import json, os, re, subprocess, sys, html, tempfile, time

W = os.path.dirname(os.path.abspath(__file__))   # 素材所在目录（本目录）
SRC = W
OUT = os.path.dirname(W)                         # profile/assets
TMP = tempfile.mkdtemp(prefix="swiftgg-readme-")
CHROME = os.environ.get("CHROME", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")

FONT_FACES = f"""
@font-face {{ font-family: 'Caslon'; src: url('file://{SRC}/fonts/libre-caslon-condensed/LibreCaslonCondensed[wght].ttf'); font-weight: 100 900; }}
"""
SANS = "'SF Pro Display', 'SF Pro Text', -apple-system, 'PingFang SC', sans-serif"
BASE_CSS = FONT_FACES + f"""
* {{ margin: 0; padding: 0; box-sizing: border-box; }}
html, body {{ width: {{w}}px; height: {{h}}px; overflow: hidden; }}
body {{ font-family: {SANS}; -webkit-font-smoothing: antialiased; }}
.tile {{ width: 100%; height: 100%; position: relative; overflow: hidden;
         display: flex; flex-direction: column; align-items: center; text-align: center; }}
.eyebrow {{ font-size: 17px; font-weight: 600; letter-spacing: .02em; }}
.h1 {{ font-size: 60px; font-weight: 600; letter-spacing: -.015em; line-height: 1.08; }}
.h2 {{ font-size: 40px; font-weight: 600; letter-spacing: -.01em; line-height: 1.1; }}
.sub {{ font-size: 24px; font-weight: 400; line-height: 1.35; }}
.sub-s {{ font-size: 19px; font-weight: 400; line-height: 1.4; }}
.pill {{ display: inline-block; font-size: 17px; font-weight: 500; padding: 11px 22px;
         border-radius: 980px; background: #0071e3; color: #fff; }}
.pill.ghost {{ background: transparent; color: #0071e3; box-shadow: inset 0 0 0 1.5px #0071e3; }}
.links {{ display: flex; gap: 14px; justify-content: center; }}
.link {{ font-size: 19px; color: #0066cc; }}
.dark .link {{ color: #2997ff; }}
"""


def logo(name):
    return f"file://{SRC}/logos/{name}"


def render(name, w, h, body, extra_css=""):
    css = BASE_CSS.replace("{w}", str(w)).replace("{h}", str(h)) + extra_css
    page = f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>{css}</style></head><body>{body}</body></html>"
    p = f"{TMP}/{name}.html"
    open(p, "w").write(page)
    out = f"{OUT}/{name}.png"
    if os.path.exists(out):
        os.remove(out)
    proc = subprocess.Popen([CHROME, "--headless=new", "--disable-gpu",
                    f"--user-data-dir={TMP}/prof", "--hide-scrollbars", "--allow-file-access-from-files",
                    f"--window-size={w},{h}", "--force-device-scale-factor=2",
                    "--default-background-color=00000000", "--virtual-time-budget=3000",
                    f"--screenshot={out}", f"file://{p}"],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    last = -1
    for _ in range(120):
        time.sleep(0.5)
        if os.path.exists(out):
            sz = os.path.getsize(out)
            if sz == last and sz > 0:
                break
            last = sz
    proc.kill(); proc.wait()
    print("rendered", out, os.path.exists(out))


# ---------------------------------------------------------------- LET'S VISION 2027
def lv27():
    mark = open(f"{W}/lv27-wordmark.svg").read()          # colourful hand-written wordmark
    mark = re.sub(r'class="[^"]*"', 'class="mark"', mark, count=1)
    logo_svg = open(f"{W}/lv27-logo.svg").read()      # nav logo (navy)
    logo_svg = re.sub(r'<svg\b', '<svg class="navlogo"', logo_svg, count=1)
    fl_before = '<svg class="fl fl-b" viewBox="0 0 20 48"><path d="M3 46C4 29 10 9 17 2C19 0 20 3 18 7C12 20 8 33 5 46C4 49 2 49 3 46Z"/></svg>'
    fl_after = '<svg class="fl fl-a" viewBox="0 0 76 30"><path d="M2 23C23 32 57 22 72 3C75 -1 76 1 74 5C61 27 27 36 4 28C0 26 0 22 2 23Z"/></svg>'
    stripe = "".join(f'<i style="background:{c}"></i>' for c in ["#ee9a3c", "#62a24a", "#b15c50", "#634272", "#3d74c4"])
    body = f"""
<div class="tile lv">
  <div class="top">{logo_svg}</div>
  <div class="markwrap">{mark}</div>
  <div class="center">
    <div class="eyebrow-lv">COMING SOON</div>
    <div class="headline">{fl_before}Only Here, AI Like This{fl_after}</div>
    <div class="meta"><b>March 27–28, 2027</b><span class="dot">·</span>Caohejing Conference Center, Shanghai</div>
    <div class="cta"><span class="pill lvpill">Learn More</span></div>
  </div>
  <div class="stripe">{stripe}</div>
</div>"""
    css = """
.lv { background: #f3f2ee; color: #152434; justify-content: center; }
.top { position: absolute; top: 26px; left: 34px; right: 34px; display: flex; justify-content: space-between; align-items: center; }
.navlogo { height: 26px; width: auto; }
.navlogo path, .navlogo g { fill: #152434; }
.tag { font-size: 13px; font-weight: 600; letter-spacing: .14em; color: #152434; opacity: .55; }
.markwrap { position: absolute; inset: 0; display: flex; align-items: center; justify-content: center; }
.mark { width: 620px; height: auto; opacity: .13; filter: grayscale(1) brightness(.9); transform: translateY(-4px); }
.wm-line { fill: none; stroke: #fff; stroke-linecap: round; stroke-linejoin: round; }
.center { position: relative; display: flex; flex-direction: column; align-items: center; margin-top: -6px; }
.eyebrow-lv { font-size: 14px; font-weight: 700; letter-spacing: .12em; margin-bottom: 14px; }
.headline { font-family: 'Caslon', 'Songti SC', serif; font-weight: 500; font-size: 84px; line-height: 1; letter-spacing: -.01em; position: relative; padding: 0 30px; }
.fl { position: absolute; }
.fl-b { width: 14px; left: 6px; top: 8px; fill: #32AF51; }
.fl-a { width: 60px; right: -36px; bottom: -14px; fill: #3588D4; }
.cn { font-family: 'Songti SC', serif; font-size: 24px; margin-top: 22px; font-weight: 500; }
.meta { font-size: 18px; margin-top: 30px; }
.meta.en { font-size: 15px; margin-top: 6px; opacity: .6; }
.dot { margin: 0 10px; opacity: .5; }
.cta { margin-top: 30px; display: flex; gap: 22px; align-items: center; }
.lvpill { background: #152434; }
.lvlink { font-size: 17px; color: #3d74c4; }
.stripe { position: absolute; left: 0; right: 0; bottom: 0; height: 14px; display: flex; }
.stripe i { flex: 1; }
"""
    render("01-letsvision-2027", 1000, 640, body, css)


# ---------------------------------------------------------------- SwiftGG hero
def hero():
    body = f"""
<div class="tile dark hero">
  <img class="bird" src="{logo('bird.png')}">
  <div class="h1 big">SwiftGG</div>
  <div class="sub grey">A non-profit community bridging Chinese developers and the Apple ecosystem.</div>
  <div class="stats">
    <div><b>100K+</b><span>developers at our events</span></div>
    <div><b>7,000+</b><span>hours of technical content</span></div>
    <div><b>Since 2014</b><span>translating the official Swift docs</span></div>
  </div>
  <div class="links"><span class="pill">Visit swiftgg.team</span></div>
</div>"""
    css = """
.hero { background: #000; color: #f5f5f7; justify-content: center; }
.bird { width: 92px; margin-bottom: 18px; }
.big { font-size: 72px; }
.grey { color: #f5f5f7; margin-top: 10px; }
.grey2 { color: #86868b; margin-top: 6px; }
.stats { display: flex; gap: 64px; margin: 40px 0 36px; }
.stats div { display: flex; flex-direction: column; gap: 6px; }
.stats b { font-size: 40px; font-weight: 600; letter-spacing: -.01em;
  background: linear-gradient(90deg, #2997ff, #a78bfa); -webkit-background-clip: text; color: transparent; }
.stats span { font-size: 15px; color: #86868b; }
"""
    render("02-swiftgg", 1000, 600, body, css)


# ---------------------------------------------------------------- Swift doc
def doc():
    body = f"""
<div class="tile docbg">
  <img class="swift" src="{logo('swift.png')}">
  <div class="h1">Swift 编程语言</div>
  <div class="sub">中文版，已更新至 Swift 6.4。</div>
  <div class="sub-s muted">Swift.org 官方推荐的《The Swift Programming Language》中文翻译。</div>
  <div class="links" style="margin-top:28px"><span class="pill">开始阅读</span></div>
  <div class="big64">6.4</div>
</div>"""
    css = """
.docbg { background: #f5f5f7; color: #1d1d1f; padding-top: 64px; }
.swift { width: 76px; border-radius: 18px; margin-bottom: 20px; }
.sub { margin-top: 10px; }
.muted { color: #6e6e73; margin-top: 6px; }
.big64 { position: absolute; bottom: -74px; font-size: 260px; font-weight: 700; letter-spacing: -.04em;
  background: linear-gradient(180deg, #f05138 0%, #f5f5f7 85%); -webkit-background-clip: text; color: transparent; opacity: .9; }
"""
    render("03-swift-doc", 1000, 600, body, css)


# ---------------------------------------------------------------- half tiles
def half(name, bg, fg, logo_file, logo_w, title, sub, cta, link_col=None, sub_col=None, logo_style=""):
    sub_col = sub_col or ("#86868b" if bg in ("#000", "#000000") else "#6e6e73")
    link_col = link_col or ("#2997ff" if bg in ("#000", "#000000") else "#0066cc")
    body = f"""
<div class="tile half" style="background:{bg};color:{fg}">
  <div class="h2">{title}</div>
  <div class="sub-s" style="color:{sub_col};margin-top:10px;padding:0 36px">{sub}</div>
  <div class="link" style="color:{link_col};margin-top:16px">{cta} ›</div>
  <div class="art"><img src="{logo(logo_file)}" style="width:{logo_w}px;{logo_style}"></div>
</div>"""
    css = """
.half { padding-top: 54px; }
.art { flex: 1; display: flex; align-items: center; justify-content: center; padding-bottom: 20px; }
"""
    render(name, 500, 500, body, css)


def halves():
    half("04a-wwdc-playground", "#ffffff", "#1d1d1f", "wwdc.png", 300,
         "WWDC.playground", "Watch WWDC together in person with the community, every June.", "Learn more")
    half("04b-atswift", "#f5f5f7", "#1d1d1f", "atswift.png", 290,
         "@Swift Conference", "The annual conference for Chinese-speaking Swift developers.", "Past events")
    half("05a-twine", "#000", "#f5f5f7", "bird.png", 190,
         "Twine", "Read Apple’s docs with the original and translation side by side.", "Add to browser")
    half("05b-wwdc-quick-look", "#f5f5f7", "#1d1d1f", "wwdc-quick-look.png", 200,
         "WWDC Quick Look", "Find anything in WWDC sessions with AI.", "Start searching")
    half("06a-xreality-zone", "#f5f5f7", "#1d1d1f", "twine.png", 200,
         "XReality.Zone", "Explore spatial computing and visionOS.", "Visit the XR lab")
    half("06b-lanyard", "#ffffff", "#1d1d1f", "lanyard.png", 180,
         "Lanyard", "A community and event platform for indie developers.", "Learn about Lanyard", logo_style="border-radius:40px")


# ---------------------------------------------------------------- team
def team():
    staff = json.load(open(f"{W}/team.json", encoding="utf-8"))   # 核心成员，按显示顺序
    cards = []
    for m in staff:
        role = (m.get("role_en") or "").split("/")[0].strip()
        cards.append(f"""<div class="m"><img src="file://{SRC}/{m['avatar']}"><b>{html.escape(m['name_en'])}</b>
<span>{html.escape(role)}</span></div>""")
    body = f"""
<div class="tile teambg">
  <div class="h2">Core Team</div>
  <div class="sub-s muted">SwiftGG is run entirely by the community: a small core team and dozens of volunteers in translation, events, design and engineering.</div>
  <div class="grid">{''.join(cards)}</div>
  <div class="link" style="margin-top:6px">Meet the whole team ›</div>
</div>"""
    css = """
.teambg { background: #fff; color: #1d1d1f; padding-top: 56px; }
.muted { color: #6e6e73; margin-top: 10px; padding: 0 120px; }
.grid { display: grid; grid-template-columns: repeat(6, 1fr); gap: 30px 8px; width: 920px; margin: 40px 0 30px; }
.m { display: flex; flex-direction: column; align-items: center; }
.m img { width: 92px; height: 92px; border-radius: 50%; object-fit: cover; box-shadow: 0 0 0 1px rgba(0,0,0,.08); margin-bottom: 12px; }
.m b { font-size: 17px; font-weight: 600; }
.m i { font-style: normal; font-size: 13px; color: #86868b; margin-top: 2px; }
.m span { font-size: 12.5px; color: #6e6e73; margin-top: 6px; line-height: 1.35; padding: 0 4px; }
"""
    render("07-team", 1000, 640, body, css)


# ---------------------------------------------------------------- footer
def footer():
    body = """
<div class="tile foot">
  <div class="h2" style="font-size:31px">Together, let’s make the Chinese developer community better.</div>
  <div class="sub-s" style="color:#6e6e73;margin-top:10px">Translation, talks, design, engineering — there’s a place for you.</div>
  <div class="links" style="margin-top:22px"><span class="pill">Join Us</span></div>
  <div class="fine">swiftgg.team　·　hello@swiftgg.team　·　github.com/SwiftGGTeam<br>SwiftGG is a non-profit organization. Copyright © 2026 SwiftGG.</div>
</div>"""
    css = """
.foot { background: #f5f5f7; color: #1d1d1f; padding-top: 54px; }
.fine { position: absolute; bottom: 26px; font-size: 13px; color: #86868b; line-height: 1.7; }
"""
    render("08-footer", 1000, 340, body, css)


which = sys.argv[1:] or ["lv27", "hero", "doc", "halves", "team", "footer"]
for fn in which:
    globals()[fn]()
