"""봄날노트 글 페이지(notes/*.html), 글 목록(notes/index.html), 소개·이용약관·404 페이지, 사이트맵을 만듭니다.
실행: python3 scripts/build_notes.py   (원고는 scripts/notes_content.py)
"""
import html, json, pathlib, re, datetime, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import figures as F
from notes_content import NOTES
from notes_content_2 import NOTES2

# 먼저 쓴 글에 그래프를 더합니다: 글 주소 -> (이 소제목 바로 앞에 넣음, 그림)
FRED = "자료: FRED(미국 세인트루이스 연방준비은행). "
ADD = {
    "cpi-guide": ("숫자보다 '예상과의 차이'가 중요하다", F.line("미국 CPI 상승률 (전년 대비, %)", ["cpi", "core"], ["헤드라인", "근원"], "%", 2, 5, 1, FRED + "2026년 11월까지. 2025년 10월 조사가 이루어지지 않아 2025년 10월과 2026년 10월 값이 없습니다.")),
    "rates-guide": ("장단기 금리 역전이란?", F.line("미국 국채금리 (%)", ["us10y", "us2y"], ["10년물", "2년물"], "%", 4, 5.5, 0.5, FRED + "2026년 7월 1일~12월 22일.", 2)),
    "dollar-index-guide": ("달러는 왜 강해지고 약해질까", F.bars("DXY를 이루는 통화의 비중", [("유로", 57.6, "57.6%"), ("일본 엔", 13.6, "13.6%"), ("영국 파운드", 11.9, "11.9%"), ("캐나다 달러", 9.1, "9.1%"), ("스웨덴 크로나", 4.2, "4.2%"), ("스위스 프랑", 3.6, "3.6%")], "여섯 통화의 합은 100%입니다.", None, 110)),
}
for _n in NOTES:
    if _n["slug"] in ADD:
        _h, _f = ADD[_n["slug"]]
        _n["blocks"].insert(_n["blocks"].index(("h2", _h)), ("fig", _f))
        _n["updated"] = "2026-12-27"
NOTES = NOTES2 + NOTES

SITE = "https://bomnalnote.com/"
DATE = "2026-12-05"
TODAY = "2026-12-27"  # 목록·사이트맵에 쓰는 마지막 수정일
CHANNELS = ["rank-the-planet", "your-brain-lies", "biet-doi-ban-do-viet"]  # 페이지는 build_channels.py가 만듭니다
CH_DATE = "2026-12-28"
def ko(d): return f"{d[:4]}년 {int(d[5:7])}월 {int(d[8:])}일"
FAV = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='14' fill='%230d0c10'/%3E"
       "%3Cg fill='%23ee6f8f'%3E%3Ccircle cx='32' cy='20' r='11'/%3E%3Ccircle cx='32' cy='20' r='11' transform='rotate(72 32 33)'/%3E%3Ccircle cx='32' cy='20' r='11' transform='rotate(144 32 33)'/%3E"
       "%3Ccircle cx='32' cy='20' r='11' transform='rotate(216 32 33)'/%3E%3Ccircle cx='32' cy='20' r='11' transform='rotate(288 32 33)'/%3E%3C/g%3E%3Ccircle cx='32' cy='33' r='5' fill='%23ffd98a'/%3E%3C/svg%3E")
LOGO = ('<svg viewBox="0 0 64 64" aria-hidden="true"><g fill="#ee6f8f"><circle cx="32" cy="20" r="11"/><circle cx="32" cy="20" r="11" transform="rotate(72 32 33)"/>'
        '<circle cx="32" cy="20" r="11" transform="rotate(144 32 33)"/><circle cx="32" cy="20" r="11" transform="rotate(216 32 33)"/>'
        '<circle cx="32" cy="20" r="11" transform="rotate(288 32 33)"/></g><circle cx="32" cy="33" r="5" fill="#ffd98a"/><circle cx="32" cy="33" r="2.4" fill="#9c2f4a"/></svg>')

