import json, os, html
OUT = "/home/user/Test/peopleloving-site"
PUB = OUT + "/public"
BASE = "https://www.peopleloving.co.kr"
ORG_ID = BASE + "/#organization"
os.makedirs(PUB + "/programs", exist_ok=True); os.makedirs(PUB + "/assets", exist_ok=True)

ORG = {
 "@type": ["EducationalOrganization", "ProfessionalService"], "@id": ORG_ID,
 "name": "사람사랑유학원", "alternateName": ["PeopleLoving Education", "사람사랑 유학원"],
 "url": BASE + "/", "description": "2006년 설립된 영국 유학 전문 유학원. 영국 의대·약대 진학, 파운데이션·편입, GCSE/A레벨 조기유학, 대학·옥스브리지 입학, 석사·박사, 어학연수 상담 및 수속. St Andrews 대학교, Durham 대학교, KCL 파운데이션 센터 한국 대표 사무소.",
 "foundingDate": "2006", "founder": {"@type": "Person", "name": "이선오"},
 "telephone": "+82-2-566-9184", "email": "seoul@peopleloving.co.kr",
 "address": {"@type": "PostalAddress", "streetAddress": "강남대로 455, 강남태영데시앙루브 3층 302호", "addressLocality": "서초구", "addressRegion": "서울특별시", "addressCountry": "KR"},
 "openingHoursSpecification": [{"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday","Tuesday","Wednesday","Thursday","Friday"], "opens": "10:00", "closes": "18:00"}],
 "memberOf": {"@type": "Organization", "name": "KOSA 한국유학협회"},
 "sameAs": ["https://www.youtube.com/@peopleloving", "https://www.instagram.com/peoplelovingofficial/", "https://blog.naver.com/keeptrying", "https://pf.kakao.com/_INaqM", "https://ukartsuhak.com/"]
}

SEC = {"why":("Why 사람사랑","sub-why.jpg",[("#","인사말"),("about.html","사람사랑 소개"),("#","사람사랑 파트너 학교"),("#","영국 대학 입학 실적"),("#","성공유학시스템"),("#","책과 함께하는 유학"),("#","추천사"),("#","Contact staff"),("contact.html","오시는 길")]),
 "guide":("영국대학가이드","sub-why.jpg",[("programs/medicine.html","영국 의대·약대"),("programs/foundation.html","파운데이션"),("programs/early-study.html","GCSE/A레벨 조기유학"),("programs/masters.html","프리마스터/석사"),("programs/language.html","어학연수")]),
 "on":("What's on","sub-whatson.jpg",[("#","사람사랑 소식"),("#","사람사랑 세미나"),("#","사람사랑 서포트/컨설팅"),("index.html#youtube","사람사랑 YouTube"),("https://blog.naver.com/keeptrying","사람사랑 Blog"),("faq.html","자주 묻는 질문"),("apply.html","상담 신청"),("privacy.html","개인정보취급방침")])}
PAGESEC = {"about":"why","contact":"why","faq":"on","apply":"on","privacy":"on"} | {f"programs/{k}":"guide" for k in ["medicine","foundation","early-study","masters","language"]}
GNB = [("about.html","WHY 사람사랑",None),("programs/early-study.html","GCSE/A레벨",None),
 ("programs/medicine.html","영국대학가이드",[("programs/medicine.html","영국 의대·약대"),("programs/foundation.html","파운데이션"),("programs/language.html","어학연수")]),
 ("programs/foundation.html","프로그램/학교소개",[("programs/foundation.html","파운데이션"),("index.html#schools","영국학교소개")]),
 ("programs/masters.html","프리마스터/석사",None),("index.html#news","WHAT'S ON",[("index.html#news","소식/세미나"),("index.html#youtube","YouTube"),("faq.html","자주 묻는 질문")])]
NAV = [("about.html","유학원 소개"),("programs/medicine.html","의대·약대"),("programs/foundation.html","파운데이션"),("programs/early-study.html","조기유학"),("programs/masters.html","석사"),("programs/language.html","어학연수"),("faq.html","자주 묻는 질문"),("contact.html","오시는 길")]

