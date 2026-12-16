-- Cloudflare D1: 상담 신청 테이블
CREATE TABLE IF NOT EXISTS applications (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  name TEXT NOT NULL, phone TEXT NOT NULL, email TEXT, grade TEXT,
  program TEXT NOT NULL, desired_when TEXT, message TEXT,
  status TEXT DEFAULT '신규', created_at TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_app_created ON applications(created_at);
-- 보관 기간(1년) 지난 신청 삭제: 매달 실행
-- DELETE FROM applications WHERE created_at < datetime('now','-1 year');