CSS = """
:root{color-scheme:dark;--bg:#0d0c10;--bg2:#141218;--line:#25222b;--ink:#f3eee9;--mut:#a59d96;--pink:#f08aa6;--gold:#ffd98a}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.85 "Noto Sans KR","Noto Sans",system-ui,sans-serif;word-break:keep-all;overflow-wrap:anywhere;overflow-x:clip}
h1,h2,h3{font-family:"Gowun Batang","Noto Serif",serif;font-weight:700;line-height:1.25;margin:0;text-wrap:balance}
a{color:var(--pink);text-underline-offset:3px}a:focus-visible{outline:2px solid var(--pink);outline-offset:3px;border-radius:4px}
.wrap{max-width:760px;margin:0 auto;padding:0 max(5vw,16px)}
header.top{position:sticky;top:0;z-index:10;background:rgba(13,12,16,.86);backdrop-filter:blur(12px);border-bottom:1px solid var(--line)}
header.top .in{max-width:1120px;margin:0 auto;padding:0 max(5vw,16px);display:flex;justify-content:space-between;align-items:center;gap:16px;min-height:60px}
.logo{display:flex;align-items:center;gap:10px;text-decoration:none;color:var(--ink);font-family:"Gowun Batang",serif;font-weight:700;font-size:19px}
.logo svg{width:24px;height:24px}
header nav{display:flex;gap:18px;font-size:15px}header nav a{color:var(--mut);text-decoration:none}header nav a:hover{color:var(--ink)}
@media(max-width:560px){header nav a.hide{display:none}}
.crumb{font-size:14px;color:var(--mut);margin:34px 0 12px}.crumb a{color:var(--mut)}
.cat{display:inline-block;font-size:13px;color:var(--pink);border:1px solid #4a2a35;border-radius:999px;padding:2px 12px;margin-bottom:14px}
article h1{font-size:clamp(30px,5vw,42px)}
.meta{color:var(--mut);font-size:14px;margin:14px 0 26px;display:flex;gap:14px;flex-wrap:wrap}
.lead{font-size:18.5px;color:#ddd5ce}
.toc{background:var(--bg2);border:1px solid var(--line);border-radius:14px;padding:16px 20px;margin:26px 0 8px;font-size:15px}
.toc b{display:block;margin-bottom:6px;color:var(--mut);font-weight:500}.toc ol{margin:0;padding-left:1.2em}.toc a{color:var(--ink);text-decoration:none}.toc a:hover{color:var(--pink)}
article h2{font-size:clamp(23px,3.2vw,28px);margin:44px 0 14px;scroll-margin-top:80px}
article p{margin:0 0 16px}article ul,article ol{margin:0 0 18px;padding-left:1.3em}article li{margin:6px 0}
article b{color:#fff}
.tbl{overflow-x:auto;margin:6px 0 20px;border:1px solid var(--line);border-radius:12px}
table{width:100%;border-collapse:collapse;font-size:15px}th,td{padding:10px 14px;border-bottom:1px solid var(--line);text-align:left;vertical-align:top}
th,td{overflow-wrap:normal}th{background:var(--bg2);color:var(--mut);font-weight:500}tr:last-child td{border-bottom:0}
.tip{background:linear-gradient(135deg,#2a1820,#17131a);border:1px solid #4a2a35;border-radius:14px;padding:16px 20px;margin:28px 0}
.fig{margin:26px 0;background:var(--bg2);border:1px solid var(--line);border-radius:14px;padding:18px 18px 12px}.fig svg{display:block;width:100%;height:auto;margin:12px 0 4px}.fig .cap{margin:6px 0 0;font-size:14px;color:var(--mut)}
.src{font-size:15px;margin-top:34px;color:var(--mut)}.src b{color:var(--mut)}.src ul{margin:6px 0 0}
.rel{border-top:1px solid var(--line);margin-top:40px;padding-top:24px}.rel h2{margin-top:0;font-size:22px}
.rel ul{list-style:none;padding:0}.rel li{margin:10px 0}
.list{display:grid;gap:14px;margin:26px 0 40px}
.card{display:block;background:var(--bg2);border:1px solid var(--line);border-radius:16px;padding:20px 22px;text-decoration:none;color:var(--ink);transition:border-color .15s}
.card:hover{border-color:#4a2a35}.card h2{font-size:22px;margin:6px 0 8px}.card p{margin:0;color:var(--mut);font-size:15.5px}
footer{border-top:1px solid var(--line);margin-top:56px;padding:26px 0 44px;font-size:14px;color:var(--mut)}
footer .in{max-width:1120px;margin:0 auto;padding:0 max(5vw,16px);display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap}
footer nav{display:flex;flex-wrap:wrap;gap:6px 18px}footer a{color:var(--mut);text-decoration:none}footer a:hover{color:var(--ink)}
"""