def page(path, title, desc, h1, summary, body, crumbs, faqs=None, extra_js=""):
    depth = path.count("/"); rel = "../" * depth
    slug = path[:-5]; url = BASE + ("/" if slug == "index" else "/" + slug)
    graph = [ORG]
    if slug != "index":
        items = [{"@type":"ListItem","position":1,"name":"홈","item":BASE + "/"}]
        for i,(n,u) in enumerate(crumbs, start=2): items.append({"@type":"ListItem","position":i,"name":n,"item":BASE + "/" + u})
        graph.append({"@type":"BreadcrumbList","itemListElement":items})
    graph.append({"@type":"WebPage","@id":url+"#webpage","url":url,"name":title,"description":desc,"inLanguage":"ko-KR","isPartOf":{"@id":BASE+"/#website"},"about":{"@id":ORG_ID},"dateModified":"2026-12-16"})
    if slug == "index": graph.append({"@type":"WebSite","@id":BASE+"/#website","url":BASE+"/","name":"사람사랑유학원","inLanguage":"ko-KR","publisher":{"@id":ORG_ID}})
    faq_html = ""
    if faqs:
        graph.append({"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faqs]})
        faq_html = '<h2>자주 묻는 질문</h2>' + "".join(f"<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>" for q,a in faqs)
    sec = PAGESEC.get(slug, "why")
    lnb = "".join(f'<a class="{"on" if u==path else ("todo" if u=="#" else "")}" href="{rel+u if u!="#" else "#"}"{" title=\'기존 사이트 내용 이전 예정\'" if u=="#" else ""}>{n}</a>' for u,n in SEC[sec][2])
    gnb = "".join(f'<div class="dd"><a href="{rel}{u}">{n}</a>' + ("<div class='sm'>" + "".join(f'<a href="{rel}{su}">{sn}</a>' for su,sn in subs) + "</div>" if subs else "") + "</div>" for u,n,subs in GNB)
    allmenu = "".join(f'<div><b><a href="{rel}{u}">{n}</a></b>' + "".join(f'<a href="{rel}{su}">{sn}</a>' for su,sn in (subs or [(u,n)])) + "</div>" for u,n,subs in GNB) + f'<div><b>상담</b><a href="{rel}apply.html">상담 신청</a><a href="{rel}faq.html">자주 묻는 질문</a><a href="{rel}contact.html">오시는 길</a></div>'
    bc = "" if slug=="index" else '<p class="crumb"><a href="'+rel+'index.html">홈</a> › ' + " › ".join(f'<a href="{rel}{u}">{n}</a>' for n,u in crumbs) + "</p>"
    doc = f'''<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{html.escape(title)}</title>
<meta name="claude:search" content="사람사랑유학원 홈페이지를 기존 디자인 그대로 옮긴 정적 사이트 시제품. 초록 로고와 메뉴, 박람회 배너, 소식·블로그 목록, 추천 프로그램, 유튜브, 영국학교소개 카드와 회색 푸터로 구성됩니다.">
<meta name="claude:viewport-fit-sides" content="cover">
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:site_name" content="사람사랑유학원">
<meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}"><meta property="og:url" content="{url}">
<meta property="og:locale" content="ko_KR">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;700;900&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{rel}assets/site.css">
<script type="application/ld+json">{json.dumps({"@context":"https://schema.org","@graph":graph}, ensure_ascii=False)}</script>
</head>
<body>
<header class="hd">
 <div class="hd-top wrap"><a class="logo" href="{rel}index.html"><img src="{rel}img/logo.png" alt="사람사랑유학원 PEOPLELOVING" width="254" height="70"></a>
  <form class="search" action="https://www.google.com/search" method="get" role="search"><input type="hidden" name="as_sitesearch" value="peopleloving.co.kr"><input name="q" placeholder="검색어를 입력해 주십시오." aria-label="사이트 검색"><button aria-label="검색"><svg viewBox="0 0 24 24" width="18" height="18"><circle cx="10" cy="10" r="6.5" fill="none" stroke="#fff" stroke-width="2.6"/><path d="M15 15l5 5" stroke="#fff" stroke-width="2.6" stroke-linecap="round"/></svg></button></form>
 </div>
 <nav class="gnb"><div class="wrap gnb-in">
  <a class="home" href="{rel}index.html" aria-label="홈"><svg viewBox="0 0 24 24" width="24" height="24"><path d="M12 3 2 12h3v8h5v-5h4v5h5v-8h3z" fill="#333"/></svg></a>
  <div class="menu">{gnb}</div>
  <button class="burger" aria-label="전체 메뉴" onclick="document.body.classList.toggle('open')"><span></span><span></span><span></span></button>
 </div>
 <div class="all wrap">{allmenu}</div></nav>
</header>
<aside class="quick" aria-label="빠른 메뉴">
 <a href="{rel}apply.html"><img src="{rel}img/q0.png" alt="" width="52" height="46">예약/수속</a>
 <a href="https://pf.kakao.com/_INaqM/chat"><img src="{rel}img/q1.png" alt="" width="52" height="46">카톡상담</a>
 <a href="tel:025669184"><img src="{rel}img/q2.png" alt="" width="52" height="46">전화상담</a>
 <a href="{rel}contact.html"><img src="{rel}img/q3.png" alt="" width="52" height="48">오시는길</a>
 <a class="top" href="#">&uarr; TOP</a>
</aside>
<main>
{"" if slug=="index" else f'<div class="subvis wrap"><img src="{rel}img/{SEC[sec][1]}" alt="" width="1172" height="221"></div>'}
{body if slug=="index" else f'''<div class="wrap sublayout"><aside class="lnb"><h2>{SEC[sec][0]}</h2><nav>{lnb}</nav></aside>
<article class="content"><p class="crumb">HOME &gt; {SEC[sec][0]} &gt; {crumbs[-1][0] if crumbs else ""}</p><h1>{h1}</h1><p class="sum">{summary}</p>
{body}
{faq_html}</article></div>'''}
{"<section class='wrap'>"+faq_html+"</section>" if slug=="index" else ""}
</main>
<footer class="ft">
 <div class="partners wrap">
  <a href="https://blog.naver.com/keeptrying"><img src="{rel}img/partner0.png" alt="사람사랑블로그" width="276" height="96"></a>
  <a href="{rel}index.html"><img src="{rel}img/partner1.png" alt="UK 튜터링 PEOPLELOVING" width="276" height="96"></a>
  <a href="https://ukartsuhak.com/"><img src="{rel}img/partner2.png" alt="영국아트유학 UKARTSUHAK" width="276" height="96"></a>
  <span><img src="{rel}img/partner3.png" alt="British Council · UK Agent Quality Framework" width="269" height="96"></span>
 </div>
 <div class="ft-bar"><div class="wrap ft-bar-in"><nav><a href="{rel}about.html">사람사랑유학원소개</a><a href="{rel}contact.html">contact us</a><a href="{rel}contact.html">오시는길</a><a href="{rel}privacy.html">개인정보취급방침</a></nav><span>사업자등록번호 220-06-32170 대표자 이선오</span></div></div>
 <div class="ft-info wrap"><img src="{rel}img/logo-gray.png" alt="사람사랑유학원" width="180" height="50">
  <address>서울특별시 서초구 강남대로 455, 강남태영데시앙루브 3층 302호<br><b>대표전화 : <a href="tel:025669184">02-566-9184</a></b> <b>이메일 : <a href="mailto:seoul@peopleloving.co.kr">seoul@peopleloving.co.kr</a></b><br><small>Copyright &copy; 2006–2026 PeopleLoving Education. All Rights Reserved.</small></address>
  <div class="sns"><a href="https://www.youtube.com/@peopleloving" aria-label="유튜브"></a><a href="https://www.instagram.com/peoplelovingofficial/" aria-label="인스타그램"></a><img src="{rel}img/social.png" alt="" width="188" height="62"></div>
 </div>
</footer>
{extra_js}
</body>
</html>
'''
    open(PUB + "/" + path, "w").write(doc)
    return url

pages = []
def add(*a, **k): pages.append(page(*a, **k))

hero_svg = '''<svg class="art" viewBox="0 0 640 420" role="img" aria-label="영국 대학 캠퍼스의 고딕 양식 정문과 첨탑">
<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0b5f52"/><stop offset="1" stop-color="#e6f5c8" stop-opacity=".35"/></linearGradient>
<linearGradient id="stone" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#f3ead8"/><stop offset="1" stop-color="#cdbf9f"/></linearGradient></defs>
<rect width="640" height="420" fill="url(#sky)"/>
<circle cx="510" cy="90" r="38" fill="#e6f5c8" opacity=".85"/>
<path d="M0 300 Q160 250 320 290 T640 270 V420 H0Z" fill="#0a3f37" opacity=".55"/>
<g fill="#cdbf9f" opacity=".55"><rect x="40" y="190" width="70" height="120"/><path d="M40 190 L75 130 L110 190Z"/><rect x="520" y="200" width="80" height="110"/><path d="M520 200 L560 150 L600 200Z"/></g>
<g fill="url(#stone)"><rect x="170" y="150" width="300" height="190"/><rect x="150" y="110" width="44" height="230"/><rect x="446" y="110" width="44" height="230"/>
<path d="M150 110 L172 50 L194 110Z"/><path d="M446 110 L468 50 L490 110Z"/><path d="M290 150 L320 70 L350 150Z"/></g>
<path d="M280 340 V250 A40 40 0 0 1 360 250 V340Z" fill="#00463c"/>
<g fill="#00463c" opacity=".8"><rect x="200" y="190" width="26" height="44" rx="13"/><rect x="414" y="190" width="26" height="44" rx="13"/><rect x="200" y="260" width="26" height="44" rx="13"/><rect x="414" y="260" width="26" height="44" rx="13"/><circle cx="320" cy="190" r="16"/></g>
<rect x="190" y="150" width="280" height="8" fill="#fff" opacity=".35"/>
<path d="M0 340 H640 V420 H0Z" fill="#0a3f37"/><ellipse cx="320" cy="345" rx="220" ry="10" fill="#000" opacity=".18"/>
<g fill="#ff6f59"><rect x="300" y="352" width="40" height="6" rx="3"/></g>
</svg>'''

home_body = '''<section class="wrap hero">
<div class="slide"><img src="img/banner-fair.jpg" alt="영국 의대 약대 진학 박람회 현장 단체 사진 - 주관 사람사랑유학원" width="1174" height="471"><div class="dots" aria-hidden="true"><i class="on"></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i><i></i></div></div>
<div class="info"><div><span class="ic"><svg viewBox="0 0 48 48" width="40" height="40"><path d="M14 8c-3 1-6 4-6 8 0 13 11 24 24 24 4 0 7-3 8-6l-7-6-4 3c-5-2-9-6-11-11l3-4z" fill="none" stroke="#599644" stroke-width="3" stroke-linejoin="round"/></svg></span><p><small>상담전화</small><a href="tel:025669184"><strong>02.566.9184</strong></a></p></div>
<div><span class="ic"><svg viewBox="0 0 48 48" width="40" height="40"><rect x="8" y="10" width="32" height="30" rx="3" fill="none" stroke="#599644" stroke-width="3"/><path d="M8 18h32M16 6v8M32 6v8M24 24v6l4 3" fill="none" stroke="#599644" stroke-width="3" stroke-linecap="round"/></svg></span><p><small>업무시간</small><span>월-금 : 10-6시 (점심 12-1시)<br>토요일 &amp; 주중 야간 : 예약 상담 | 공휴일 : 휴무</span></p></div></div>
<h1 class="intro">20년 영국 유학 전문 <b>사람사랑유학원</b> <span>St Andrews · Durham · KCL 파운데이션 센터 한국 대표 사무소 · 영국 의대·약대 · GCSE/A레벨 · 파운데이션 · 석사</span></h1>
</section>
<section class="wrap two-col" id="news">
<div class="board"><h2>사람사랑 소식/세미나/컨설팅/나.영.선.</h2><ul>
<li><span>2026 사람사랑유학원 영국 의대·약대 진학 박람회</span><time datetime="2026-12-15">2026.12.15</time></li>
<li><span>세인트 앤드류스 대학교 파운데이션 &amp; 석사 입학 세미나</span><time datetime="2026-11-26">2026.11.26</time></li>
<li><span>UCAT 없이 지원하는 영국 의대 릴레이 온라인 세미나</span><time datetime="2026-11-03">2026.11.03</time></li>
<li><span>야스민 사와, Quantum Pathways 인터뷰 준비 프로그램</span><time datetime="2026-10-29">2026.10.29</time></li>
<li><span>NHS 현직 의사와 함께하는 온라인 임상 관찰 프로그램</span><time datetime="2026-10-28">2026.10.28</time></li></ul><a class="more" href="faq.html">Read more</a></div>
<div class="board"><h2>사람사랑 Blog</h2><ul>
<li><a href="https://blog.naver.com/keeptrying">세인트앤드류스 온라인 테솔 석사 | 일하면서 영국 석사</a><time datetime="2026-12-15">2026.12.15</time></li>
<li><a href="https://blog.naver.com/keeptrying">2026 사람사랑유학원 영국 의대·약대 진학 박람회</a><time datetime="2026-12-15">2026.12.15</time></li>
<li><a href="https://blog.naver.com/keeptrying">사진으로 만나는 영국 대학교의 아름다운 건축물</a><time datetime="2026-12-14">2026.12.14</time></li>
<li><a href="https://blog.naver.com/keeptrying">영국 의대 약대 진학 박람회, 다양한 교육 과정</a><time datetime="2026-12-11">2026.12.11</time></li>
<li><a href="https://blog.naver.com/keeptrying">영국 유학생이라면 꼭 알아야 할 대중교통 이용 꿀팁</a><time datetime="2026-12-10">2026.12.10</time></li></ul><a class="more" href="https://blog.naver.com/keeptrying">Read more</a></div>
</section>
<section class="wrap"><h2 class="line">추천 프로그램</h2><div class="grid4">
<a href="programs/medicine.html"><img src="img/prog0.jpg" alt="영국 의대 입학 전문가 이선오 원장의 영국 의대 파운데이션 핵심 정리" width="284" height="284"></a>
<a href="programs/medicine.html"><img src="img/prog1.jpg" alt="최고의 영국 입시 전략가 야스민 사와 영국 명문대·의대 입시 컨설팅" width="284" height="284"></a>
<a href="programs/medicine.html"><img src="img/prog2.jpg" alt="깊이가 다른 노하우 사람사랑 영국 약대 서포트 프로그램" width="284" height="284"></a>
<a href="programs/foundation.html"><img src="img/prog3.jpg" alt="영국 대학 랭킹 1위(2024년 기준) 세인트 앤드류스 파운데이션 프로그램" width="283" height="284"></a></div></section>
<section class="wrap" id="youtube"><h2 class="line">사람사랑 YouTube</h2><div class="grid4 yt">
<a href="https://www.youtube.com/@peopleloving"><img src="img/yt0.jpg" alt="" width="284" height="189"><span>경쟁보다 서로 돕는 의대, #영국의대</span></a>
<a href="https://www.youtube.com/@peopleloving"><img src="img/yt1.jpg" alt="" width="283" height="189"><span>#사람사랑유학원 영국 의대 약대 진학 박람회</span></a>
<a href="https://www.youtube.com/@peopleloving"><img src="img/yt2.jpg" alt="" width="284" height="189"><span>세인트 앤드류스 파운데이션 강사가 말하는 시험 준비</span></a>
<a href="https://www.youtube.com/@peopleloving"><img src="img/yt3.jpg" alt="" width="283" height="189"><span>영국 약대와 약리학, 뭐가 다를까?</span></a></div>
<a class="more" href="https://www.youtube.com/@peopleloving">Read more</a></section>
<section class="wrap"><h2 class="line">What's New</h2><div class="grid4 new">
<a href="programs/foundation.html"><img src="img/new0.jpg" alt="" width="238" height="163"><small>영국 NO.1 세인트 앤드류스</small><b>파운데이션 총정리</b></a>
<a href="programs/medicine.html"><img src="img/new1.jpg" alt="" width="238" height="163"><small>의전원 제공(4년)</small><b>스완지 대학교 의대</b></a>
<a href="programs/medicine.html"><img src="img/new2.jpg" alt="" width="238" height="163"><small>영국 최고의 입시 전략가</small><b>야스민 사와 로드쇼</b></a>
<a href="about.html"><img src="img/new3.jpg" alt="" width="238" height="163"><small>올바른 영국 유학의 시작</small><b>나의 영국 유학 선생님</b></a></div></section>
<section class="wrap" id="schools"><h2 class="line">영국학교소개</h2>
<div class="tabs" role="tablist"><button class="on">GCSE/A레벨</button><button>파운데이션</button><button>프리마스터</button><button>편입과정</button></div>
<div class="grid4 school">
<a href="programs/early-study.html"><img src="img/school0.jpg" alt="" width="284" height="200"><b>옥스포드 인터네셔널 칼리지</b><small>Oxford International College (OIC)</small></a>
<a href="programs/early-study.html"><img src="img/school1.jpg" alt="" width="283" height="200"><b>NMSC</b><small>The National Mathematics and Science College</small></a>
<a href="programs/early-study.html"><img src="img/school2.jpg" alt="" width="284" height="200"><b>아비 칼리지 케임브리지</b><small>Abbey College Cambridge</small></a>
<a href="programs/early-study.html"><img src="img/school3.jpg" alt="" width="281" height="200"><b>카디프 식스폼 칼리지</b><small>Cardiff Sixth Form College (CSFC)</small></a></div>
<p class="note">파운데이션·프리마스터·편입과정 탭의 학교 목록은 기존 사이트 내용을 받아 채웁니다.</p></section>
'''
add("index.html","사람사랑유학원 | 20년 영국 유학 전문 · 영국 의대·약대·파운데이션·석사","2006년 설립 영국 유학 전문 사람사랑유학원. St Andrews·Durham·KCL 파운데이션 센터 한국 대표 사무소. 영국 의대·약대, 파운데이션, 조기유학, 석사, 어학연수 상담.","","",home_body,[],
 faqs=[("사람사랑유학원은 어디에 있나요?","서울특별시 서초구 강남대로 455 강남태영데시앙루브 3층 302호입니다. 신논현역 7번 출구, 강남역 10번 출구에서 가깝습니다."),
       ("어떤 학교의 한국 대표 사무소인가요?","St Andrews 대학교, Durham 대학교, KCL 파운데이션 센터의 한국 대표 사무소입니다.")])

about_body = '''<section class="band"><h2>사람사랑유학원은</h2>
<p>사람사랑유학원은 2006년 설립된 20여 년 경력의 영국 전문 유학원입니다. 영국아트유학원을 합병해 운영하고 있으며, 아트 전공은 영국아트유학원(ukartsuhak.com)이, 그 외 모든 전공은 사람사랑유학원이 담당합니다.</p>
<h3>상담·수속 과정</h3><ul><li>GCSE·A레벨</li><li>어학연수</li><li>파운데이션·편입 과정</li><li>대학 입학</li><li>석사·박사 과정</li></ul>
<h3>영국 Top 대학과 의대·약대 입학 경험</h3><ul><li>St Andrews 대학교, Durham 대학교, KCL 파운데이션 센터의 한국 대표 사무소입니다.</li><li>영국 의대(Medicine)와 약대(Pharmacy) 전문 유학원으로서 수속 학생의 100% 입학을 목표로 합니다.</li><li>Oxford, Cambridge, Imperial, LSE, UCL 입학 상담을 제공합니다.</li></ul>
<h2>연혁</h2><div class="table"><table><thead><tr><th>연도</th><th>내용</th></tr></thead><tbody>
<tr><td>2006</td><td>사람사랑유학원 설립, KOSA(한국유학협회) 회원</td></tr>
<tr><td>2006</td><td>사랑의 열매 ‘착한 가게’ 26호점</td></tr>
<tr><td>2026</td><td>영국 의대·약대 진학 박람회 개최 (12월 12–13일)</td></tr></tbody></table></div>
<p class="note">모토: “당신을 특별하게 해 드립니다.”</p></section>'''
add("about.html","사람사랑유학원 소개 | 2006년 설립 영국 유학 전문 유학원","사람사랑유학원은 2006년 설립된 20여 년 경력 영국 유학 전문 유학원으로 St Andrews·Durham·KCL 파운데이션 센터 한국 대표 사무소입니다.","사람사랑유학원 소개","2006년 설립된 영국 유학 전문 유학원입니다. St Andrews 대학교, Durham 대학교, KCL 파운데이션 센터의 한국 대표 사무소이며 영국 의대·약대 진학을 전문으로 합니다.",about_body,[("유학원 소개","about")])

med_body = '''<section class="band"><h2>영국 의대·약대 진학 경로</h2>
<div class="table"><table><thead><tr><th>경로</th><th>대상</th><th>특징</th></tr></thead><tbody>
<tr><td>A레벨·IB 직접 지원</td><td>영국·국제학교 졸업 예정자</td><td>UCAS로 지원, 대부분 의대는 UCAT과 인터뷰 필요</td></tr>
<tr><td>파운데이션 포함 6년제 의대</td><td>한국 고교 졸업자, 과학 과목 보완이 필요한 학생</td><td>파운데이션 1년 후 의대 본과 진학</td></tr>
<tr><td>대학 재학·졸업자 경로</td><td>국내외 대학 재학생·졸업생</td><td>학부 성적과 과학 과목 이수 여부에 따라 경로 결정</td></tr>
<tr><td>아일랜드·기타 국가 의대</td><td>영국 외 대안을 찾는 학생</td><td>골웨이 등 아일랜드 의대, 영국 이외 의대 상담</td></tr></tbody></table></div>
<h2>사람사랑 의대·약대 서포트</h2><ul>
<li>UCAT 없이 지원 가능한 의대 과정 안내 세미나</li>
<li>Quantum Pathways 인터뷰 준비 프로그램 (야스민 사와)</li>
<li>NHS 현직 의사와 함께하는 온라인 임상 관찰 프로그램 (ProMed Virtual Observership)</li>
<li>이선오 원장 의대 서포트: 학교 선택부터 합격까지 1:1 관리</li>
<li>영국 의대·약대 진학 박람회 정기 개최</li></ul></section>'''
add("programs/medicine.html","영국 의대·약대 유학 | 진학 경로, UCAT, 인터뷰 준비 - 사람사랑유학원","영국 의대·약대·치대·수의대 진학 경로 비교, UCAT 없이 지원 가능한 과정, 인터뷰 준비와 NHS 임상 관찰 프로그램까지 사람사랑유학원이 안내합니다.","영국 의대·약대 유학","한국 학생이 영국 의대·약대에 가는 길은 A레벨·IB 직접 지원, 파운데이션 포함 6년제 과정, 대학 재학·졸업자 경로로 나뉩니다. 사람사랑유학원은 경로 선택부터 UCAT, 인터뷰, 임상 경험 준비까지 함께합니다.",med_body,[("의대·약대","programs/medicine")],
 faqs=[("한국 고등학교를 졸업하고 영국 의대에 갈 수 있나요?","가능합니다. 다만 대부분은 파운데이션 과정을 포함한 6년제 의대나 별도 준비 과정을 거칩니다. 학생의 성적과 과학 과목 이수 여부에 따라 경로가 달라집니다."),
       ("UCAT 없이 지원할 수 있는 영국 의대가 있나요?","일부 과정은 UCAT 없이 지원할 수 있습니다. 해당 과정과 조건은 사람사랑유학원 세미나와 상담에서 안내합니다."),
       ("의대 인터뷰 준비도 도와주나요?","네. Quantum Pathways 인터뷰 준비 프로그램과 NHS 현직 의사와 함께하는 온라인 임상 관찰 프로그램을 연계합니다.")])

fd_body = '''<section class="band"><h2>파운데이션이란</h2>
<p>파운데이션은 한국처럼 12년 교육을 마친 학생이 영국 학부 1학년에 들어가기 전에 듣는 1년 대학 준비 과정입니다. 정해진 성적과 영어 기준을 채우면 제휴 대학 학부로 진학이 보장되는 과정이 많습니다.</p>
<h2>사람사랑유학원이 대표 사무소인 파운데이션</h2><ul><li>St Andrews 대학교</li><li>Durham 대학교</li><li>KCL(King’s College London) 파운데이션 센터</li></ul>
<h2>예시: 온캠퍼스 러프버러(OnCampus Loughborough) 입학 기준</h2>
<div class="table"><table class="stack"><thead><tr><th>구분</th><th>기준</th></tr></thead><tbody>
<tr><td>고2 마치고 지원</td><td>내신 또는 수능 평균 4.0등급(9등급제) / 2.6등급(5등급제)</td></tr>
<tr><td>고3 졸업 후 지원</td><td>내신 또는 수능 평균 6.0등급(9등급제) / 3.9등급(5등급제)</td></tr>
<tr><td>검정고시</td><td>평균 60점 이상</td></tr>
<tr><td>영어</td><td>UKVI IELTS 5.0(모든 영역 5.0), 3학기 과정은 4.5부터</td></tr>
<tr><td>학비 (2026-27)</td><td>비즈니스·인문 £23,970 / 공학·생명과학 £27,990, 등록비 £450</td></tr></tbody></table></div>
<p class="note">출처: ONCAMPUS 러프버러 공식 안내 및 입학 조건 자료. 학교별 기준은 매년 바뀔 수 있어 지원 전 확인합니다.</p></section>'''
add("programs/foundation.html","영국 파운데이션 과정 | 한국 고교·검정고시로 영국 명문대 진학 - 사람사랑유학원","영국 파운데이션 입학 기준(내신·수능 등급, 검정고시, IELTS)과 학비, St Andrews·Durham·KCL 파운데이션 센터 한국 대표 사무소 사람사랑유학원.","영국 파운데이션 과정","한국 고등학교 졸업장으로는 대부분의 영국 명문대 학부에 바로 지원할 수 없어 1년 파운데이션을 거칩니다. 내신·수능 등급이나 검정고시 점수와 IELTS 점수로 지원합니다.",fd_body,[("파운데이션","programs/foundation")],
 faqs=[("한국 고등학교 졸업장으로 영국 대학 학부에 바로 갈 수 있나요?","대부분의 영국 명문대는 한국 고교 졸업장만으로는 학부 직행이 어렵고 파운데이션 과정을 요구합니다. 예를 들어 러프버러 대학교는 한국 High School Diploma 소지자에게 파운데이션 이수를 요구합니다."),
       ("검정고시로 파운데이션에 지원할 수 있나요?","가능합니다. 온캠퍼스 러프버러는 검정고시 평균 60점 이상을 기준으로 안내하고 있습니다."),
       ("파운데이션 영어 기준은 어느 정도인가요?","학교마다 다르지만 2학기 과정은 보통 UKVI IELTS 5.0 내외부터 시작하며, 영어가 부족하면 영어 학기를 포함한 3학기 과정을 선택할 수 있습니다.")])

es_body = '''<section class="band"><h2>영국 조기유학 과정</h2>
<div class="table"><table><thead><tr><th>과정</th><th>학년</th><th>내용</th></tr></thead><tbody>
<tr><td>GCSE</td><td>Year 10–11 (만 14–16세)</td><td>영국 중등 졸업 자격, A레벨 과목 선택의 기초</td></tr>
<tr><td>A레벨</td><td>Year 12–13 (만 16–18세)</td><td>보통 3–4과목, 영국 대학 입학의 표준 자격</td></tr>
<tr><td>IB</td><td>만 16–18세</td><td>국제 공통 대학 입학 자격</td></tr></tbody></table></div>
<h2>사람사랑유학원이 돕는 일</h2><ul><li>보딩스쿨·칼리지 선택과 입학 시험·인터뷰 준비</li><li>A레벨 과목 선택과 옥스브리지·의대 진학 설계</li><li>가디언, 방학 일정 관리</li><li>스위스 등 유럽 보딩스쿨 상담</li></ul></section>'''
add("programs/early-study.html","영국 조기유학 | GCSE·A레벨·보딩스쿨 - 사람사랑유학원","영국 GCSE, A레벨, IB 과정과 보딩스쿨 조기유학. 학교 선택부터 옥스브리지·의대 진학 설계까지 사람사랑유학원이 안내합니다.","영국 조기유학 (GCSE·A레벨)","영국 조기유학은 보통 GCSE(만 14–16세)와 A레벨(만 16–18세) 과정으로 진행되며, A레벨 성적으로 영국 대학에 지원합니다.",es_body,[("조기유학","programs/early-study")])

ms_body = '''<section class="band"><h2>영국 석사의 특징</h2>
<ul><li>대부분 1년 과정(Taught Master’s)으로 학비와 생활비 부담이 적습니다.</li><li>학부 성적은 보통 2:1(한국 학점 기준 학교별 환산)을 요구합니다.</li><li>영어는 보통 IELTS 6.5 내외, 법학·경영 등 일부 전공은 7.0을 요구합니다.</li></ul>
<h2>학점이나 영어가 부족할 때: 프리마스터</h2>
<p>프리마스터(Pre-Master’s)는 석사 입학 전 학업과 영어를 보완하는 과정입니다. 예를 들어 온캠퍼스 러프버러 프리마스터는 학사 학위와 IELTS 5.5(모든 영역 5.5)부터 지원할 수 있습니다.</p>
<h2>사람사랑유학원이 돕는 일</h2><ul><li>전공·학교 선택과 지원 포트폴리오 구성</li><li>학업계획서(Personal Statement)와 이력서 작성</li><li>장학금 정보와 오퍼 조건 관리</li></ul></section>'''
add("programs/masters.html","영국 석사 유학 | 1년 석사, 프리마스터, 장학금 - 사람사랑유학원","영국 1년 석사 입학 조건(학점·IELTS), 학점이 낮을 때 프리마스터 경로, 학업계획서와 장학금까지 사람사랑유학원이 안내합니다.","영국 석사 유학","영국 석사는 대부분 1년 과정입니다. 학점과 영어 기준을 학교별로 확인하고, 부족하면 프리마스터로 보완해 진학합니다.",ms_body,[("석사","programs/masters")],
 faqs=[("한국 대학 학점이 낮아도 영국 석사에 갈 수 있나요?","학교마다 한국 학점 환산 기준이 다릅니다. 기준에 못 미치면 프리마스터 과정이나 경력을 반영하는 학교를 함께 검토합니다."),
       ("비전공자도 영국 석사에 지원할 수 있나요?","많은 과정이 관련 전공이나 경력을 인정합니다. 다만 법학 등 일부 과정은 전공 요건이 엄격해 학교별 확인이 필요합니다.")])

ln_body = '''<section class="band"><h2>영국 어학연수 과정</h2>
<div class="table"><table><thead><tr><th>과정</th><th>내용</th></tr></thead><tbody>
<tr><td>일반영어 (General English)</td><td>주 20–30시간 수업, 회화·문법·쓰기 종합</td></tr>
<tr><td>IELTS 준비</td><td>대학·석사 진학용 시험 대비</td></tr>
<tr><td>워킹홀리데이(YMS) 연계</td><td>워홀 비자 소지자 어학 과정 상담</td></tr></tbody></table></div>
<h2>숙소 안내</h2><ul><li>학생 기숙사: 일요일 입실·퇴실, 보통 최소 2주 예약</li><li>홈스테이: 조식 포함(B&amp;B) 또는 자취형, 통학 30–50분 내외</li></ul>
<h2>진행 순서</h2><ol><li>상담과 과정·숙소 선택</li><li>학교 등록과 인보이스 발급</li><li>학비 송금, 비자(ETA 또는 학생·워홀 비자) 안내</li><li>공항 픽업(선택)과 출국 준비</li></ol></section>'''
add("programs/language.html","영국 어학연수 | 런던 일반영어·IELTS·기숙사 - 사람사랑유학원","영국 어학연수 과정(일반영어, IELTS)과 기숙사·홈스테이, 비자와 진행 순서를 사람사랑유학원이 안내합니다.","영국 어학연수","런던 등 영국 주요 도시의 어학원에서 일반영어와 IELTS 과정을 듣습니다. 학교 등록, 숙소, 비자, 공항 픽업까지 사람사랑유학원이 수속합니다.",ln_body,[("어학연수","programs/language")])

faq_all = [("상담은 어떻게 받나요?","전화(02-566-9184), 카카오톡 채널 '사람사랑유학원', 홈페이지 상담 신청으로 문의할 수 있습니다. 방문 상담은 평일 10시–6시이며 토요일과 주중 야간은 예약제로 운영합니다."),
 ("사람사랑유학원은 어떤 과정을 다루나요?","GCSE·A레벨 조기유학, 어학연수, 파운데이션·편입, 대학 입학, 석사·박사 과정을 상담하고 수속합니다. 아트 전공은 영국아트유학원이 담당합니다."),
 ("어느 학교의 한국 대표 사무소인가요?","St Andrews 대학교, Durham 대학교, KCL 파운데이션 센터의 한국 대표 사무소입니다."),
 ("영국 의대 진학도 상담하나요?","네. 영국 의대·약대·치대·수의대 진학을 전문으로 하며 인터뷰 준비와 NHS 임상 관찰 프로그램도 연계합니다."),
 ("유학원 위치는 어디인가요?","서울 서초구 강남대로 455 강남태영데시앙루브 302호이며 신논현역 7번 출구, 강남역 10번 출구에서 가깝습니다.")]
add("faq.html","영국 유학 자주 묻는 질문 | 사람사랑유학원","사람사랑유학원 상담 방법, 상담 과정, 대표 사무소 학교, 위치 등 자주 묻는 질문과 답변.","자주 묻는 질문","사람사랑유학원 상담과 영국 유학에 대해 자주 받는 질문을 모았습니다.","",[("자주 묻는 질문","faq")],faqs=faq_all)

ct_body = '''<section class="band"><h2>주소와 연락처</h2><div class="table"><table class="stack"><tbody>
<tr><th>주소</th><td>서울특별시 서초구 강남대로 455, 강남태영데시앙루브 3층 302호</td></tr>
<tr><th>교통</th><td>신논현역 7번 출구, 강남역 10번 출구</td></tr>
<tr><th>대표전화</th><td>02-566-9184</td></tr><tr><th>이메일</th><td>seoul@peopleloving.co.kr</td></tr>
<tr><th>업무시간</th><td>월–금 10:00–18:00 (점심 12–1시), 토요일·주중 야간 예약 상담, 공휴일 휴무</td></tr>
<tr><th>카카오톡</th><td>카카오톡 채널 ‘사람사랑유학원’</td></tr></tbody></table></div></section>'''
add("contact.html","오시는 길 | 사람사랑유학원 (신논현역·강남역)","사람사랑유학원 오시는 길: 서울 서초구 강남대로 455 강남태영데시앙루브 302호, 신논현역 7번·강남역 10번 출구. 대표전화 02-566-9184.","오시는 길","신논현역 7번 출구, 강남역 10번 출구에서 가까운 강남대로 455 강남태영데시앙루브 3층 302호입니다.",ct_body,[("오시는 길","contact")])

ap_body = '''<section class="band"><form id="apply" class="form" novalidate>
<div class="two"><label>학생 이름<input id="name" name="name" required maxlength="40"></label><label>연락처<input id="phone" name="phone" type="tel" required maxlength="20" placeholder="010-0000-0000"></label></div>
<div class="two"><label>이메일<input id="email" name="email" type="email" maxlength="80"></label><label>현재 학력·학년<input id="grade" name="grade" maxlength="40" placeholder="예: 고2, 대학 졸업"></label></div>
<div class="two"><label>관심 과정<select id="program" name="program" required><option value="">선택</option><option>의대·약대·치대·수의대</option><option>파운데이션·편입</option><option>조기유학(GCSE·A레벨)</option><option>대학 입학</option><option>석사·박사</option><option>어학연수</option><option>기타</option></select></label>
<label>희망 시기<input id="when" name="when" maxlength="40" placeholder="예: 2027년 9월"></label></div>
<label>문의 내용<textarea id="message" name="message" rows="5" maxlength="2000"></textarea></label>
<label class="agree"><input id="agree" name="agree" type="checkbox" required> 상담을 위한 개인정보(이름, 연락처, 이메일, 학력) 수집·이용에 동의합니다. 상담 종료 후 1년 이내 파기합니다.</label>
<div class="cf-turnstile" data-sitekey="TURNSTILE_SITE_KEY"></div>
<button type="submit" class="cta big">상담 신청하기</button>
<p id="result" role="status"></p></form></section>'''
ap_js = '<script src="https://challenges.cloudflare.com/turnstile/v0/api.js" async defer></script><script src="assets/apply.js"></script>'
add("apply.html","상담 신청 | 사람사랑유학원","사람사랑유학원 영국 유학 상담 신청. 이름과 연락처, 관심 과정을 남겨 주시면 담당 실장이 연락드립니다.","상담 신청","이름과 연락처, 관심 과정을 남겨 주시면 영업일 기준 1–2일 안에 담당 실장이 연락드립니다.",ap_body,[("상담 신청","apply")],extra_js=ap_js)

pv_body = '''<section><h2>1. 수집 항목</h2><p>상담 신청 시 이름, 연락처, 이메일(선택), 현재 학력·학년(선택), 관심 과정, 희망 시기, 문의 내용</p>
<h2>2. 이용 목적</h2><p>유학 상담 회신과 상담 이력 관리에만 이용하며, 다른 목적으로 이용하거나 제3자에게 제공하지 않습니다.</p>
<h2>3. 보관 기간</h2><p>상담 종료 후 1년 이내 파기합니다. 수속 계약을 맺은 경우 관계 법령에 따른 기간 동안 보관합니다.</p>
<h2>4. 문의</h2><p>개인정보 관련 문의: 02-566-9184, seoul@peopleloving.co.kr</p>
<p class="note">샘플 문안입니다. 기존 사이트의 개인정보취급방침 전문으로 교체합니다.</p></section>'''
add("privacy.html","개인정보취급방침 | 사람사랑유학원","사람사랑유학원 개인정보취급방침: 수집 항목, 이용 목적, 보관 기간, 문의처.","개인정보취급방침","사람사랑유학원은 상담에 필요한 최소한의 개인정보만 수집합니다.",pv_body,[("개인정보취급방침","privacy")])
open(PUB + "/sitemap.xml","w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{u}</loc><lastmod>2026-12-16</lastmod></url>\n" for u in pages) + "</urlset>\n")
print(len(pages), "pages")
