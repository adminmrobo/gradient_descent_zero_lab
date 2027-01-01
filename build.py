"""기본서·대화 원고(markdown)를 HTML 페이지로 만든다. 실행: python3 build.py"""
import re, html, markdown, pathlib

ROOT = pathlib.Path(__file__).parent
AUTHOR = '글 · 안상선 (<a href="https://adminmrobo.github.io/who_am_i/who_am_i.html">소개</a>) · (주)M-Robo 대표'
SKILL = '<meta name="ahnboat:skill" content="ai-lab-explainer-plain 1.6">'

# 그림 자리 → 그림 파일 (키워드로 찾음)
FIGS = [
    ('01절 표본 흐름', 'fig12_pipeline.html', '그림 12. 물고기 데이터가 나뉘는 과정 (원 보고서 01절)', 620, 's1'),
    ('02절 계수 배율', 'fig13_delta_lab.html', '그림 13. 계수 배율 실험기 (원 보고서 02절)', 560, 's2'),
    ('02절 MSE', 'fig14_delta_curve.html', '그림 14. calibration 그래프 (원 보고서 02절)', 480, 's2'),
    ('calibration 방법별', 'fig07_calib_methods.html', '그림 7. calibration 방법별 횟수', 300),
    ('그림 1.', 'fig01_power_slider.html', '그림 1. w 지수 모델 슬라이더', 760),
    ('모델 3종', 'fig08_model_types.html', '그림 8. 모델 3종 분류', 380),
    ('선형 모델 cost 곡선', 'fig09_linear_slope.html', '그림 9. 바닥에서는 기울기가 0', 520),
    ('학습률 3종', 'fig10_learning_rates.html', '그림 10. 학습률 3종 비교', 560),
    ('그림 2.', 'fig02_slope_steps.html', '그림 2. 기울기 단계 그림', 640),
    ('그림 4.', 'fig04_twelve_fish.html', '그림 4. 물고기 12마리 단계 표', 760),
    ('그림 3.', 'fig03_full_vs_32.html', '그림 3. 1,241마리 전부 vs 32마리씩', 760),
    ('03절 3-2', 'fig15_batch_axes.html', '그림 15. 배치 크기와 두 가지 가로축 (원 보고서 03절 3-2)', 640, 's3'),
    ('그림 5.', 'fig05_small_nn.html', '그림 5. 작은 신경망 선 그림', 460),
    ('그림 6.', 'fig06_resnet_layer.html', '그림 6. 사진 모델 첫 층', 480),
    ('그림 11.', 'fig11_shuffle.html', '그림 11. 섞기 3가지 비교', 440),
    ('그림 16.', 'fig16_cost_bowl.html', '그림 16. 계수 두 개의 cost 그릇 (원 보고서 04절)', 640, 's4'),
    ('그림 17.', 'fig17_lr_sweep.html', '그림 17. 학습률 다섯 가지 (원 보고서 03절 3-1)', 640, 's3'),
    ('그림 18.', 'fig18_lr_finder.html', '그림 18. 학습률 자동 탐색 (특허 10-2610185 도 3·4)', 700),
    ('그림 19.', 'fig19_defect_curve.html', '그림 19. 보증 뒤 불량 곡선 (특허 10-2689776 도 10)', 600),
    ('그림 20.', 'fig20_cost_matrix.html', '그림 20. 비용 매트릭스 (특허 10-2689776 도 7·8)', 720),
    ('그림 21.', 'fig21_foldable_system.html', '그림 21. 폴더블 폰 수명 예측 (과제 2 제안서 도 1·3)', 620),
    ('그림 22.', 'fig22_other_notation.html', '그림 22. 다른 자료의 예시 코드를 끝까지 돌려 보기 (MLTut 정리 그림의 코드)', 720),
    ('그림 23.', 'fig23_five_paths.html', '그림 23. 다섯 방법이 바닥까지 가는 길', 660),
    ('그림 24.', 'fig24_cost_curves.html', '그림 24. 닿은 뒤에도 바닥에 머무나', 640),
]