# 애드센스 코드. 내용이 없는 404 페이지에는 넣지 않습니다.
ADS = """<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=ca-pub-4294569948976263" crossorigin="anonymous"></script>
"""

def esc(s): return html.escape(s, quote=True)
def rich(s):  # 원고 문단: <b>, <a href> 만 허용 (원고는 직접 작성한 것)
    return s

def page(title, desc, canon, body, depth, extra_head="", ogtype="website"):
    up = "../" * depth
    return f"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{canon}">
<meta name="robots" content="index,follow,max-image-preview:large">
<meta name="theme-color" content="#0d0c10">
<link rel="icon" href="{FAV}">
<meta property="og:type" content="{ogtype}"><meta property="og:site_name" content="봄날노트">
<meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{canon}"><meta property="og:image" content="{SITE}og.png"><meta property="og:locale" content="ko_KR">
<meta name="twitter:card" content="summary_large_image">
{extra_head}
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Gowun+Batang:wght@700&family=Noto+Sans+KR:wght@400;500;700&display=swap" rel="stylesheet">
<style>{CSS}</style>
{ADS}</head>
<body>
<header class="top"><div class="in"><a class="logo" href="{up}">{LOGO}<span>봄날노트</span></a>
<nav><a class="hide" href="{up}about.html">소개</a><a class="hide" href="{up}#notes">노트</a><a href="{up}notes/">글</a><a href="{up}#contact">문의</a></nav></div></header>
{body}
<footer><div class="in"><nav><a href="{up}about.html">소개</a><a href="{up}notes/">글</a><a href="{up}#contact">문의</a><a href="{up}privacy.html">개인정보처리방침</a><a href="{up}terms.html">이용약관</a></nav><span>© 2026 봄날노트</span></div></footer>
</body>
</html>
"""

def note_page(n):
    canon = f"{SITE}notes/{n['slug']}.html"
    date = n.get("date", DATE); upd = n.get("updated", date)
    toc, body = [], []
    hi = 0
    for b in n["blocks"]:
        t = b[0]
        if t == "h2":
            hi += 1; hid = f"s{hi}"; toc.append(f'<li><a href="#{hid}">{esc(b[1])}</a></li>'); body.append(f'<h2 id="{hid}">{esc(b[1])}</h2>')
        elif t == "p": body.append(f"<p>{rich(b[1])}</p>")
        elif t in ("ul", "ol"): body.append(f"<{t}>" + "".join(f"<li>{rich(x)}</li>" for x in b[1]) + f"</{t}>")
        elif t == "table":
            head = "".join(f"<th>{esc(x)}</th>" for x in b[1])
            wide = f' style="min-width:{len(b[1]) * 140}px"' if len(b[1]) > 3 else ""  # 휴대폰에서는 옆으로 밀어 봅니다
            rows = "".join("<tr>" + "".join(f"<td>{esc(c)}</td>" for c in r) + "</tr>" for r in b[2])
            body.append(f'<div class="tbl"><table{wide}><thead><tr>{head}</tr></thead><tbody>{rows}</tbody></table></div>')
        elif t == "tip": body.append(f'<div class="tip">{rich(b[1])}</div>')
        elif t == "fig": body.append(b[1])
        elif t == "src": body.append('<div class="src"><b>출처와 더 볼 자료</b><ul>' + "".join(f'<li><a href="{u}">{esc(x)}</a></li>' for x, u in b[1]) + "</ul></div>")
        elif t == "links":
            body.append('<section class="rel"><h2>함께 보면 좋은 글</h2><ul>' + "".join(f'<li><a href="{u}">{esc(x)} →</a></li>' for x, u in b[1]) + "</ul></section>")
    text = re.sub(r"<[^>]+>", "", "".join(str(x) for b in n["blocks"] if b[0] != "fig" for x in b[1:] if isinstance(x, str)))
    minutes = max(3, round(len(text) / 500))
    first = body[0]; rest = body[1:]
    first = first.replace("<p>", '<p class="lead">', 1)
    ld = {"@context": "https://schema.org", "@type": "Article", "headline": n["title"], "description": n["desc"], "inLanguage": "ko",
          "datePublished": date, "dateModified": upd, "mainEntityOfPage": canon, "image": SITE + "og.png",
          "author": {"@type": "Organization", "name": "봄날노트", "url": SITE}, "publisher": {"@type": "Organization", "name": "봄날노트", "url": SITE}}
    bc = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "봄날노트", "item": SITE},
        {"@type": "ListItem", "position": 2, "name": "글", "item": SITE + "notes/"},
        {"@type": "ListItem", "position": 3, "name": n["title"], "item": canon}]}
    head = f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script><script type="application/ld+json">{json.dumps(bc, ensure_ascii=False)}</script>'
    main = f"""<main class="wrap"><nav class="crumb" aria-label="현재 위치"><a href="../">봄날노트</a> › <a href="./">글</a> › {esc(n['cat'])}</nav>
