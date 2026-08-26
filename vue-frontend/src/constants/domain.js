/**
 * 인수인계 · 온보딩 도메인 상수
 *
 * 이 서비스는 원래 "강의 플랫폼" 템플릿이었고, 백엔드 API/필드명(course, enrollment,
 * instructorId, enrollmentCount ...)은 그대로 유지한 채 **화면에 보이는 용어만**
 * 인수인계/온보딩 도메인으로 매핑한다.
 *
 *   강사(INSTRUCTOR) → 인수인계 자료 작성자 (Knowledge Owner)
 *   수강생(STUDENT)  → 신입사원 (New Joiner)
 *   강의/과목        → 인수인계 자료
 *   수강신청         → 온보딩 미션 / 학습 신청
 *   수강생 수        → 온보딩 참여자 수
 */

/** 서비스 브랜드명 (한 곳에서만 바꾸면 전 화면에 반영) */
export const BRAND_NAME = 'SKALA'

/**
 * 자료 등록 폼에서 선택 가능한 카테고리.
 *
 * value 는 course-service 의 `Course.Category` enum 값이다. 이 enum 은
 *   BACKEND, FRONTEND, DEVOPS, DATA_SCIENCE, MOBILE, SECURITY, DATABASE, OTHER
 * 로 고정되어 있어 프론트에서 새 값을 보내면 400 이 난다.
 * 그래서 도메인 카테고리 6개를 기존 enum 슬롯에 1:1 배정하고 라벨만 바꿔 표시한다.
 *
 * TODO(backend): 정석은 course-service 의 Category enum 을
 *   DEV / PLANNING / HR / FINANCE / POLICY / CULTURE 로 교체하고,
 *   기존 DB 값 마이그레이션 + recommend-service 연동을 함께 맞추는 것이다.
 *   그 작업이 끝나면 아래 value 들을 새 enum 값으로 바꾸면 된다.
 */
export const CATEGORY_OPTIONS = [
  { label: '개발',     value: 'BACKEND' },
  { label: '기획',     value: 'DATA_SCIENCE' },
  { label: '인사',     value: 'MOBILE' },
  { label: '재무',     value: 'DATABASE' },
  { label: '사내규정', value: 'SECURITY' },
  { label: '기업문화', value: 'OTHER' },
]

/**
 * 백엔드 enum → 화면 라벨.
 * FRONTEND / DEVOPS 는 신규 등록에는 쓰이지 않지만 기존 DB 에 남아있는 값이므로
 * '개발'로 함께 묶어 표시한다. (매핑 누락으로 목록에서 사라지는 것을 방지)
 */
export const CATEGORY_LABEL_MAP = {
  BACKEND: '개발',
  FRONTEND: '개발',
  DEVOPS: '개발',
  DATA_SCIENCE: '기획',
  MOBILE: '인사',
  DATABASE: '재무',
  SECURITY: '사내규정',
  OTHER: '기업문화',
}

/** 목록 필터 칩 */
export const CATEGORY_FILTERS = ['전체', ...CATEGORY_OPTIONS.map((o) => o.label)]

/** 라벨별 표시 스타일 (아이콘 + 뱃지 색 + 썸네일 배경) */
export const CATEGORY_STYLE = {
  '개발':     { icon: '💻', badge: 'badge-teal',   bg: 'thumb-teal' },
  '기획':     { icon: '📋', badge: 'badge-blue',   bg: 'thumb-blue' },
  '인사':     { icon: '👥', badge: 'badge-purple', bg: 'thumb-purple' },
  '재무':     { icon: '💰', badge: 'badge-amber',  bg: 'thumb-amber' },
  '사내규정': { icon: '📕', badge: 'badge-pink',   bg: 'thumb-pink' },
  '기업문화': { icon: '🏢', badge: 'badge-gray',   bg: 'thumb-gray' },
}

const FALLBACK_STYLE = { icon: '📄', badge: 'badge-gray', bg: 'thumb-gray' }

/** enum 값이든 이미 변환된 라벨이든 받아서 화면용 라벨로 정규화 */
export function categoryLabel(category) {
  if (!category) return '미분류'
  if (CATEGORY_LABEL_MAP[category]) return CATEGORY_LABEL_MAP[category]
  if (CATEGORY_STYLE[category]) return category
  return category
}

/** 라벨 → 표시 스타일 */
export function categoryStyle(label) {
  return CATEGORY_STYLE[label] || FALLBACK_STYLE
}

/** enum/라벨 무엇이 들어와도 { label, icon, badge, bg } 를 돌려준다 */
export function resolveCategory(category) {
  const label = categoryLabel(category)
  return { label, ...categoryStyle(label) }
}