def fig_html(spec):
    src, title = spec[1], spec[2]
    if src.startswith('report:'):
        sec = src.split(':')[1]
        url = f'assets/source/original_report.html#{sec}'
        return (f'<div class="fig"><iframe src="{url}" title="{title}" loading="lazy" style="height:620px"></iframe>'
                f'<div class="cap"><span>{title}</span><a href="{url}" target="_blank" rel="noopener">원 보고서를 새 창으로 열기</a></div></div>')
    h = spec[3]
    url = f'assets/figures/{src}'
    return (f'<div class="fig"><iframe src="{url}" title="{title}" loading="lazy" style="height:{h}px" data-fig="{src}"></iframe>'
            f'<div class="cap"><span>{title}</span><span><a href="{url}" target="_blank" rel="noopener">크게 보기</a>'
            + (f' · <a href="assets/source/original_report.html#{spec[4]}" target="_blank" rel="noopener">원 보고서에서 보기</a>' if len(spec) > 4 else '')
            + '</span></div></div>')

def figs_for(text):
    out = [s for s in FIGS if s[0] in text]
    return out

SPEAKERS = {'시아': ('#D4537E', 0, 'sia'), '모아': ('#7F77DD', 0, 'moa'), '하루': ('#1D9E75', 0, 'haru'), '주판봇': ('#378ADD', 1, 'jupanbot'),
            '초파리': ('#D85A30', 1, 'fruitfly'), '박사': ('#444444', 1, 'doctor'), 'X1': ('#878787', 0, 'x1'), 'X2': ('#878787', 0, 'x2'), 'X3': ('#878787', 0, 'x3')}

def expression(who, text):
    # 표정 라이브러리(fruitfly-lab-expressions)의 표정 ID를 대사에 맞춰 고른다
    plain = re.sub('<[^>]+>', '', text)
    if who.startswith('X'):
        return 'E09' if '?' in plain else 'E04' if '!' in plain else 'E13'
    answerer = SPEAKERS[who][1] == 1
    if '?' in plain:
        return 'E09'
    if '!' in plain:
        return 'E16' if answerer else 'E04'
    return 'E07' if answerer else 'E10'

def avatar(who, e, size=40):
    col, _, key = SPEAKERS[who]
    return f'<img class="av" src="images/chars/{key}_{e}.webp" alt="{who}" width="{size}" height="{size}" style="border-color:{col}">'

def preprocess(md):
    lines, out, done = md.split('\n'), [], set()
    for ln in lines:
        if ln.startswith('> [그림'):
            for s in figs_for(ln):
                key = (s[1], s[2])
                out.append('')
                out.append(f'@@FIG{FIGS.index(s)}@@')
                out.append('')
            continue
        out.append(ln)
    return '\n'.join(out)