<article><span class="cat">{esc(n['cat'])}</span><h1>{esc(n['title'])}</h1>
<div class="meta"><span>봄날노트</span><span>{ko(date)}{" (" + ko(upd) + " 수정)" if upd != date else ""}</span><span>읽는 데 약 {minutes}분</span></div>
{first}
<nav class="toc" aria-label="목차"><b>목차</b><ol>{''.join(toc)}</ol></nav>
{''.join(rest)}
</article></main>"""
    return page(n["title"] + " | 봄날노트", n["desc"], canon, main, 1, head, "article")

def notes_index():
    cards = "".join(f'<a class="card" href="{n["slug"]}.html"><span class="cat">{esc(n["cat"])}</span><h2>{esc(n["title"])}</h2><p>{esc(n["desc"])}</p></a>' for n in NOTES)
    main = f"""<main class="wrap"><nav class="crumb"><a href="../">봄날노트</a> › 글</nav>
<h1 style="font-size:clamp(32px,5vw,44px)">글</h1>
<p class="lead" style="color:var(--mut);margin-top:14px">스타크래프트 입문과 경제 지표 읽는 법을 처음 보는 사람 눈높이에서 정리한 글입니다. 숫자가 바뀌는 최신 지표는 <a href="https://market.bomnalnote.com">글로벌 마켓 한눈에</a>, 빌드 순서는 <a href="https://sc.bomnalnote.com">스타크래프트 빌드 도감</a>에서 볼 수 있습니다.</p>
<div class="list">{cards}</div></main>"""
    return page("글 | 봄날노트", "스타크래프트 입문 가이드와 CPI·금리·고용·유가 등 경제 지표 읽는 법을 쉽게 정리한 봄날노트의 글 모음.", SITE + "notes/", main, 1)

def about():
    main = """<main class="wrap"><nav class="crumb"><a href="./">봄날노트</a> › 소개</nav>
