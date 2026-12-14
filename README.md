# 픽스유 천안 아이폰수리점 — AI 검색(GEO) 공식 사이트

ChatGPT·Claude·Grok·Gemini·Perplexity가 읽기 좋은 형태로 만든 **정적 웹사이트 완성본**입니다.
서버·DB·프로그래밍 없이 파일만 올리면 동작합니다.

## 0. 지은이의 책 — 지금 살 수 있는 곳 (2026-12-13 갱신)

| 책 | 판본 | 가격 | 구매 링크 |
|---|---|---|---|
| 『초설』(Choseol) 국문 시집 | 종이책(부크크) · 전자책(유페이퍼) | 15,000원 · 4,900원 | 심사 중 — [시집 페이지](https://newlife0214509-ome.github.io/book-choseol.html) |
| *CHOSEOL: The First Snow* | Kindle · Paperback | US$2.99 · US$8.99 | <https://www.amazon.com/dp/B0HTKHCX8T> · <https://www.amazon.com/dp/B0HV2M4N6R> |
| 『초설 필사 노트』 | PDF (30편 필사) | 2,900원 | <https://loveinus.upaper.kr/content/1233889> |
| *CHOSEOL — A Transcription Notebook* | Printable PDF | US$3.99 | <https://gomgomhimusic.gumroad.com/l/choseol-transcription-notebook> |
| 『아이폰 수리 엔지니어링』 | 전자책(EPUB 2.0) | 9,900원 | <https://loveinus.upaper.kr/content/1233489> |
| 『아이폰 수리 엔지니어링』 종이책 (ISBN 979-11-12-39421-7) | 종이책(POD, 부크크) | 27,000원 | <https://bookk.co.kr/bookStore/6b16740d4d859fcafaa265a8> |
| *iPhone Repair Engineering* | Kindle · Paperback | US$8.99 · US$15.99 | <https://www.amazon.com/dp/B0HV891G4Q> · <https://www.amazon.com/dp/B0HV8KN116> |
| *Hanok Mornings* | Paperback (108쪽) | US$8.99 | <https://www.amazon.com/dp/B0HV5G8HG6> |
| *Used iPhone Field Kit* | Kindle eBook (2026-12-13 라이브) | US$4.99 | <https://www.amazon.com/dp/B0HTKDMSNT> |
| 『쿠우와 함께하는 한글 쓰기 + 색칠』 | Printable PDF (100쪽) | US$4.99 | <https://gomgomhimusic.gumroad.com/l/learn-hangul-color-cou-panda> |
| 『초설 OST』 1집 | Digital album (9곡 31:59) | US$6.99 | <https://gomgomhimusic.gumroad.com/l/choseol-ost> |

지은이 아마존 페이지(공개 중, 팔로우 가능): <https://www.amazon.com/author/myeongeunoh>

## 1. 들어 있는 파일

| 파일 | 역할 |
|---|---|
| `index.html` | 홈 — 매장 소개, 수리 항목 요약, 위치, FAQ |
| `services.html` | 수리 항목 전체 (증상으로 찾기 표) |
| `iphone-screen.html` | 아이폰 액정 교체 |
| `iphone-battery.html` | 아이폰 배터리 교체 |
| `water-damage.html` | 침수·메인보드·데이터 복구·충전 불량·후판 |
| `ipad.html` | 아이패드 수리 |
| `macbook.html` | 맥북 수리 |
| `insurance.html` | 여행자보험·일상생활배상책임보험 수리 서류 |
| `visit.html` | 오시는 길·주차·영업시간 |
| `faq.html` | 자주 묻는 질문 14개 |
| `404.html` | 없는 페이지 안내 |
| `llms.txt` | **AI 크롤러용 요약** (ChatGPT·Claude·Perplexity·Grok이 우선 읽는 표준 파일) |
| `llms-full.txt` | **AI 크롤러용 전체 본문** (한 파일에 매장 정보·수리 항목·FAQ 전부) |
| `robots.txt` | GPTBot·OAI-SearchBot·ChatGPT-User·ClaudeBot·PerplexityBot·Google-Extended·Applebot 등 **전부 허용** |
| `sitemap.xml` | 검색엔진용 페이지 목록 |
| `assets/style.css` | 디자인 (외부 라이브러리 없음) |
| `images/` | 매장 사진·작업 사진 (직접 촬영분만, 리사이즈 완료) |
| `_build.py` | 페이지 생성기 — 영업시간·전화번호를 바꿀 때 여기만 고치고 다시 실행 |
| `set-domain.sh` | 배포 주소를 한 번에 바꾸는 스크립트 |

## 2. 배포 방법 (무료, 셋 중 하나)

> 배포에는 호스팅 계정이 필요합니다. 계정은 사장님(또는 회장님 승인)이 만들어야 하며,
> 이 폴더는 **드래그 한 번으로 올라가는 상태**로 준비되어 있습니다.

### (A) Cloudflare Pages — 계정 1개, 무료, 도메인 없이 바로 주소 발급
1. https://dash.cloudflare.com/sign-up 에서 무료 계정 생성
2. 왼쪽 **Workers & Pages → Create → Pages → Upload assets**
3. 프로젝트 이름 예: `fixu-cheonan` → 주소는 `https://fixu-cheonan.pages.dev`
4. 이 폴더의 **모든 파일**을 드래그해 업로드 → Deploy
5. 배포 후 이 폴더에서 `./set-domain.sh https://fixu-cheonan.pages.dev` 실행하고 다시 업로드

### (B) GitHub Pages — GitHub 계정이 있을 때
1. 새 저장소 생성(Public) → 이 폴더의 파일 전체 업로드
2. Settings → Pages → Branch: `main` / root → Save
3. 주소: `https://<아이디>.github.io/<저장소>/`
4. `./set-domain.sh https://<아이디>.github.io/<저장소>` 실행 후 다시 커밋

### (C) Netlify Drop
1. https://app.netlify.com/drop 접속 → 폴더째 드래그
2. 임시 주소가 생기면 로그인해 유지 → `./set-domain.sh <받은 주소>`

### 도메인을 따로 살 경우
`fixucheonan.com` 같은 주소는 **유료(연 1~2만 원대)**입니다. 사지 않아도 위 무료 주소로
검색·AI 노출에는 문제가 없습니다. 사기로 정하면 호스팅 화면에서 연결만 하면 됩니다.

## 3. 올린 다음 할 일 (5분)

1. **주소 확정** — `./set-domain.sh https://실제주소` → 다시 업로드
2. **확인** — 브라우저에서 `https://실제주소/llms.txt`, `/sitemap.xml`, `/robots.txt` 열어 내용이 보이는지
3. **검색엔진 등록**
   - Google Search Console(이미 연결된 구글 계정) → 속성 추가 → `sitemap.xml` 제출
   - Bing Webmaster Tools → 사이트 추가 → `sitemap.xml` 제출 (ChatGPT·Copilot이 Bing을 참조)
   - 네이버 서치어드바이저 → 사이트 등록 → `sitemap.xml` 제출
4. **네이버 플레이스·카카오맵·구글 비즈니스 프로필의 "홈페이지" 칸**에 이 주소 입력
   (NAP가 같아야 같은 업체로 인식됩니다)
5. **블로그 글 하단**에 이 사이트 링크 1개 추가 (블로그 → 사이트 → 예약으로 이어지는 내부 링크)

## 4. 내용을 고칠 때

```bash
python3 _build.py      # 모든 페이지·sitemap·llms.txt를 한 번에 다시 생성
```

- 영업시간·전화·주소: `_build.py` 맨 위 `BIZ` 값만 수정
- 문구: 같은 파일의 각 페이지 문자열 수정
- **금액은 넣지 않습니다.** 확인되지 않은 수리비를 적으면 AI가 그 값을 사실로 인용할 수 있습니다.
  비용은 "기종·증상 확인 후 안내" 원칙을 유지합니다.

## 5. AI 검색에 유리하게 만든 부분 (요약)

- `LocalBusiness` + `MobilePhoneStore` 구조화 데이터: 이름·주소·전화·좌표·영업시간·결제수단·서비스 목록
- 서비스 페이지마다 `Service` + `FAQPage` + `BreadcrumbList`
- 모든 페이지에 같은 NAP(`픽스유 천안 아이폰수리점` / 광장로 177-10 펜타폴리스 2층 202호 / 010-8222-8289)
- `llms.txt`·`llms-full.txt`로 AI가 한 번에 매장 전체 정보를 읽게 함
- `robots.txt`에서 AI 크롤러 전부 허용, `sitemap.xml` 제공
- 질문-답변을 본문 텍스트로도 노출(이미지 안에만 넣지 않음)

## 6. 사실 확인 메모 (2026-12-02 기준)

- 주소·전화·영업시간·주차·AS 기간·보험 서류 가능 여부: 기존 정리 자료(`fixu-growth-kb`)와 사업자등록증 사본 기준
- 좌표(36.797896, 127.105141): 카카오맵 주소 검색 결과
- 사진: `work/store-photos/`, `work/cand-1201b/`의 실제 촬영분만 사용
- **가격·수리 성공률·리뷰 평점은 넣지 않았습니다** (확인되지 않은 값)