SCENES = {
    1: ('scene_ch01', '주판봇이 파란 카드를 자신 있게 들고, 초파리가 조금 짧은 막대가 그려진 주황 카드를 내밀며 갸웃한다. 가운데 저울 위에 물고기, 왼쪽에서 박사가 지켜본다.'),
    8: ('scene_ch08', '칠판에 작은·중간·큰 물고기와 직선·위로 휘는 선. 모아가 휘는 선을 가리키며 묻고, 시아는 공책을 들고, 박사가 설명하려 손을 내민다.'),
    10: ('scene_ch10', '하루가 화이트보드의 U자 곡선 한 점에 투명한 자를 대고 기울어진 정도를 살피고, 모아가 옆에서 들여다본다.'),
    14: ('scene_ch14', 'U자 곡선 세 개. 점이 촘촘하게 위에서 멈춘 곡선을 X1이, 점이 바닥 깃발에 닿은 곡선을 하루가 가리키고, 점이 바닥 양옆을 오가는 곡선 앞에서 주판봇이 머리를 긁는다.'),
    17: ('scene_ch17', '물고기 상자 두 줄. 왼쪽 시아는 모두 본 뒤 큰 체크 하나를, 오른쪽 모아는 몇 상자마다 작은 체크를 붙이고, 초파리가 초시계를 들고 비교한다.'),
    18: ('scene_ch18', '초파리가 작은 신경망 모형과 천장 가까이 쌓인 사진 더미를 보여 주고, 옆의 계산 장치에 경고등이 켜졌다. X1이 놀라고 박사는 끄덕인다.'),
    21: ('scene_ch21', '하루가 투명한 그릇 모형의 가장자리에 주황 구슬을 올리고, 점선이 그릇 바닥의 별까지 이어진다. 모아가 몸을 숙여 들여다보고 주판봇이 웃으며 지켜본다.'),
    25: ('scene_ch25', '주판봇이 다이얼을 오른쪽으로 힘껏 돌리고, 화면에는 점이 U자 곡선 바닥의 깃발을 훌쩍 넘어 반대편으로 튀었다. 초파리가 손을 들어 멈추라고 하고, 시아가 기록판을 들고 생각한다.'),
    26: ('scene_ch26', '시험대에 메모리 보드가 줄지어 꽂혀 있고 초록·빨강 표시등이 켜져 있다. 하루가 벽의 세로 막대 범위 차트를 가리키고, 모아는 보드를 들고, 박사는 턱을 괴고 지켜보며, 옆 선반에는 예비 보드가 가득하다.'),
    27: ('scene_ch27', '힌지 시험기가 폴더블 폰을 접었다 편다. 초파리가 돋보기로 힌지를 살피고, 노트북 화면에는 올라가는 곡선 위의 점이 점선 화살표로 옆으로 옮겨져 있다. 박사가 손을 펴 설명하고 시아가 화면을 들여다본다.'),
}
COVER_ALT = '밝은 연구실. 하루가 물고기를 자로 재고, 시아·모아가 기록판을 보며, 화이트보드의 U자 곡선 바닥 깃발을 주판봇이 가리키고 초파리가 갸웃한다. 박사는 문가에서 머그잔을 들고 지켜본다.'

def postprocess(h, dialogue):
    h = re.sub(r'<p>@@FIG(\d+)@@</p>', lambda m: fig_html(FIGS[int(m.group(1))]), h)
    # 코드 블록은 접기 상자로
    h = re.sub(r'(<pre><code[^>]*>.*?</code></pre>)',
               r'<details class="code"><summary>파이썬 코드로 보면 (몰라도 됩니다)</summary>\1</details>', h, flags=re.S)
    # 확인 질문 답 → 접는 상자
    h = re.sub(r'<blockquote>\s*<p><strong>답</strong>\s*(.*?)</p>\s*</blockquote>',
               r'<details class="ans"><summary>답 보기</summary><p>\1</p></details>', h, flags=re.S)
    # 쉬어 가도 괜찮아요 상자
    h = re.sub(r'<blockquote>\s*<p><strong>쉬어 가도 괜찮아요</strong>', r'<blockquote class="rest"><p><strong>쉬어 가도 괜찮아요</strong>', h)
    # AI 판단 코너 상자
    h = re.sub(r'(<h3>AI 판단 코너</h3>)(.*?)(?=<h3>|<h2>|<hr|$)', r'<div class="ai">\1\2</div>', h, flags=re.S)
    if dialogue:
        def bubble(m):
            who, text = m.group(1), m.group(2)
            if who not in SPEAKERS:
                return m.group(0)
            col, right, _ = SPEAKERS[who]
            av = avatar(who, expression(who, text))
            return (f'<div class="say{" right" if right else ""}">{av}<div class="bub"><div class="who" style="color:{col}">{who}</div>'
                    f'<p>{text}</p></div></div>')
        h = re.sub(r'<p><strong>([^<]{1,4})</strong>: (.*?)</p>', bubble, h, flags=re.S)
    return h