<article><h1>봄날노트 소개</h1>
<p class="lead" style="margin-top:20px">봄날노트는 알아 두면 쓸모 있는 것들을, 처음 보는 사람도 이해할 수 있게 차근차근 정리하는 개인 노트입니다.</p>
<h2>무엇을 다루나요</h2>
<ul><li><a href="https://sc.bomnalnote.com">스타크래프트 빌드 도감</a>: 브루드워(리마스터)를 처음 시작하는 사람을 위해 종족별 빌드 순서, 장점과 단점, 초보 팁, 용어 사전을 11개 언어로 정리합니다. 새 빌드가 꾸준히 추가됩니다.</li>
<li><a href="https://market.bomnalnote.com">글로벌 마켓 한눈에</a>: 미국 금리, 물가, GDP, 실업률, 주요 환율을 공개 데이터에서 매일 자동으로 모으고, 주요국 증시를 비교합니다.</li>
<li><a href="notes/">글</a>: 스타크래프트 입문, 경제 지표 읽는 법처럼 한 번 읽어 두면 오래 쓸 수 있는 내용을 정리합니다.</li>
<li><a href="channels/">유튜브 채널</a>: 나라별 숫자를 비교하는 Rank the Planet, 뇌 테스트를 푸는 Your Brain Lies, 지도로 베트남을 보는 Biệt Đội Bản Đồ Việt을 직접 만들어 운영합니다.</li></ul>
<h2>어떻게 정리하나요</h2>
<ul><li>어려운 용어는 풀어 쓰고, 따라 하기 쉬운 순서로 적습니다.</li>
<li>경제 지표 숫자는 미국 세인트루이스 연방준비은행(FRED) 같은 공개 자료에서 가져오고, 각 숫자에 기준일과 출처를 함께 표시합니다.</li>
<li>게임 공략은 널리 쓰이는 빌드를 기준으로 하며, 맵과 상황에 따라 달라질 수 있는 부분은 그렇다고 밝힙니다.</li>
<li>틀린 내용을 알려 주시면 확인한 뒤 고칩니다.</li></ul>
<h2>운영 원칙</h2>
<ul><li>경제 관련 내용은 정보 제공용이며 특정 종목이나 투자를 권하지 않습니다.</li>
<li>스타크래프트는 Blizzard Entertainment의 게임이며, 봄날노트는 Blizzard와 관련이 없는 개인 팬 사이트입니다. 게임 이미지나 로고를 쓰지 않고 직접 만든 그림만 사용합니다.</li>
<li>방문자의 개인정보를 수집하지 않습니다. 자세한 내용은 <a href="privacy.html">개인정보처리방침</a>을 참고해 주세요.</li></ul>
<h2>연락처</h2>
<p>이메일 <a href="mailto:bjhpig2@gmail.com">bjhpig2@gmail.com</a> · 전화 034-222-6348 (베트남, +84 34 222 6348)</p>
<h2 lang="en">About (English)</h2>
<p lang="en">Bomnal Note is a personal notebook that explains useful things step by step for first-timers. It runs a StarCraft build guide for beginners in 11 languages, a daily-updated dashboard of global market indicators from public data, and beginner-friendly articles. Economic content is for information only and is not investment advice. Contact: bjhpig2@gmail.com.</p>
</article></main>"""
    return page("소개 | 봄날노트", "봄날노트가 무엇을 다루고 어떻게 정리하는지, 운영 원칙과 연락처를 소개합니다.", SITE + "about.html", main, 0)

def terms():
    main = """<main class="wrap"><nav class="crumb"><a href="./">봄날노트</a> › 이용약관</nav>
<article><h1>이용약관 및 면책 안내</h1><div class="meta"><span>시행일: 2026년 12월 5일</span></div>
<p>이 약관은 봄날노트(bomnalnote.com)와 하위 사이트(sc.bomnalnote.com, market.bomnalnote.com)를 이용할 때 적용됩니다.</p>
<h2>1. 콘텐츠의 성격</h2><p>사이트의 글과 자료는 일반적인 정보 제공을 목적으로 합니다. 정확하게 정리하려고 노력하지만, 내용이 항상 완전하거나 최신이라고 보장하지 않습니다.</p>
<h2>2. 투자 관련 면책</h2><p>글로벌 마켓 페이지와 경제 관련 글은 투자 권유가 아니며, 특정 금융 상품의 매수나 매도를 권하지 않습니다. 지표와 시세는 외부 자료(FRED, TradingView 등)를 그대로 보여 주며 지연되거나 틀릴 수 있습니다. 투자 판단과 그 결과에 대한 책임은 이용자 본인에게 있습니다.</p>
<h2>3. 게임 관련 안내</h2><p>스타크래프트와 관련 명칭은 Blizzard Entertainment의 상표입니다. 봄날노트는 Blizzard와 제휴하거나 후원받지 않은 개인 팬 사이트입니다.</p>
<h2>4. 저작권</h2><p>봄날노트가 직접 작성한 글과 그림의 저작권은 봄날노트에 있습니다. 출처(링크)를 밝히는 범위에서 일부를 인용하는 것은 자유롭게 할 수 있으며, 전체를 그대로 옮겨 게시하는 것은 허락 없이 할 수 없습니다.</p>
<h2>5. 외부 링크와 광고</h2><p>사이트에는 외부 사이트 링크, 외부 위젯, 광고가 포함될 수 있습니다. 외부 사이트의 내용과 정책에 대해서는 봄날노트가 책임지지 않습니다.</p>
<h2>6. 약관의 변경</h2><p>약관이 바뀌면 이 페이지에 시행일과 함께 게시합니다.</p>
<h2>7. 문의</h2><p>이메일 <a href="mailto:bjhpig2@gmail.com">bjhpig2@gmail.com</a> · 전화 034-222-6348 (베트남)</p>
</article></main>"""
    return page("이용약관 및 면책 안내 | 봄날노트", "봄날노트와 하위 사이트 이용약관, 투자 관련 면책, 저작권 안내.", SITE + "terms.html", main, 0)

def notfound():
    main = """<main class="wrap" style="padding:80px 0;text-align:center"><h1 style="font-size:44px">페이지를 찾을 수 없어요</h1>
