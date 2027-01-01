**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# 제로부터 시작하는 경사하강법 (gradient_descent_zero_lab)

물고기 무게 예측 과제 하나로 calibration → 경사하강법 → 기울기 → 학습률 → 배치·에포크까지 처음부터 따라가는 해설 콘텐츠입니다.
수식보다 작은 숫자 예시(물고기 3마리, 12마리)로 설명합니다.

## 언어

이 시리즈는 한국어 원본과 외국어판 6개로 볼 수 있다.

- 고르는 방법: 화면 최상단 메뉴의 🌐 언어 선택 상자나 오른쪽 아래 🌐 배너에서 고른다. 고른 언어는 브라우저에 기억된다.
- 자동 전환: 한국어 페이지에 처음 들어오면, 브라우저 언어가 지원 언어일 때 그 언어판으로 옮겨 간다. 번역판 주소로 들어오면 그대로 연다.
- 주소 끝에 `?lang=en`처럼 붙이면 그 언어로 바로 연다.
- 언어판 파일은 `이름.언어코드.html` 꼴이다.

<!-- i18n:langtable -->
| 언어 | 파일 이름 | 바로 보기 |
|---|---|---|
| 한국어 | `index.html` | [바로 보기](https://adminmrobo.github.io/gradient_descent_zero_lab/index.html) |
| English | `index.en.html` | [바로 보기](https://adminmrobo.github.io/gradient_descent_zero_lab/index.en.html) |
| 中文 | `index.zh.html` | [바로 보기](https://adminmrobo.github.io/gradient_descent_zero_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [바로 보기](https://adminmrobo.github.io/gradient_descent_zero_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [바로 보기](https://adminmrobo.github.io/gradient_descent_zero_lab/index.uz.html) |
| Русский | `index.ru.html` | [바로 보기](https://adminmrobo.github.io/gradient_descent_zero_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [바로 보기](https://adminmrobo.github.io/gradient_descent_zero_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 두 가지 버전

| 버전 | 폴더 | 내용 |
| --- | --- | --- |
| 친절한 기본서 | `textbook/` | 장마다 필요 → 숫자 예시 → 용어 이름 순서로 차근차근 설명 |
| 연구소 식구들의 대화 | `dialogue/` | 시아·모아·하루가 묻고, 주판봇(머신러닝)·초파리(딥러닝)·박사(종합)가 답하며, X1~X3가 돕는 대화형 |

두 버전은 같은 장 번호(0~33장), 같은 숫자 예시, 같은 그림을 씁니다. 한쪽을 읽다 막히면 다른 버전의 같은 장으로 건너가 확인할 수 있습니다.

## 페이지

| 페이지 | 내용 |
| --- | --- |
| `index.html` | 처음 화면: 두 버전 고르기, 지도, 그림 모음 |
| `textbook.html` | 친절한 기본서 (그림 16개 포함) |
| `dialogue.html` | 연구소 식구들의 대화 (그림 16개 포함) |
| `practice/index.html` | 마지막 장 · 실전 연습장 (장면 7개, 미션 21개) |

원고(`textbook/`, `dialogue/`의 markdown)를 고친 뒤 `python3 build.py`를 실행하면 두 페이지가 다시 만들어집니다. GitHub Pages를 켜면(Settings → Pages → main 브랜치 / 루트) 바로 공개 주소로 볼 수 있습니다.

## 폴더 구성

```
plan/      1단계 기획안과 질의응답 원본 (76문항, 정정 메모 포함)
textbook/  친절한 기본서 버전
dialogue/  연구소 식구들의 대화 버전
assets/    두 버전이 함께 쓰는 그림과 스타일
  figures/ 동적 그림 15종 (그림 1~11, 원 보고서를 다시 그린 그림 12~15)
  vendor/  Chart.js 4.4.1 (MIT)
practice/  실전 연습장
images/    표지·장면 그림(WebP), 캐릭터 표정(chars/), 그림 요청문, 공유 미리보기(og.jpg)
  source/  출발 자료: 과제 1. 경사하강법 실습 보고서 원본 HTML
```

## 진행 상황

- [x] 1단계: 상세 기획안 + 질의응답 원본 (`plan/01_plan_and_qa.md`)
- [x] 2단계 ①: 친절한 기본서 원고 (`textbook/`)
- [x] 2단계 ②: 연구소 식구 대화 원고 (`dialogue/`)
- [x] 3단계: 그림을 넣은 최종 페이지 (`index.html`, `textbook.html`, `dialogue.html`, `practice/index.html`)
- [x] 픽셀아트 표지·장면 그림 8장 (표지, 1·8·10·14·17·18장, 실전 연습장) — 요청문은 `images/PROMPTS_GPT.md`

## 장 구성 요약

| 부 | 장 | 다루는 질문 |
| --- | --- | --- |
| 출발 | 0 | 물고기 무게 예측 과제의 흐름 |
| 1부 | 1~6 | 이미 구한 계수를 왜 다시 보나 (calibration, 학습과 점검의 차이) |
| 2부 | 7~12 | 계산식이 없으면 어떻게 찾나 (선형·비선형, 기울기, 미분해서 0, 훈련 데이터로 먼저 구하기) |
| 3부 | 13~15 | 찾는 과정에서 사람이 정할 것 (두 가지 찾는 방법, 학습률, 파라미터와 하이퍼파라미터) |
| 4부 | 16~19 | 왜 나눠서 계산하나 (배치·에포크, 계산량, 섞기·시계열·앙상블) |
| 5부 활용편 | 20~27 | 특허로 보는 경사하강법 (cost 그릇, 표준화, 학습률 자동 조절 특허, 메모리 수명 예측 특허, 폴더블 폰 제안서) |
| 6부 다음 걸음 | 28~33 | 경사하강법을 손본 방법들 (모멘텀, AdaGrad, RMSprop, Adam, AdamW) |

자세한 장 구성, 설명 원칙, 기호 규칙은 `plan/01_plan_and_qa.md`에 있습니다.

글 · 안상선 ((주)M-Robo 대표)

## 페르소나 검사 뒤 보완 (2026-12-18)

- 대화 버전: 장마다 확인 질문(20개)과 접는 답, AI 판단 코너 3곳(2·14·17장)
- 기본서: 확인 질문마다 접는 답, 5·6·19장 확인 질문 추가
- 두 버전 같은 장으로 건너가는 링크(장 제목 옆), 처음 화면에 본문 목차와 「한눈에 보기 — 8장면」
- 11·14·18장 「쉬어 가도 괜찮아요」, 14·17·19장 「업무에서는」
- 정확성: 배치 크기 출발값에 출처(Bengio 2012, Masters·Luschi 2018), ResNet-50 계산량 단위(곱셈 약 40억, 덧셈 포함 약 80억), 그림 15 재현 곡선과 노트북 값 차이 표기
- 실전 연습장: 장면 4개(① 계수 점검실 ② 학습률 실험대 ③ 물고기 저울 연구실 ④ 배치 계산실), 미션 12개

## 6부 다음 걸음 (2027-01-01)

방향과 바꾸는 양을 다듬는 방법들을 28~33장에 넣었습니다. 전체 학습률 하나는 여전히 사람이 정합니다. 본편의 물고기 자료를 그대로 쓰되, 계수가 둘인 모델(무게 = a × 길이 + b × 길이³)을 더해 "방향마다 가파름이 다르면 학습률 하나로는 안 된다"를 숫자로 보입니다.

| 방법 | 학습률 | 처음 닿은 때 | 1,000번 뒤 cost |
| --- | --- | --- | --- |
| 경사하강법 | 0.0037 | 552번 | 0.1984 |
| AdaGrad | 1.0 | 63번 | 0.1984 |
| RMSprop | 0.25 | 32번 | **5.4276** |
| RMSprop | 0.01 | 167번 | 0.2068 |
| Adam | 0.5 | 63번 | 0.1984 |

- 이 그릇은 가장 급하게 휘는 방향이 가장 완만한 방향보다 약 430배 급하고, 경사하강법의 학습률 한계는 약 0.0037입니다.
- 29장은 모멘텀이 언제 돕고 언제 손해인지를 두 줄로 나란히 보입니다(학습률 0.0002에서 67번 → 28번, 0.002에서 5번 → 14번, 2계수 모델에서는 552번 → 119번).
- RMSprop(0.25)의 32번은 바닥을 스쳐 지나간 순간이고 그 뒤 5.43에서 맴돕니다. 처음 닿은 때와 끝에 머무는 곳을 나눠 적었습니다.
- 움직이는 그림 23·24, 실전 연습장 ⑦ 방법 비교실(미션 3개), 한 장 정리의 「경사하강법을 손본 방법들」이 6부와 이어집니다.
- 숫자 검산: `python3 tools/check/part6_optimizers.py`

## 5부 활용편 (기획 단계, 2026-12-18)

과제 2 「특허로 보는 경사하강법」을 다루는 활용편(20~27장)을 기획했습니다. 기획안은 `plan/02_applied_plan.md`, 원자료는 `assets/source/applied/`(과제 2 제안서 HTML, 등록특허 10-2610185·10-2689776 공보 PDF)에 있습니다.

- [x] 1단계: 활용편 기획안 (장 구성, 그림 16~27, 캐릭터 배정, 정확성 점검 메모)
- [x] 결정: 숫자는 원 보고서 기준(문제지 숫자는 본문에 함께 표기), 공개 시점 제한 없음(해설서)
- [x] 2단계: 기본서·대화 원고 20~27장 (`textbook/05_part5_applied.md`, `dialogue/05_part5_applied.md`)
- [x] 3단계: 그림 16~21(기획안의 12개를 6개로 묶음), 실전 연습장 ⑤ 학습률 자동 탐색기 · ⑥ 수명 예측 계산기
- [x] 장면 그림 4장 (21·25·26·27장)

---

<a id="en"></a>

# Gradient Descent from Zero (gradient_descent_zero_lab)

An explanatory content series that follows, from the beginning, the path from calibration to gradient descent, slope, learning rate, and batches and epochs, using a single fish weight prediction task.
Explanations use small numerical examples (3 fish, 12 fish) rather than formulas.

## Language

This series can be viewed in the Korean original and six foreign-language editions.

- To choose: Pick from the 🌐 language selector in the top menu, or the 🌐 banner at the bottom right. Your choice is remembered in the browser.
- Automatic switching: When you first visit the Korean page and your browser language is a supported language, it switches to that language edition. If you enter via a translated address, it opens as is.
- Append `?lang=en` (and so on) to the address to open directly in that language.
- Language edition files follow the pattern `name.langcode.html`.

<!-- i18n:langtable -->
| Language | File name | Open |
|---|---|---|
| 한국어 | `index.html` | [Open](https://adminmrobo.github.io/gradient_descent_zero_lab/index.html) |
| English | `index.en.html` | [Open](https://adminmrobo.github.io/gradient_descent_zero_lab/index.en.html) |
| 中文 | `index.zh.html` | [Open](https://adminmrobo.github.io/gradient_descent_zero_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Open](https://adminmrobo.github.io/gradient_descent_zero_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Open](https://adminmrobo.github.io/gradient_descent_zero_lab/index.uz.html) |
| Русский | `index.ru.html` | [Open](https://adminmrobo.github.io/gradient_descent_zero_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Open](https://adminmrobo.github.io/gradient_descent_zero_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Two versions

| Version | Folder | Content |
| --- | --- | --- |
| Friendly Primer | `textbook/` | Each chapter explains in order: why it's needed → numerical example → term names |
| Dialogue with the Lab Members | `dialogue/` | An interactive format where Sia, Moa, and Haru ask questions, the AbaBot (machine learning), Fruit Fly (deep learning), and Doctor (overall) answer, and X1–X3 assist |

The two versions use the same chapter numbers (Chapters 0–33), the same number examples, and the same figures. If you get stuck in one, you can hop over to the same chapter in the other and check.

## Pages

| Pages | Content |
| --- | --- |
| `index.html` | Home page: choose a version, map, figure gallery |
| `textbook.html` | Friendly Primer (16 figures included) |
| `dialogue.html` | Dialogue with the Lab Members (16 figures included) |
| `practice/index.html` | Final chapter · Practice Lab (7 scenes, 21 missions) |

After editing the manuscripts (markdown in `textbook/` and `dialogue/`), run `python3 build.py` to regenerate both pages. With GitHub Pages enabled (Settings → Pages → main branch / root), you can view it at the public address right away.

## Folder structure

```
plan/      1단계 기획안과 질의응답 원본 (76문항, 정정 메모 포함)
textbook/  친절한 기본서 버전
dialogue/  연구소 식구들의 대화 버전
assets/    두 버전이 함께 쓰는 그림과 스타일
  figures/ 동적 그림 15종 (그림 1~11, 원 보고서를 다시 그린 그림 12~15)
  vendor/  Chart.js 4.4.1 (MIT)
practice/  실전 연습장
images/    표지·장면 그림(WebP), 캐릭터 표정(chars/), 그림 요청문, 공유 미리보기(og.jpg)
  source/  출발 자료: 과제 1. 경사하강법 실습 보고서 원본 HTML
```

## Progress

- [x] Stage 1: Detailed plan + original Q&A (`plan/01_plan_and_qa.md`)
- [x] Stage 2 ①: Friendly Primer manuscript (`textbook/`)
- [x] Stage 2 ②: Lab member dialogue manuscript (`dialogue/`)
- [x] Stage 3: Final pages with figures (`index.html`, `textbook.html`, `dialogue.html`, `practice/index.html`)
- [x] 8 pixel-art cover and scene images (cover, chapters 1·8·10·14·17·18, practice workbook) — prompts in `images/PROMPTS_GPT.md`

## Chapter overview

| Part | Chapter | Questions addressed |
| --- | --- | --- |
| Start | 0 | The flow of the fish weight prediction task |
| Part 1 | 1~6 | Why re-examine coefficients already found (calibration; the difference between learning and checking) |
| Part 2 | 7~12 | How to find them without a formula (linear and nonlinear; slope; differentiate and set to 0; finding them first from training data) |
| Part 3 | 13~15 | What people decide in the search process (two search methods, learning rate, parameters and hyperparameters) |
| Part 4 | 16~19 | Why split the computation (batches and epochs, computational cost, shuffling, time series, ensembles) |
| Part 5: Applications | 20~27 | Gradient descent through patents (the cost bowl, standardization, automatic learning-rate adjustment patent, memory lifetime prediction patent, foldable phone proposal) |
| Part 6 Next steps | 28~33 | Refined versions of gradient descent (momentum, AdaGrad, RMSprop, Adam, AdamW) |

The detailed chapter structure, explanation principles, and notation rules are in `plan/01_plan_and_qa.md`.

Written by Ahn Sangsun (CEO, M-Robo Inc.)

## Supplement after persona review (2026-12-18)

- Dialogue version: confirmation questions (20 in total) with collapsible answers in each chapter; three AI judgment spots (chapters 2, 14, 17)
- Textbook version: collapsible answers for each confirmation question; confirmation questions added to chapters 5, 6, and 19
- Link to the same chapter in the other version (beside each chapter title); on the first screen, a body table of contents and "At a Glance — 8 Scenes"
- "Take a Breather" in chapters 11, 14, and 18; "At Work" in chapters 14, 17, and 19
- Accuracy: source citations for the starting batch size (Bengio 2012, Masters & Luschi 2018); ResNet-50 compute units (about 4 billion multiplications, about 8 billion including additions); notation of the difference between the Figure 15 reproduced curve and the notebook values
- Practice Workshop: four scenes (1 Coefficient Check Room, 2 Learning Rate Lab, 3 Fish Scale Lab, 4 Batch Calculation Room) and 12 missions

## Part 6 Next steps (2027-01-01)

Chapters 28–33 cover methods that refine the direction and the size of the change. A person still sets the one overall learning rate. They use the same fish data as the main text, but add a model with two coefficients (weight = a × length + b × length³) to show in numbers that "when steepness differs by direction, one learning rate isn’t enough."

| Method | Learning rate | First arrival | Cost after 1,000 steps |
| --- | --- | --- | --- |
| Gradient descent | 0.0037 | 552 steps | 0.1984 |
| AdaGrad | 1.0 | 63 steps | 0.1984 |
| RMSprop | 0.25 | 32 steps | **5.4276** |
| RMSprop | 0.01 | 167 steps | 0.2068 |
| Adam | 0.5 | 63 steps | 0.1984 |

- In this bowl, the direction that curves most sharply is about 430 times sharper than the gentlest one, and the learning rate limit for gradient descent is about 0.0037.
- Chapter 29 shows side by side, in two rows, when momentum helps and when it hurts (67 steps → 28 steps at learning rate 0.0002, 5 steps → 14 steps at 0.002, and 552 steps → 119 steps on the 2-coefficient model).
- The 32 steps for RMSprop (0.25) is the moment it brushed past the bottom; after that it hovers at 5.43. We list the first arrival and where it ends up staying separately.
- Interactive Figures 23·24, Practice Lab ⑦ Method Comparison Room (3 missions), and “Refined versions of gradient descent” in the one-page summary all connect to Part 6.
- Number check: `python3 tools/check/part6_optimizers.py`

## Part 5 Applied Edition (planning stage, 2026-12-18)

We planned an applied edition (chapters 20–27) covering Assignment 2, "Gradient Descent Seen Through Patents." The plan is in `plan/02_applied_plan.md`; the source materials are in `assets/source/applied/` (the Assignment 2 proposal in HTML, and the patent gazette PDFs for registered patents 10-2610185 and 10-2689776).

- [x] Step 1: Applied edition plan (chapter structure, Figures 16–27, character assignments, accuracy review notes)
- [x] Decision: numbers follow the original report (the figures from the assignment sheet are also shown in the text); no restriction on release timing (answer guide)
- [x] Step 2: Textbook and dialogue scripts for chapters 20–27 (`textbook/05_part5_applied.md`, `dialogue/05_part5_applied.md`)
- [x] Step 3: Figures 16–21 (the 12 figures in the plan are merged into 6); Practice Workshop ⑤ Learning Rate Auto-Search Tool and ⑥ Lifespan Prediction Calculator
- [x] Four scene illustrations (chapters 21, 25, 26, and 27)

---

<a id="zh"></a>

# 从零开始的梯度下降 (gradient_descent_zero_lab)

以鱼重预测任务为例，从头跟随 calibration → 梯度下降 → 梯度 → 学习率 → 批次与 epoch 的解说内容。
用小数字示例（3 条鱼、12 条鱼）代替公式进行说明。

## 语言

本系列有韩文原版以及 6 种外语版本。

- 选择方法：在页面顶部菜单的 🌐 语言选择框或右下角的 🌐 横幅中选择。所选语言会记录在浏览器中。
- 自动切换：首次访问韩文页面时，若浏览器语言是支持的语言，会自动切换到该语言版本。通过翻译版地址进入则直接打开。
- 在网址末尾加上 `?lang=en` 等可直接以该语言打开。
- 语言版文件的命名为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接查看 |
|---|---|---|
| 한국어 | `index.html` | [直接查看](https://adminmrobo.github.io/gradient_descent_zero_lab/index.html) |
| English | `index.en.html` | [直接查看](https://adminmrobo.github.io/gradient_descent_zero_lab/index.en.html) |
| 中文 | `index.zh.html` | [直接查看](https://adminmrobo.github.io/gradient_descent_zero_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [直接查看](https://adminmrobo.github.io/gradient_descent_zero_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接查看](https://adminmrobo.github.io/gradient_descent_zero_lab/index.uz.html) |
| Русский | `index.ru.html` | [直接查看](https://adminmrobo.github.io/gradient_descent_zero_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接查看](https://adminmrobo.github.io/gradient_descent_zero_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 两个版本

| 版本 | 文件夹 | 内容 |
| --- | --- | --- |
| 亲切的入门教材 | `textbook/` | 按“需要 → 数字示例 → 术语名称”的顺序，循序渐进地讲解 |
| 研究所成员的对话 | `dialogue/` | 由 Sia、Moa、Haru 提问，主判（机器学习）、果蝇（深度学习）、博士（综合）回答，X1~X3 协助的对话形式 |

两个版本使用相同的章节号（第0~33章）、相同的数字示例和相同的图。读其中一个版本时卡住了，可以跳到另一个版本的同一章来确认。

## 页面

| 页面 | 内容 |
| --- | --- |
| `index.html` | 首页：选择两个版本、地图、插图集 |
| `textbook.html` | 亲切的入门教材（含 16 张插图） |
| `dialogue.html` | 研究所成员的对话（含 16 张插图） |
| `practice/index.html` | 最后一章 · 实战练习场（7个场景，21个任务） |

修改原稿（`textbook/`、`dialogue/` 中的 markdown）后，运行 `python3 build.py` 即可重新生成两个页面。启用 GitHub Pages（Settings → Pages → main 分支 / 根目录）后，即可通过公开地址访问。

## 文件夹结构

```
plan/      1단계 기획안과 질의응답 원본 (76문항, 정정 메모 포함)
textbook/  친절한 기본서 버전
dialogue/  연구소 식구들의 대화 버전
assets/    두 버전이 함께 쓰는 그림과 스타일
  figures/ 동적 그림 15종 (그림 1~11, 원 보고서를 다시 그린 그림 12~15)
  vendor/  Chart.js 4.4.1 (MIT)
practice/  실전 연습장
images/    표지·장면 그림(WebP), 캐릭터 표정(chars/), 그림 요청문, 공유 미리보기(og.jpg)
  source/  출발 자료: 과제 1. 경사하강법 실습 보고서 원본 HTML
```

## 进度

- [x] 第 1 阶段：详细策划案 + 问答原稿 (`plan/01_plan_and_qa.md`)
- [x] 第 2 阶段 ①：亲切入门教材原稿 (`textbook/`)
- [x] 第 2 阶段 ②：研究所成员对话原稿 (`dialogue/`)
- [x] 第 3 阶段：插入插图的最终页面 (`index.html`、`textbook.html`、`dialogue.html`、`practice/index.html`)
- [x] 像素风封面与场景插图 8 张（封面、第 1·8·10·14·17·18 章、实战练习室）— 请求文字见 `images/PROMPTS_GPT.md`

## 章节结构概要

| 部分 | 章 | 讨论的问题 |
| --- | --- | --- |
| 出发 | 0 | 鱼重预测任务的流程 |
| 第 1 部分 | 1~6 | 为什么要重新查看已求得的系数（calibration，学习与检查的区别） |
| 第 2 部分 | 7~12 | 没有计算公式时如何求出（线性与非线性、梯度、求导并令其为 0、先用训练数据求出） |
| 第 3 部分 | 13~15 | 寻找过程中人需要决定什么（两种寻找方法、学习率、参数与超参数） |
| 第 4 部分 | 16~19 | 为什么要分开计算（批次与 epoch、计算量、打乱、时间序列、集成） |
| 第 5 部分 应用篇 | 20~27 | 从专利看梯度下降（cost 碗、标准化、学习率自动调整专利、内存寿命预测专利、可折叠手机提案） |
| 第6部分 下一步 | 28~33 | 改良梯度下降的方法（动量、AdaGrad、RMSprop、Adam、AdamW） |

详细的章节结构、说明原则和符号规则见 `plan/01_plan_and_qa.md`。

文 · 安相善（(株)M-Robo 代表）

## 人设检验后的补充（2026-12-18）

- 对话版：每章有确认问题（共20个）和可折叠的答案，AI判断栏目3处（第2、14、17章）
- 基础版：每个确认问题有可折叠的答案，第5、6、19章新增确认问题
- 两版同一章之间的链接（位于章标题旁），首页有正文目录和「一览 — 8个场景」
- 第11、14、18章「稍作休息也可以」，第14、17、19章「在工作中」
- 准确性：批量大小起始值补充出处（Bengio 2012，Masters·Luschi 2018），ResNet-50计算量单位（乘法约40亿，含加法约80亿），图15复现曲线与笔记本数值差异的标注
- 实战练习场：4个场景（① 系数检查室 ② 学习率实验台 ③ 鱼秤研究室 ④ 批量计算室），12个任务

## 第6部分 下一步（2027-01-01）

第28~33章加入了打磨方向与改变量的方法。整体学习率这一个数仍然由人来定。沿用正篇的鱼数据，再加上有两个系数的模型（重量 = a × 长度 + b × 长度³），用数字展示“各方向陡度不同时，只用一个学习率行不通”。

| 方法 | 学习率 | 第一次到达 | 1,000次后的 cost |
| --- | --- | --- | --- |
| 梯度下降 | 0.0037 | 552次 | 0.1984 |
| AdaGrad | 1.0 | 63次 | 0.1984 |
| RMSprop | 0.25 | 32次 | **5.4276** |
| RMSprop | 0.01 | 167次 | 0.2068 |
| Adam | 0.5 | 63次 | 0.1984 |

- 这个碗弯曲得最急的方向比最平缓的方向急约430倍，梯度下降的学习率上限约为 0.0037。
- 第29章用并排的两行展示动量何时有帮助、何时吃亏（学习率 0.0002 时67次 → 28次，0.002 时5次 → 14次，在2个系数的模型上552次 → 119次）。
- RMSprop（0.25）的32次只是擦过谷底的瞬间，之后在 5.43 处徘徊。第一次到达的时间和最后停留的位置分开记录。
- 动态图23·24、实战练习场 ⑦ 方法比较室（3个任务），以及一页总结中的「改良梯度下降的方法」，都与第6部分相衔接。
- 数字核对：`python3 tools/check/part6_optimizers.py`

## 第5部分 应用篇（规划阶段，2026-12-18）

规划了以作业2《从专利看梯度下降》为主题的应用篇（第20~27章）。规划方案见 `plan/02_applied_plan.md`，原始资料见 `assets/source/applied/`（作业2提案书HTML，已注册专利10-2610185、10-2689776的公报PDF）。

- [x] 第1阶段：应用篇规划方案（章节结构、图16~27、角色分配、准确性检查备忘）
- [x] 决定：数字以原报告为准（题目中的数字在正文中一并标注），公开时间不作限制（解说书）
- [x] 第2阶段：基础版与对话版原稿第20~27章（`textbook/05_part5_applied.md`，`dialogue/05_part5_applied.md`）
- [x] 第3阶段：图16~21（将规划方案中的12个合并为6个），实战练习场⑤ 学习率自动搜索器 · ⑥ 寿命预测计算器
- [x] 场景插图4张（第21、25、26、27章）

---

<a id="ja"></a>

# ゼロから始める勾配降下法 (gradient_descent_zero_lab)

魚の重さ予測という一つの課題で、calibration → 勾配降下法 → 傾き → 学習率 → バッチ・エポックまで、最初から順にたどる解説コンテンツです。
数式より小さな数字の例(魚 3 匹、12 匹)で説明します。

## 言語

このシリーズは、韓国語の原本と外国語版 6 つで見ることができます。

- 選び方: 画面上部のメニューの 🌐 言語選択ボックスか、右下の 🌐 バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え: 韓国語のページに初めて入ると、ブラウザの言語が対応言語のときはその言語版へ移ります。翻訳版のアドレスで入った場合はそのまま開きます。
- アドレスの最後に `?lang=en` のように付けると、その言語で直接開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/gradient_descent_zero_lab/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/gradient_descent_zero_lab/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/gradient_descent_zero_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/gradient_descent_zero_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/gradient_descent_zero_lab/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/gradient_descent_zero_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/gradient_descent_zero_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 二つのバージョン

| バージョン | フォルダ | 内容 |
| --- | --- | --- |
| やさしい基本書 | `textbook/` | 章ごとに必要性 → 数字の例 → 用語の名前の順で、丁寧に説明 |
| 研究所のみんなの対話 | `dialogue/` | シア・モア・ハルが質問し、アバボット(機械学習)・ショウジョウバエ(深層学習)・博士(総合)が答え、X1~X3が手伝う対話形式 |

二つの版は、同じ章番号（0〜33章）、同じ数字の例、同じ図を使います。片方を読んでいてつまずいたら、もう片方の同じ章に移って確かめられます。

## ページ

| ページ | 内容 |
| --- | --- |
| `index.html` | 最初の画面: 二つのバージョンの選択、地図、図の集まり |
| `textbook.html` | やさしい基本書(図 16 点を含む) |
| `dialogue.html` | 研究所のみんなの対話(図 16 点を含む) |
| `practice/index.html` | 最後の章 · 実践演習場（場面7つ、ミッション21個） |

原稿(`textbook/`、`dialogue/`の markdown)を直したあと `python3 build.py` を実行すると、二つのページが再生成されます。GitHub Pages を有効にすると(Settings → Pages → main ブランチ / ルート)、すぐに公開アドレスで見られます。

## フォルダ構成

```
plan/      1단계 기획안과 질의응답 원본 (76문항, 정정 메모 포함)
textbook/  친절한 기본서 버전
dialogue/  연구소 식구들의 대화 버전
assets/    두 버전이 함께 쓰는 그림과 스타일
  figures/ 동적 그림 15종 (그림 1~11, 원 보고서를 다시 그린 그림 12~15)
  vendor/  Chart.js 4.4.1 (MIT)
practice/  실전 연습장
images/    표지·장면 그림(WebP), 캐릭터 표정(chars/), 그림 요청문, 공유 미리보기(og.jpg)
  source/  출발 자료: 과제 1. 경사하강법 실습 보고서 원본 HTML
```

## 進行状況

- [x] 第 1 段階: 詳細な企画案 + 質疑応答の原本 (`plan/01_plan_and_qa.md`)
- [x] 第 2 段階 ①: やさしい基本書の原稿 (`textbook/`)
- [x] 第 2 段階 ②: 研究所のみんなの対話の原稿 (`dialogue/`)
- [x] 第 3 段階: 図を入れた最終ページ (`index.html`、`textbook.html`、`dialogue.html`、`practice/index.html`)
- [x] ピクセルアートの表紙・場面の絵 8 枚(表紙、1・8・10・14・17・18 章、実戦練習場) — 依頼文は `images/PROMPTS_GPT.md`

## 章構成の要約

| 部 | 章 | 扱う問い |
| --- | --- | --- |
| 出発 | 0 | 魚の重さ予測の課題の流れ |
| 第 1 部 | 1~6 | すでに求めた係数をなぜもう一度見るのか (calibration、学習と点検の違い) |
| 第 2 部 | 7~12 | 計算式がないとどう求めるか (線形・非線形、傾き、微分して 0、訓練データで先に求める) |
| 第 3 部 | 13~15 | 求める過程で人が決めることは何か (二つの求め方、学習率、パラメータとハイパーパラメータ) |
| 第 4 部 | 16~19 | なぜ分けて計算するのか (バッチ・エポック、計算量、シャッフル・時系列・アンサンブル) |
| 第 5 部 活用編 | 20~27 | 特許で見る勾配降下法 (コストの器、標準化、学習率自動調節の特許、メモリ寿命予測の特許、折りたたみスマホの提案書) |
| 第6部 次の一歩 | 28~33 | 勾配降下法を手直しした方法（モメンタム、AdaGrad、RMSprop、Adam、AdamW） |

詳しい章構成、説明の原則、記号の規則は `plan/01_plan_and_qa.md` にあります。

文・アン・サンソン ((株)M-Robo 代表)

## ペルソナ検査後の補足 (2026-12-18)

- 対話版：各章の確認クイズ（20問）と折りたたみの答え、AIの判断コーナー3か所（2・14・17章）
- 基本書：確認クイズごとに折りたたみの答え、5・6・19章に確認クイズを追加
- 二つのバージョンを同じ章へ移動するリンク（章タイトルの横）、最初の画面に本文の目次と「ひと目で見る — 8場面」
- 11・14・18章「ひと休みしてもいいですよ」、14・17・19章「仕事では」
- 正確性：バッチサイズの出発値に出典（Bengio 2012、Masters・Luschi 2018）、ResNet-50の計算量の単位（掛け算約40億、足し算を含めると約80億）、図15の再現曲線とノートブックの値の差の表記
- 実践練習場：場面4つ（①係数点検室 ②学習率の実験台 ③魚の天秤研究室 ④バッチ計算室）、ミッション12個

## 第6部 次の一歩 (2027-01-01)

方向と変える量を整える方法を28〜33章に入れました。全体の学習率1つは今までどおり人が決めます。本編の魚のデータをそのまま使い、係数が2つのモデル（重さ = a × 長さ + b × 長さ³）を加えて、「方向ごとに急さが違うと、学習率1つではうまくいかない」ことを数字で示します。

| 方法 | 学習率 | 初めて届いた回 | 1,000回後のcost |
| --- | --- | --- | --- |
| 勾配降下法 | 0.0037 | 552回 | 0.1984 |
| AdaGrad | 1.0 | 63回 | 0.1984 |
| RMSprop | 0.25 | 32回 | **5.4276** |
| RMSprop | 0.01 | 167回 | 0.2068 |
| Adam | 0.5 | 63回 | 0.1984 |

- このお椀は、最も急に曲がる方向が最も緩やかな方向より約430倍急で、勾配降下法の学習率の限界は約0.0037です。
- 29章では、モメンタムがいつ役立ち、いつ損になるかを2行並べて示します（学習率0.0002で67回 → 28回、0.002で5回 → 14回、2係数モデルでは552回 → 119回）。
- RMSprop（0.25）の32回は底をかすめて通り過ぎた瞬間で、その後は5.43あたりをぐるぐる回ります。初めて届いた回と、最後にとどまる場所を分けて書きました。
- 動く図23·24、実践演習場 ⑦ 方法比較室（ミッション3個）、1枚まとめの「勾配降下法を手直しした方法」が第6部とつながっています。
- 数字の検算: `python3 tools/check/part6_optimizers.py`

## 第5部 応用編（企画段階、2026-12-18）

課題2「特許で見る勾配降下法」を扱う応用編（20〜27章）を企画しました。企画案は `plan/02_applied_plan.md`、原資料は `assets/source/applied/`（課題2の提案書HTML、登録特許10-2610185・10-2689776の公報PDF）にあります。

- [x] 第1段階：応用編の企画案（章構成、図16〜27、キャラクターの配置、正確性チェックのメモ）
- [x] 決定：数字は原報告書基準（問題文の数字は本文にも併記）、公開時期の制限なし（解説書）
- [x] 第2段階：基本書・対話原稿 20〜27章（`textbook/05_part5_applied.md`、`dialogue/05_part5_applied.md`）
- [x] 第3段階：図16〜21（企画案の12個を6個にまとめる）、実践練習場 ⑤ 学習率の自動探索器 ・ ⑥ 寿命予測計算機
- [x] 場面の絵4枚（21・25・26・27章）

---

<a id="uz"></a>

# Noldan boshlangan gradiyent tushish (gradient_descent_zero_lab)

Baliq vaznini bashorat qilish vazifasi bilan calibration → gradiyent tushish → gradiyent → oʻrganish tezligi → partiya va epoxagacha boshidan kuzatib boriladigan tushuntirish kontenti.
Formulalar oʻrniga kichik raqamli misollar (3 ta va 12 ta baliq) bilan tushuntiriladi.

## Til

Bu seriya koreys asl nusxasi va 6 ta chet tilidagi versiyada koʻrish mumkin.

- Tanlash: sahifaning yuqori menyusidagi 🌐 til tanlash katagi yoki pastki oʻng burchakdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda saqlanadi.
- Avtomatik oʻtish: koreys sahifasiga birinchi kirganda, brauzer tili qoʻllab-quvvatlanadigan boʻlsa, oʻsha tildagi versiyaga oʻtiladi. Tarjima manzili bilan kirsangiz, oʻsha holicha ochiladi.
- Manzil oxiriga `?lang=en` kabi qoʻshsangiz, oʻsha tilda darhol ochiladi.
- Til fayllari `nom.tilkodi.html` shaklida.

<!-- i18n:langtable -->
| Til | Fayl nomi | Ochish |
|---|---|---|
| 한국어 | `index.html` | [Ochish](https://adminmrobo.github.io/gradient_descent_zero_lab/index.html) |
| English | `index.en.html` | [Ochish](https://adminmrobo.github.io/gradient_descent_zero_lab/index.en.html) |
| 中文 | `index.zh.html` | [Ochish](https://adminmrobo.github.io/gradient_descent_zero_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Ochish](https://adminmrobo.github.io/gradient_descent_zero_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ochish](https://adminmrobo.github.io/gradient_descent_zero_lab/index.uz.html) |
| Русский | `index.ru.html` | [Ochish](https://adminmrobo.github.io/gradient_descent_zero_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ochish](https://adminmrobo.github.io/gradient_descent_zero_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Ikki versiya

| Versiya | Papka | Mazmun |
| --- | --- | --- |
| Sodda qoʻllanma | `textbook/` | Har bob «kerak boʻlish» → raqamli misol → atamalar tartibida sodda tushuntiriladi |
| Tadqiqot xodimlari suhbati | `dialogue/` | Siya, Moa va Haru savol beradi, AbaBot (mashinaviy oʻrganish), Meva pashshasi (chuqur oʻrganish) va Doktor javob beradi, X1–X3 yordam beradi — suhbat shaklidagi versiya |

Ikkala versiyada bob raqamlari (0~33-boblar), sonli misollar va rasmlar bir xil. Birini oʻqiyotib qiynalsangiz, boshqa versiyaning xuddi shu bobiga oʻtib tekshirib olishingiz mumkin.

## Sahifalar

| Sahifalar | Mazmun |
| --- | --- |
| `index.html` | Bosh sahifa: ikki versiyani tanlash, xarita, rasmlar toʻplami |
| `textbook.html` | Sodda qoʻllanma (16 ta rasm bilan) |
| `dialogue.html` | Tadqiqot xodimlari suhbati (16 ta rasm bilan) |
| `practice/index.html` | Oxirgi bob · Amaliy mashq maydoni (7 ta sahna, 21 ta missiya) |

Matnni (`textbook/`, `dialogue/` dagi markdown) tahrirlagach `python3 build.py` ni ishga tushiring — ikki sahifa qayta yaratiladi. GitHub Pages yoqilsa (Settings → Pages → main shoxobchasi / ildiz), ochiq manzildan darhol koʻrish mumkin.

## Papka tuzilishi

```
plan/      1단계 기획안과 질의응답 원본 (76문항, 정정 메모 포함)
textbook/  친절한 기본서 버전
dialogue/  연구소 식구들의 대화 버전
assets/    두 버전이 함께 쓰는 그림과 스타일
  figures/ 동적 그림 15종 (그림 1~11, 원 보고서를 다시 그린 그림 12~15)
  vendor/  Chart.js 4.4.1 (MIT)
practice/  실전 연습장
images/    표지·장면 그림(WebP), 캐릭터 표정(chars/), 그림 요청문, 공유 미리보기(og.jpg)
  source/  출발 자료: 과제 1. 경사하강법 실습 보고서 원본 HTML
```

## Jarayon holati

- [x] 1-bosqich: batafsil reja + savol-javob asl nusxasi (`plan/01_plan_and_qa.md`)
- [x] 2-bosqich ①: sodda qoʻllanma matni (`textbook/`)
- [x] 2-bosqich ②: tadqiqot xodimlari suhbati matni (`dialogue/`)
- [x] 3-bosqich: rasmli yakuniy sahifalar (`index.html`, `textbook.html`, `dialogue.html`, `practice/index.html`)
- [x] Piksel-art muqova va sahna rasmlari 8 ta (muqova, 1·8·10·14·17·18-boblar, amaliy daftar) — soʻrov matni `images/PROMPTS_GPT.md` da

## Boblar qisqacha

| Qism | Bob | Savol |
| --- | --- | --- |
| Boshlanish | 0 | Vazn bashorati vazifasi oqimi |
| 1-qism | 1~6 | Allaqachon topilgan koeffitsiyentni nega qayta koʻramiz (calibration, oʻrganish va tekshirishning farqi) |
| 2-qism | 7~12 | Hisoblash formulasi boʻlmasa qanday topiladi (chiziqli va chiziqsiz, gradiyent, differensialni nolga tenglash, avval maʼlumotlar bilan topish) |
| 3-qism | 13~15 | Topish jarayonida odam nimani belgilaydi (ikki topish usuli, oʻrganish tezligi, parametr va giperparametr) |
| 4-qism | 16~19 | Nega boʻlib hisoblaymiz (partiya va epoxa, hisoblash hajmi, aralashtirish, vaqt qatori, ansambl) |
| 5-qism amaliy qism | 20~27 | Patent orqali gradiyent tushish (cost idishi, standartlashtirish, oʻrganish tezligini avtomatik sozlash patenti, xotira umrini bashorat qilish patenti, burmali telefon taklifi) |
| 6-qism Keyingi qadam | 28~33 | Gradiyent tushishni takomillashtirgan usullar (Momentum, AdaGrad, RMSprop, Adam, AdamW) |

Batafsil bob tuzilishi, bayon qoidalari va belgilar qoidasi `plan/01_plan_and_qa.md` da.

Muallif — Ahn Sangsun (M-Robo kompaniyasi rahbari)

## Persona tekshiruvidan keyingi tuzatish (2026-12-18)

- Suhbat versiyasi: har bobda tekshiruv savollari (20 ta) va ochiladigan javoblar, AI hukm bo‘limlari (2, 14, 17-boblar)
- Asosiy darslik: har tekshiruv savoli uchun ochiladigan javob, 5 va 6, 19-boblarga tekshiruv savollari qo‘shildi
- Ikki versiya o‘rtasida bir xil bobga o‘tish havolalari (bob sarlavhasi yonida), bosh sahifada matn mundarijasi va «Bir qarashda — 8 sahna»
- 11, 14, 18-boblarda «Dam olsangiz ham bo‘ladi», 14, 17, 19-boblarda «Ishda»
- Aniqlik: boshlang‘ich partiya hajmi uchun manba (Bengio 2012, Masters·Luschi 2018), ResNet-50 hisoblash hajmi birligi (ko‘paytirish taxminan 4 mlrd, qo‘shishni ham hisobga olganda taxminan 8 mlrd), 15-rasmdagi qayta chizilgan egri chiziq va daftardagi qiymat farqi belgilandi
- Amaliy mashq xonasi: 4 ta sahna (① koeffitsiyent tekshiruv xonasi ② o‘rganish tezligi tajriba stoli ③ baliq tarozisi laboratoriyasi ④ partiya hisoblash xonasi), 12 ta topshiriq

## 6-qism Keyingi qadam (2027-01-01)

Yoʻnalish va oʻzgartirish miqdorini sayqallaydigan usullar 28~33-boblarga kiritildi. Bitta umumiy oʻrganish tezligini baribir inson belgilaydi. Asosiy qismdagi baliq maʼlumotlari oʻzicha ishlatiladi, unga ikki koeffitsiyentli model (vazn = a × uzunlik + b × uzunlik³) qoʻshilib, “yoʻnalishlarning tikligi har xil boʻlsa, bitta oʻrganish tezligi yetmaydi” degani sonlarda koʻrsatiladi.

| Usul | O‘rganish tezligi | Birinchi yetgan payti | 1,000 martadan keyingi cost |
| --- | --- | --- | --- |
| Gradiyent tushish | 0.0037 | 552 marta | 0.1984 |
| AdaGrad | 1.0 | 63 marta | 0.1984 |
| RMSprop | 0.25 | 32 marta | **5.4276** |
| RMSprop | 0.01 | 167 marta | 0.2068 |
| Adam | 0.5 | 63 marta | 0.1984 |

- Bu kosada eng keskin egiladigan yoʻnalish eng yotiq yoʻnalishdan taxminan 430 baravar keskin, gradiyent tushishning oʻrganish tezligi chegarasi esa taxminan 0.0037.
- 29-bob momentum qachon yordam berishini va qachon zarar qilishini ikki qatorda yonma-yon koʻrsatadi (oʻrganish tezligi 0.0002 da 67 marta → 28 marta, 0.002 da 5 marta → 14 marta, 2 koeffitsiyentli modelda 552 marta → 119 marta).
- RMSprop (0.25) ning 32 martasi tubga tegib oʻtgan lahza, undan keyin 5.43 atrofida aylanib yuradi. Birinchi yetgan payti va oxirida qoladigan joyi alohida yozilgan.
- Harakatli 23 va 24-rasmlar, amaliy mashq maydonidagi ⑦ Usullarni taqqoslash xonasi (3 ta missiya) va bir varaqli xulosadagi “Gradiyent tushishni takomillashtirgan usullar” 6-qism bilan bogʻlangan.
- Sonlarni tekshirish: `python3 tools/check/part6_optimizers.py`

## 5-qism: Amaliy qism (rejalashtirish bosqichi, 2026-12-18)

2-topshiriq «Patent orqali gradiyent tushish» mavzusidagi amaliy qism (20–27-boblar) rejalashtirildi. Reja `plan/02_applied_plan.md` da, manba materiallari `assets/source/applied/` da (2-topshiriq taklif hujjati HTML, ro‘yxatdan o‘tgan patent 10-2610185 va 10-2689776 e’lon PDF lari).

- [x] 1-bosqich: amaliy qism rejasi (bob tuzilmasi, 16–27-rasmlar, personajlar taqsimoti, aniqlik tekshiruvi eslatmalari)
- [x] Qaror: raqamlar asl hisobot bo‘yicha (masala daftaridagi raqamlar matnda birga ko‘rsatiladi), nashr vaqtiga cheklov yo‘q (qo‘llanma)
- [x] 2-bosqich: asosiy darslik va suhbat matnlari 20–27-boblar (`textbook/05_part5_applied.md`, `dialogue/05_part5_applied.md`)
- [x] 3-bosqich: 16–21-rasmlar (rejadagi 12 ta rasm 6 taga birlashtirildi), amaliy mashq xonasi ⑤ o‘rganish tezligini avtomatik qidiruvchi · ⑥ xizmat muddatini bashorat qiluvchi hisoblagich
- [x] Sahna rasmlari 4 ta (21, 25, 26, 27-boblar)

---

<a id="ru"></a>

# Градиентный спуск с нуля (gradient_descent_zero_lab)

Пояснительный материал, который на одной задаче предсказания веса рыбы проходит от калибровки → градиентного спуска → градиента → скорости обучения → пакетов и эпох.
Вместо формул — примеры на маленьких числах (3 и 12 рыб).

## Языки

Эту серию можно читать на корейском оригинале и на 6 иностранных языках.

- Выбор: в верхнем меню выберите поле 🌐 языка или баннер 🌐 в правом нижнем углу. Выбранный язык запоминается браузером.
- Автопереход: при первом открытии корейской страницы, если язык браузера поддерживается, страница переходит на соответствующий языковой вариант. Если вы открыли адрес переводной версии, она откроется как есть.
- Чтобы открыть сразу на нужном языке, добавьте к адресу, например, `?lang=en`.
- Файлы языковых версий имеют вид `имя.код_языка.html`.

<!-- i18n:langtable -->
| Языки | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/gradient_descent_zero_lab/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/gradient_descent_zero_lab/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/gradient_descent_zero_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/gradient_descent_zero_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/gradient_descent_zero_lab/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/gradient_descent_zero_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/gradient_descent_zero_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Две версии

| Версия | Папка | Содержание |
| --- | --- | --- |
| Дружелюбный базовый учебник | `textbook/` | Объяснение шаг за шагом: зачем нужно → числовой пример → названия терминов |
| Диалог сотрудников лаборатории | `dialogue/` | Диалоговая форма: Сия, Моа и Хару задают вопросы, Исследователь-дрозофила (машинное обучение), АбаБот (глубокое обучение) и Доктор (сводный ответ) отвечают, X1–X3 помогают |

В обеих версиях одинаковые номера глав (0–33), одинаковые числовые примеры и одинаковые рисунки. Если застряли в одной версии, можно перейти к той же главе в другой и проверить.

## Страницы

| Страницы | Содержание |
| --- | --- |
| `index.html` | Первая страница: выбор двух версий, карта, галерея картинок |
| `textbook.html` | Дружелюбный базовый учебник (с 16 картинками) |
| `dialogue.html` | Диалог сотрудников лаборатории (с 16 картинками) |
| `practice/index.html` | Последняя глава · Практикум (7 сцен, 21 миссия) |

После правки исходников (markdown в `textbook/`, `dialogue/`) запустите `python3 build.py` — обе страницы пересоберутся. Если включить GitHub Pages (Settings → Pages → ветка main / корень), страницы открываются по публичному адресу.

## Состав папок

```
plan/      1단계 기획안과 질의응답 원본 (76문항, 정정 메모 포함)
textbook/  친절한 기본서 버전
dialogue/  연구소 식구들의 대화 버전
assets/    두 버전이 함께 쓰는 그림과 스타일
  figures/ 동적 그림 15종 (그림 1~11, 원 보고서를 다시 그린 그림 12~15)
  vendor/  Chart.js 4.4.1 (MIT)
practice/  실전 연습장
images/    표지·장면 그림(WebP), 캐릭터 표정(chars/), 그림 요청문, 공유 미리보기(og.jpg)
  source/  출발 자료: 과제 1. 경사하강법 실습 보고서 원본 HTML
```

## Ход работы

- [x] Этап 1: подробный план + исходные вопросы и ответы (`plan/01_plan_and_qa.md`)
- [x] Этап 2 ①: текст дружелюбного базового учебника (`textbook/`)
- [x] Этап 2 ②: текст диалога сотрудников лаборатории (`dialogue/`)
- [x] Этап 3: финальные страницы с картинками (`index.html`, `textbook.html`, `dialogue.html`, `practice/index.html`)
- [x] 8 пиксель-арт картинок — обложка, сцены глав 1, 8, 10, 14, 17, 18 и практикум (запросы — `images/PROMPTS_GPT.md`)

## Краткое содержание глав

| Часть | Глава | Какие вопросы рассматриваются |
| --- | --- | --- |
| Старт | 0 | Ход задачи предсказания веса рыбы |
| Часть 1 | 1~6 | Зачем снова смотреть на уже найденные коэффициенты (калибровка, разница между обучением и проверкой) |
| Часть 2 | 7~12 | Как найти, если формулы нет (линейная и нелинейная, градиент, дифференцирование и приравнивание к 0, сначала по обучающим данным) |
| Часть 3 | 13~15 | Что человек решает в процессе поиска (два способа поиска, скорость обучения, параметры и гиперпараметры) |
| Часть 4 | 16~19 | Зачем делить вычисления (пакеты и эпохи, объём вычислений, перемешивание, временные ряды, ансамбли) |
| Часть 5 — прикладная | 20~27 | Градиентный спуск через патенты (чаша cost, стандартизация, патент на автоматическую регулировку скорости обучения, патент на прогноз срока службы памяти, предложение по складным телефонам) |
| Часть 6. Следующий шаг | 28~33 | Доработанные версии градиентного спуска (импульс, AdaGrad, RMSprop, Adam, AdamW) |

Подробный состав глав, принципы объяснения и правила обозначений — в `plan/01_plan_and_qa.md`.

Текст · Ан Сансун (генеральный директор M-Robo)

## Доработка после проверки персонаж (2026-12-18)

- Версия диалога: в каждой главе контрольные вопросы (20 шт.) со сворачиваемыми ответами, три врезки «Суждение ИИ» (гл. 2, 14, 17)
- Базовая книга: сворачиваемые ответы к контрольным вопросам, добавлены контрольные вопросы в гл. 5, 6 и 19
- Ссылка на ту же главу в другой версии (рядом с заголовком главы), на первом экране — оглавление основного текста и «Обзор — 8 сцен»
- «Можно и передохнуть» в гл. 11, 14 и 18, «На практике» в гл. 14, 17 и 19
- Точность: для стартового значения размера батча даны источники (Bengio 2012, Masters·Luschi 2018), единицы вычислений ResNet-50 (около 4 млрд умножений, около 8 млрд с учётом сложений), отметка о расхождении кривой рис. 15 с значениями в блокноте
- Тренировочная площадка: 4 сцены (① Проверка коэффициентов ② Экспериментальный стенд скорости обучения ③ Лаборатория весов для рыбы ④ Расчётная комната батча), 12 заданий

## Часть 6. Следующий шаг (2027-01-01)

В главы 28–33 добавлены методы, которые уточняют направление и величину изменения. Одну общую скорость обучения по-прежнему задаёт человек. Данные о рыбах из основной части те же, но добавлена модель с двумя коэффициентами (вес = a × длина + b × длина³), чтобы на числах показать: «если крутизна направлений разная, одной скорости обучения мало».

| метод | Скорость обучения | Первое достижение дна | cost через 1 000 шагов |
| --- | --- | --- | --- |
| Градиентный спуск | 0.0037 | 552 шага | 0.1984 |
| AdaGrad | 1.0 | 63 шага | 0.1984 |
| RMSprop | 0.25 | 32 шага | **5.4276** |
| RMSprop | 0.01 | 167 шагов | 0.2068 |
| Adam | 0.5 | 63 шага | 0.1984 |

- В этой чаше направление самого крутого изгиба примерно в 430 раз круче самого пологого, а предел скорости обучения для градиентного спуска — около 0.0037.
- Глава 29 в двух строках рядом показывает, когда импульс помогает, а когда вредит (при скорости обучения 0.0002 — 67 шагов → 28 шагов, при 0.002 — 5 шагов → 14 шагов, на модели с 2 коэффициентами — 552 шага → 119 шагов).
- 32 шага у RMSprop (0.25) — это миг, когда он лишь задел дно; потом он кружит около 5.43. Первое достижение дна и место, где метод остаётся в конце, записаны отдельно.
- С частью 6 связаны анимированные рисунки 23 и 24, сцена ⑦ практикума «Комната сравнения методов» (3 миссии) и раздел «Доработанные версии градиентного спуска» на странице-шпаргалке.
- Проверка чисел: `python3 tools/check/part6_optimizers.py`

## Часть 5. Прикладная часть (этап планирования, 2026-12-18)

Спланирована прикладная часть (гл. 20–27), посвящённая заданию 2 «Градиентный спуск в патентах». План — в `plan/02_applied_plan.md`, исходные материалы — в `assets/source/applied/` (HTML предложения задания 2, PDF описаний зарегистрированных патентов 10-2610185 и 10-2689776).

- [x] Этап 1: план прикладной части (состав глав, рис. 16–27, назначение персонажей, заметки для проверки точности)
- [x] Решение: числа берутся из исходного отчёта (числа из условия задачи указываются в основном тексте), без ограничения по времени публикации (пособие для преподавателя)
- [x] Этап 2: черновики основного текста и диалога для гл. 20–27 (`textbook/05_part5_applied.md`, `dialogue/05_part5_applied.md`)
- [x] Этап 3: рис. 16–21 (12 рисунков из плана объединены в 6), тренировочная площадка ⑤ Автоподборщик скорости обучения · ⑥ Калькулятор ресурса модели
- [x] Четыре сценные иллюстрации (гл. 21, 25, 26, 27)

---

<a id="vi"></a>

# Hạ gradient từ con số không (gradient_descent_zero_lab)

Nội dung giải thích đi theo một bài toán dự đoán khối lượng cá từ đầu: calibration → hạ gradient → gradient → tốc độ học → lô và epoch.
Giải thích bằng các ví dụ số nhỏ (3 con cá, 12 con cá) hơn là công thức.

## Ngôn ngữ

Loạt bài này có thể xem bằng bản gốc tiếng Hàn và 6 bản dịch.

- Cách chọn: chọn trong hộp 🌐 chọn ngôn ngữ ở menu trên cùng hoặc biểu ngữ 🌐 ở góc dưới bên phải. Ngôn ngữ đã chọn được ghi nhớ trên trình duyệt.
- Tự động chuyển: Khi lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt là ngôn ngữ được hỗ trợ thì sẽ chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mã-ngôn-ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/gradient_descent_zero_lab/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/gradient_descent_zero_lab/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/gradient_descent_zero_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/gradient_descent_zero_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/gradient_descent_zero_lab/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/gradient_descent_zero_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/gradient_descent_zero_lab/index.vi.html) |
<!-- /i18n:langtable -->

## Hai phiên bản

| Phiên bản | Thư mục | Nội dung |
| --- | --- | --- |
| Sách hướng dẫn thân thiện | `textbook/` | Giải thích từng bước theo thứ tự: cần để làm gì → ví dụ số → tên gọi thuật ngữ |
| Hội thoại giữa các thành viên viện nghiên cứu | `dialogue/` | Dạng hội thoại: Shia·Moa·Haru hỏi, AbaBot (học máy)·Ruồi giấm (học sâu)·Tiến sĩ (tổng hợp) trả lời, X1~X3 hỗ trợ |

Hai phiên bản dùng cùng số chương (Chương 0~33), cùng ví dụ số và cùng hình. Nếu đang đọc một bản mà bị vướng, bạn có thể sang đúng chương đó ở bản kia để kiểm tra.

## Trang

| Trang | Nội dung |
| --- | --- |
| `index.html` | Trang đầu: chọn hai phiên bản, bản đồ, bộ sưu tập hình |
| `textbook.html` | Sách hướng dẫn thân thiện (có 16 hình) |
| `dialogue.html` | Hội thoại giữa các thành viên viện nghiên cứu (có 16 hình) |
| `practice/index.html` | Chương cuối · Sân luyện tập thực chiến (7 cảnh, 21 nhiệm vụ) |

Sau khi sửa bản thảo (`textbook/`, markdown trong `dialogue/`), chạy `python3 build.py` để tạo lại hai trang. Bật GitHub Pages (Settings → Pages → nhánh main / root) là có thể xem qua địa chỉ công khai.

## Cấu trúc thư mục

```
plan/      1단계 기획안과 질의응답 원본 (76문항, 정정 메모 포함)
textbook/  친절한 기본서 버전
dialogue/  연구소 식구들의 대화 버전
assets/    두 버전이 함께 쓰는 그림과 스타일
  figures/ 동적 그림 15종 (그림 1~11, 원 보고서를 다시 그린 그림 12~15)
  vendor/  Chart.js 4.4.1 (MIT)
practice/  실전 연습장
images/    표지·장면 그림(WebP), 캐릭터 표정(chars/), 그림 요청문, 공유 미리보기(og.jpg)
  source/  출발 자료: 과제 1. 경사하강법 실습 보고서 원본 HTML
```

## Tiến độ

- [x] Bước 1: Kế hoạch chi tiết + nguyên văn hỏi đáp (`plan/01_plan_and_qa.md`)
- [x] Bước 2 ①: Bản thảo sách hướng dẫn thân thiện (`textbook/`)
- [x] Bước 2 ②: Bản thảo hội thoại giữa các thành viên viện nghiên cứu (`dialogue/`)
- [x] Bước 3: Trang cuối có hình (`index.html`, `textbook.html`, `dialogue.html`, `practice/index.html`)
- [x] 8 hình minh họa pixel-art (bìa, các cảnh chương 1·8·10·14·17·18, sổ luyện tập) — yêu cầu nằm trong `images/PROMPTS_GPT.md`

## Tóm tắt cấu trúc chương

| Phần | Chương | Câu hỏi được giải đáp |
| --- | --- | --- |
| Xuất phát | 0 | Mạch của bài toán dự đoán khối lượng cá |
| Phần 1 | 1~6 | Vì sao phải xem lại hệ số đã tìm được (calibration, khác biệt giữa học và kiểm tra) |
| Phần 2 | 7~12 | Không có công thức thì tìm bằng cách nào (tuyến tính và phi tuyến, gradient, đạo hàm bằng 0, tìm trước trên dữ liệu huấn luyện) |
| Phần 3 | 13~15 | Trong quá trình tìm, con người phải quyết định những gì (hai cách tìm, tốc độ học, tham số và siêu tham số) |
| Phần 4 | 16~19 | Vì sao phải chia nhỏ tính toán (lô và epoch, khối lượng tính toán, xáo trộn, chuỗi thời gian, tổ hợp) |
| Phần 5 — ứng dụng | 20~27 | Hạ gradient qua sáng chế (cost như cái bát, chuẩn hóa, sáng chế điều chỉnh tốc độ học tự động, sáng chế dự đoán tuổi thọ bộ nhớ, đề xuất điện thoại gập) |
| Phần 6 Bước tiếp theo | 28~33 | Các phương pháp cải tiến hạ gradient (Momentum, AdaGrad, RMSprop, Adam, AdamW) |

Cấu trúc chương chi tiết, nguyên tắc giải thích và quy tắc ký hiệu nằm trong `plan/01_plan_and_qa.md`.

Viết bởi Ahn Sangsun (Giám đốc điều hành M-Robo)

## Bổ sung sau kiểm tra persona (2026-12-18)

- Phiên bản hội thoại: câu hỏi kiểm tra (20 câu) và đáp án gấp ở mỗi chương, 3 mục phán đoán của AI (chương 2·14·17)
- Sách giáo khoa cơ bản: đáp án gấp cho mỗi câu hỏi kiểm tra, thêm câu hỏi kiểm tra ở chương 5·6·19
- Liên kết sang chương tương ứng của phiên bản kia (bên cạnh tiêu đề chương), trên màn hình đầu có mục lục nội dung và "Xem nhanh — 8 cảnh"
- "Nghỉ một chút cũng được" ở chương 11·14·18, "Trong công việc" ở chương 14·17·19
- Tính chính xác: ghi nguồn cho giá trị khởi đầu của kích thước batch (Bengio 2012, Masters·Luschi 2018), đơn vị tính toán của ResNet-50 (khoảng 4 tỷ phép nhân, khoảng 8 tỷ kể cả phép cộng), ghi chú chênh lệch giữa đường tái hiện hình 15 và giá trị trong sổ tay
- Phòng luyện tập thực hành: 4 cảnh (① Phòng kiểm tra hệ số ② Bàn thí nghiệm tốc độ học ③ Phòng nghiên cứu cân cá ④ Phòng tính batch), 12 nhiệm vụ

## Phần 6 Bước tiếp theo (2027-01-01)

Các phương pháp tinh chỉnh hướng và lượng thay đổi đã được đưa vào chương 28~33. Một tốc độ học chung vẫn do con người quyết định. Vẫn dùng nguyên dữ liệu cá của phần chính, nhưng thêm mô hình có hai hệ số (cân nặng = a × độ dài + b × độ dài³) để cho thấy bằng số rằng “nếu mức dốc khác nhau theo từng hướng thì một tốc độ học là không đủ”.

| Phương pháp | Tốc độ học | Lần đầu chạm đáy | Cost sau 1,000 lần |
| --- | --- | --- | --- |
| Hạ gradient | 0.0037 | 552 lần | 0.1984 |
| AdaGrad | 1.0 | 63 lần | 0.1984 |
| RMSprop | 0.25 | 32 lần | **5.4276** |
| RMSprop | 0.01 | 167 lần | 0.2068 |
| Adam | 0.5 | 63 lần | 0.1984 |

- Ở cái chậu này, hướng cong gắt nhất gắt hơn hướng thoải nhất khoảng 430 lần, và giới hạn tốc độ học của hạ gradient là khoảng 0.0037.
- Chương 29 đặt hai hàng cạnh nhau để cho thấy khi nào momentum có ích và khi nào thiệt (ở tốc độ học 0.0002 là 67 lần → 28 lần, ở 0.002 là 5 lần → 14 lần, còn ở mô hình 2 hệ số là 552 lần → 119 lần).
- 32 lần của RMSprop (0.25) là khoảnh khắc lướt qua đáy, sau đó nó quanh quẩn ở 5.43. Lần đầu chạm đáy và nơi ở lại cuối cùng được ghi tách riêng.
- Hình động 23·24, Sân luyện tập thực chiến ⑦ Phòng so sánh phương pháp (3 nhiệm vụ) và mục “Các phương pháp cải tiến hạ gradient” trong bản tóm tắt một trang đều nối với phần 6.
- Kiểm tra lại số: `python3 tools/check/part6_optimizers.py`

## Phần 5 Bản ứng dụng (giai đoạn lên kế hoạch, 2026-12-18)

Đã lên kế hoạch cho phần ứng dụng (chương 20~27) bàn về "Hạ gradient qua bằng sáng chế" của Đề tài 2. Bản kế hoạch nằm ở `plan/02_applied_plan.md`, tài liệu gốc ở `assets/source/applied/` (HTML đề xuất Đề tài 2, file PDF công báo bằng sáng chế 10-2610185·10-2689776).

- [x] Bước 1: Kế hoạch phần ứng dụng (cấu trúc chương, hình 16~27, phân vai nhân vật, ghi chú kiểm tra tính chính xác)
- [x] Quyết định: số liệu theo báo cáo gốc (số trong đề bài ghi kèm trong phần chính), không giới hạn thời điểm công bố (sách giải)
- [x] Bước 2: Bản thảo sách cơ bản và hội thoại chương 20~27 (`textbook/05_part5_applied.md`, `dialogue/05_part5_applied.md`)
- [x] Bước 3: Hình 16~21 (gộp 12 hình trong kế hoạch thành 6), phòng thực hành ⑤ Máy dò tốc độ học tự động · ⑥ Máy tính dự đoán tuổi thọ
- [x] 4 hình cảnh (chương 21·25·26·27)