def slug_headings(h, kind='textbook'):
    toc, n = [], [0]
    def rep(m):
        lvl, text = m.group(1), m.group(2)
        n[0] += 1
        hid = f's{n[0]}'
        plain = re.sub('<[^>]+>', '', text)
        toc.append((lvl, hid, plain))
        mm = re.match(r'(\d+)장\.', plain)
        other, olabel = ('dialogue', '대화로 보기') if kind == 'textbook' else ('textbook', '기본서로 보기')
        if lvl == '2' and mm:
            text += f' <a class="alt" href="{other}.html#ch{mm.group(1)}">{olabel} →</a>'
            out = f'<span id="ch{mm.group(1)}" class="anc"></span><h{lvl} id="{hid}">{text}</h{lvl}>'
        else:
            out = f'<h{lvl} id="{hid}">{text}</h{lvl}>'
        if lvl == '2' and mm and int(mm.group(1)) in SCENES:
            f, alt = SCENES[int(mm.group(1))]
            out += f'<figure class="scene"><img src="images/{f}.webp" alt="{alt}" width="1200" height="800" loading="lazy"></figure>'
        return out
    h = re.sub(r'<h([12])>(.*?)</h\1>', rep, h)
    return h, toc

def page(kind, files, title, desc, intro):
    body = ''
    for f in files:
        md = (ROOT / kind / f).read_text(encoding='utf-8')
        md = preprocess(md)
        body += markdown.markdown(md, extensions=['tables', 'fenced_code'])
    body = postprocess(body, kind == 'dialogue')
    body, toc = slug_headings(body, kind)
    toc_html = ''.join(
        f'<a class="{"part" if l == "1" else ""}" href="#{i}">{html.escape(t)}</a>' for l, i, t in toc)
    other = 'dialogue.html' if kind == 'textbook' else 'textbook.html'
    other_name = '연구소 식구들의 대화' if kind == 'textbook' else '친절한 기본서'
    return f'''<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>{SKILL}<meta name="description" content="{desc}">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:image" content="images/og.jpg">
<link rel="stylesheet" href="assets/site.css"></head><body>
<header class="top"><div class="in"><b>제로부터 시작하는 경사하강법</b><nav>
<a href="index.html">처음</a><a href="textbook.html" class="{"on" if kind == "textbook" else ""}">친절한 기본서</a>
<a href="dialogue.html" class="{"on" if kind == "dialogue" else ""}">연구소 식구들의 대화</a><a href="index.html#applied">특허 활용편</a><a href="practice/index.html">실전 연습장</a>
<a href="assets/source/original_report.html">원 보고서</a></nav></div></header>
<div class="wrap"><aside class="toc">{toc_html}</aside><main>{intro}{body}
<div class="pager"><a href="index.html">← 처음으로</a><a href="{other}">같은 내용을 {other_name} 버전으로 →</a></div>
<div class="pager"><span></span><a href="practice/index.html">마지막 장 · 실전 연습장 →</a></div></main></div>
<footer>{AUTHOR}<br><small>캐릭터 그림: <a href="https://adminmrobo.github.io/fruitfly-lab-expressions/">Fruit Fly Lab · Expression Library</a></small></footer>
<script>(()=>{{let moved=false;addEventListener('wheel',()=>moved=true,{{once:true}});addEventListener('touchmove',()=>moved=true,{{once:true}});const go=()=>{{if(moved||!location.hash)return;const el=document.getElementById(location.hash.slice(1));if(el)el.scrollIntoView()}};addEventListener('load',()=>{{go();setTimeout(go,600);setTimeout(go,1500)}})}})();</script>
<script>addEventListener('message',e=>{{const d=e.data;if(!d||!d.gdzFig)return;document.querySelectorAll('iframe[data-fig="'+d.gdzFig+'"]').forEach(f=>{{f.style.height=(d.h+4)+'px'}})}});</script>
</body></html>'''