<p style="color:var(--mut);margin:16px 0 28px">주소가 바뀌었거나 없는 페이지예요. 아래에서 원하는 곳으로 이동해 주세요.</p>
<p><a href="/">봄날노트 첫 화면</a> · <a href="/notes/">글</a> · <a href="https://sc.bomnalnote.com">스타크래프트 빌드 도감</a> · <a href="https://market.bomnalnote.com">글로벌 마켓</a></p></main>"""
    return page("페이지를 찾을 수 없어요 | 봄날노트", "요청한 페이지를 찾을 수 없습니다.", SITE, main, 0).replace(ADS, "").replace('<meta name="robots" content="index,follow,max-image-preview:large">', '<meta name="robots" content="noindex">').replace('href="../', 'href="/').replace('href="about.html"', 'href="/about.html"').replace('href="notes/"', 'href="/notes/"').replace('href="#contact"', 'href="/#contact"').replace('href="privacy.html"', 'href="/privacy.html"').replace('href="terms.html"', 'href="/terms.html"').replace('class="logo" href=""', 'class="logo" href="/"').replace('href="#notes"', 'href="/#notes"')

def main():
    (ROOT / "notes").mkdir(exist_ok=True)
    for n in NOTES:
        (ROOT / "notes" / f"{n['slug']}.html").write_text(note_page(n), encoding="utf-8", newline="\n")
    (ROOT / "notes" / "index.html").write_text(notes_index(), encoding="utf-8", newline="\n")
    (ROOT / "about.html").write_text(about(), encoding="utf-8", newline="\n")
    (ROOT / "terms.html").write_text(terms(), encoding="utf-8", newline="\n")
    (ROOT / "404.html").write_text(notfound(), encoding="utf-8", newline="\n")
    urls = [("", "1.0", "weekly"), ("about.html", "0.6", "monthly"), ("notes/", "0.8", "weekly"), ("channels/", "0.8", "weekly")] + [(f"channels/{c}.html", "0.7", "monthly") for c in CHANNELS] + [(f"notes/{n['slug']}.html", "0.8", "monthly") for n in NOTES] + [("privacy.html", "0.3", "yearly"), ("terms.html", "0.3", "yearly")]
    MOD = {f"notes/{n['slug']}.html": n.get("updated", n.get("date", DATE)) for n in NOTES} | {"": TODAY, "notes/": TODAY} | {u: CH_DATE for u in ["about.html", "privacy.html", "channels/"] + [f"channels/{c}.html" for c in CHANNELS]}
    xml = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "\n".join(f"<url><loc>{SITE}{u}</loc><lastmod>{MOD.get(u, DATE)}</lastmod><changefreq>{c}</changefreq><priority>{p}</priority></url>" for u, p, c in urls) + "\n</urlset>\n"
    (ROOT / "sitemap.xml").write_text(xml, encoding="utf-8", newline="\n")
    print(f"글 {len(NOTES)}편, 사이트맵 {len(urls)}개 주소")

if __name__ == "__main__":
    main()
