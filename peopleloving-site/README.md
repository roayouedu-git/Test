# 사람사랑유학원 정적 사이트 샘플 (Cloudflare Pages)

그누보드(PHP+DB)를 걷어내고 **정적 HTML + Cloudflare** 로 옮기는 시제품입니다.
내용·수치는 원장님 검수 후 확정합니다 (페이지 상단 "샘플" 띠는 확정 후 삭제).

## 구조
| 경로 | 역할 |
|---|---|
| `public/*.html` | 페이지 10개 (각 페이지 h1·meta·canonical·og·JSON-LD 포함) |
| `public/robots.txt`, `sitemap.xml`, `llms.txt` | 검색엔진·AI 크롤러용 |
| `public/_headers` | 보안 헤더 (HSTS, CSP, 프레임 차단) |
| `public/_redirects` | 옛 `/html/sub01/*.php` 주소 이동 |
| `functions/api/apply.js` | 상담 신청 저장 (Turnstile 검증 → D1) |
| `functions/bbs/board.php.js` + `legacy-map.json` | 옛 게시판 주소 301 이동 |
| `schema.sql` | D1 테이블 |

## 배포 (기관 계정에서)
1. GitHub 저장소(유학원 계정) 생성 → 이 폴더 push
2. Cloudflare → Workers & Pages → Pages → 저장소 연결, 빌드 명령 없음, 출력 폴더 `public`
3. D1 생성: `npx wrangler d1 create peopleloving` → `npx wrangler d1 execute peopleloving --remote --file=schema.sql` → Pages 설정에서 바인딩 이름 `DB`
4. Turnstile 위젯 생성 → `apply.html`의 `TURNSTILE_SITE_KEY` 교체, 비밀키는 Pages 환경변수 `TURNSTILE_SECRET`(암호화)
5. 도메인 연결 (DNS를 Cloudflare로), **AI Crawl Control / 관리형 robots.txt의 AI 봇 차단을 끔**
6. Google Search Console·네이버 서치어드바이저에 sitemap 재제출

## 보안 체크리스트
- GitHub·Cloudflare·도메인 등록업체 계정 **2단계 인증 필수**, 소유자는 유학원(대표) 명의
- 서버·DB·관리자 페이지가 없음 → 그누보드형 해킹(악성코드 삽입, 스팸 페이지, DB 유출) 경로 자체가 없음
- 신청 데이터는 D1에만, 1년 후 삭제 (schema.sql 주석)