THREE = '''<section class="three"><h2>처음 오신 분께 — 이 페이지를 3줄로</h2><ol>
<li><b>무엇을</b>: 물고기 무게 예측 과제 하나로 calibration → 기울기 → 학습률 → 배치·에포크까지 따라갑니다.</li>
<li><b>왜 중요한가</b>: 계산식으로 답을 구할 수 없는 모델(신경망 등)은 모두 이 방법으로 학습합니다.</li>
<li><b>업무에서는</b>: AI 학습 결과 그래프를 보고 "학습률이 너무 컸나, 배치를 바꿔야 하나"를 스스로 판단할 수 있습니다.</li></ol>
<p class="free">코드와 수식을 몰라도 됩니다. 모든 설명은 물고기 3마리 같은 작은 숫자로 먼저 보여 줍니다. 영어 약어 풀이: MSE = 평균 제곱 오차(이 페이지에서는 cost), GPU = 그래픽 처리 장치(대량 계산용 칩).</p></section>'''

CAST = '''<div class="cast">''' + ''.join(
    f'<div><b>{avatar(n, "E13", 48)}{n}</b>{r}</div>'
    for n, c, r in [('시아', '#D4537E', '"왜 필요하지?"를 묻는다'), ('모아', '#7F77DD', '용어와 정의를 따진다'), ('하루', '#1D9E75', '숫자와 과정을 확인한다'),
                    ('주판봇', '#378ADD', '머신러닝 담당'), ('초파리', '#D85A30', '딥러닝 담당'), ('박사', '#444444', '정리와 용어 기준'),
                    ('X1', '#878787', '계산 담당'), ('X2', '#878787', '그림 담당'), ('X3', '#878787', '기록 담당')]) + '</div>'

def hero(kind):
    name = '친절한 기본서' if kind == 'textbook' else '연구소 식구들의 대화'
    sub = ('장마다 질문 → 작은 숫자 → 원리 → 식 → 손계산 → 해석 → 확인 질문 순서로 설명합니다.' if kind == 'textbook'
           else '시아·모아·하루가 묻고, 주판봇·초파리·박사가 답합니다. 기본서와 같은 장 번호, 같은 숫자, 같은 그림입니다.')
    return f'<figure class="cover"><img src="images/cover.webp" alt="{COVER_ALT}" width="1600" height="900"></figure><section class="hero"><div class="eyebrow">제로부터 시작하는 경사하강법 · {name}</div><h1>{name}</h1><p>{sub}</p></section>' + THREE + (CAST if kind == 'dialogue' else '')

PARTS = ['00_start.md', '01_part1_calibration.md', '02_part2_no_formula.md', '03_part3_learning_rate.md', '04_part4_batch_epoch.md', '05_part5_applied.md', '06_part6_next_steps.md']
for kind, title in [('textbook', '친절한 기본서 — 제로부터 시작하는 경사하강법'), ('dialogue', '연구소 식구들의 대화 — 제로부터 시작하는 경사하강법')]:
    out = page(kind, PARTS, title, '물고기 무게 예측 과제로 calibration부터 경사하강법·학습률·배치·에포크까지 처음부터 배웁니다.', hero(kind))
    (ROOT / f'{kind}.html').write_text(out, encoding='utf-8')
    print('built', kind, len(out))


# 지식 색인(#kg)·꾸러미(#export) 붙이기 — ai-lab-retrofit 도구 (kg/ 폴더의 JSON이 원본)
import subprocess, os
for name, slug in (() if os.environ.get('NO_KG') else (('textbook', 'gdz-a_textbook'), ('dialogue', 'gdz-b_dialogue'))):
    subprocess.run(['python3', 'tools/kg/retrofit.py', f'{name}.html', '--kg', f'kg/{slug}/kg.json', '--refs', f'kg/{slug}/refs.json',
                    '--meta', f'kg/{slug}/meta.json', '--backbone', 'tools/kg/backbone_ai.json', '--js', 'assets/js/kgx.js'], cwd=ROOT, check=True)
    bak = ROOT / f'{name}.html.bak'
    if bak.exists():
        bak.unlink()
