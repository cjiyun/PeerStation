<template>
  <div class="landing">
    <AppHeader />

    <!-- 히어로 섹션 -->
    <section class="hero">
      <div class="hero-inner">
        <div class="hero-content fade-in-up">
          <span class="hero-badge">MSA 기반 사내 인수인계 · 온보딩 플랫폼</span>
          <h1 class="hero-title">흩어진 업무 지식을<br>신입사원의 첫 주에 연결합니다</h1>
          <p class="hero-desc">
            사내 위키, 업무 매뉴얼, 인수인계 문서, 기업 철학·규정을 한곳에 모으고
            AI가 직무에 맞는 온보딩 로드맵을 추천합니다.
          </p>
          <div class="hero-actions">
            <router-link to="/login" class="btn btn-primary btn-lg">사내 계정으로 시작하기</router-link>
            <router-link to="/courses" class="btn btn-outline btn-lg">인수인계 자료 둘러보기</router-link>
          </div>
          <div class="hero-stats">
            <!--
              TODO(frontend): 아래 수치는 아직 API 미연동 상태의 예시 값이다.
              통계 집계 엔드포인트가 준비되면 실제 값으로 교체할 것.
            -->
            <div class="stat"><span class="stat-num">1,200+</span><span class="stat-label">인수인계 자료</span></div>
            <div class="stat"><span class="stat-num">340+</span><span class="stat-label">자료 작성자</span></div>
            <div class="stat"><span class="stat-num">28,000+</span><span class="stat-label">온보딩 참여자</span></div>
          </div>
        </div>
        <div class="hero-visual fade-in">
          <img src="@/assets/images/logo/logo-symbol.png" :alt="BRAND_NAME" class="hero-logo" />
        </div>
      </div>
    </section>

    <!-- 많이 찾는 자료 -->
    <section class="popular-section">
      <div class="section-inner">
        <div class="section-header">
          <h2 class="section-title">많이 찾는 인수인계 자료</h2>
          <router-link to="/courses" class="section-link">전체 보기 →</router-link>
        </div>
        <div class="course-grid">
          <!--
            TODO(frontend): 랜딩은 비로그인 화면이라 아직 예시 데이터를 쓴다.
            비인증으로도 조회 가능한 공개 자료 목록 API가 생기면 courseApi 로 교체할 것.
          -->
          <div v-for="doc in featuredDocs" :key="doc.id" class="course-card-landing">
            <div class="card-thumb" :class="doc.style.bg">
              <span class="thumb-icon">{{ doc.style.icon }}</span>
            </div>
            <div class="card-body">
              <span class="badge" :class="doc.style.badge">{{ doc.style.label }}</span>
              <h3 class="card-title">{{ doc.title }}</h3>
              <div class="card-meta">
                <span class="owner">{{ doc.owner }}</span>
                <span class="dept">{{ doc.dept }}</span>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- 특징 섹션 -->
    <section class="features-section">
      <div class="section-inner">
        <h2 class="section-title center">왜 {{ BRAND_NAME }}인가요?</h2>
        <div class="features-grid">
          <div v-for="f in features" :key="f.title" class="feature-card">
            <div class="feature-icon">{{ f.icon }}</div>
            <h3 class="feature-title">{{ f.title }}</h3>
            <p class="feature-desc">{{ f.desc }}</p>
          </div>
        </div>
      </div>
    </section>

    <!-- CTA -->
    <section class="cta-section">
      <div class="cta-inner">
        <h2>첫 출근, 헤매지 않도록</h2>
        <p>신입사원이 스스로 답을 찾는 온보딩을 {{ BRAND_NAME }}에서 시작하세요.</p>
        <router-link to="/login" class="btn btn-primary btn-lg">사내 계정으로 시작하기</router-link>
      </div>
    </section>

    <!-- 푸터 -->
    <footer class="footer">
      <div class="footer-inner">
        <div class="footer-logo">
          <img src="@/assets/images/logo/logo-symbol.png" :alt="BRAND_NAME" />
          <span>{{ BRAND_NAME }}</span>
        </div>
        <p class="footer-copy">© {{ currentYear }} {{ BRAND_NAME }}. All rights reserved.</p>
      </div>
    </footer>
  </div>
</template>

<script setup>
import AppHeader from '@/components/AppHeader.vue'
import { BRAND_NAME, categoryStyle } from '@/constants/domain.js'

const currentYear = new Date().getFullYear()

// 예시 데이터 (API 미연동) - 위 TODO 참고
const featuredDocs = [
  { id: 1, title: '결제 모듈 인수인계 문서',        owner: '김서연 책임', dept: '플랫폼개발팀', style: categoryStyle('개발') },
  { id: 2, title: '신규 서비스 기획 프로세스 가이드', owner: '이준호 선임', dept: '서비스기획팀', style: categoryStyle('기획') },
  { id: 3, title: '신입사원 온보딩 체크리스트',      owner: '박민지 매니저', dept: '인사팀',     style: categoryStyle('인사') },
  { id: 4, title: '비용 처리 및 정산 매뉴얼',        owner: '정우성 책임', dept: '재무팀',      style: categoryStyle('재무') },
  { id: 5, title: '정보보안 준수 규정',              owner: '최다은 선임', dept: '보안팀',      style: categoryStyle('사내규정') },
  { id: 6, title: '우리 회사의 일하는 방식',          owner: '한지훈 팀장', dept: '조직문화팀',  style: categoryStyle('기업문화') },
]

const features = [
  { icon: '📚', title: '흩어진 지식의 단일 창구', desc: '사내 위키, 업무 매뉴얼, 인수인계 문서를 한곳에서 검색하고 조회합니다.' },
  { icon: '🎯', title: 'AI 맞춤 온보딩 로드맵', desc: '직무·부서·학습 이력을 분석해 지금 읽어야 할 자료와 미션 순서를 추천합니다.' },
  { icon: '🤝', title: '물어볼 선배 추천', desc: '같은 커리큘럼을 거친 선배와 자료 작성자를 연결해 드립니다.' },
  { icon: '📈', title: '온보딩 진행 현황', desc: '자료별 열람 인원과 온보딩 참여 현황을 확인할 수 있습니다.' },
]
</script>

<style scoped>
.landing { background: var(--color-bg-secondary); }

/* 히어로 */
.hero {
  background: linear-gradient(135deg, var(--color-primary-light) 0%, #fff 52%, var(--color-secondary-light) 100%);
  padding: 80px 0 64px;
}
.hero-inner {
  max-width: 1200px;
  margin: 0 auto;
  padding: 0 24px;
  display: grid;
  grid-template-columns: 1fr auto;
  gap: 48px;
  align-items: center;
}
.hero-badge {
  display: inline-block;
  padding: 5px 14px;
  background: rgba(255, 255, 255, 0.8);
  color: var(--color-primary);
  border: 1px solid var(--color-primary-light);
  border-radius: 20px;
  font-size: 12px;
  font-weight: 600;
  margin-bottom: 16px;
}
.hero-title {
  font-size: 42px;
  font-weight: 700;
  line-height: 1.25;
  letter-spacing: -0.5px;
  color: var(--color-text-primary);
  margin-bottom: 16px;
}
.hero-desc {
  font-size: 16px;
  color: var(--color-text-secondary);
  line-height: 1.7;
  max-width: 460px;
  margin-bottom: 28px;
}
.hero-actions {
  display: flex;
  gap: 12px;
  margin-bottom: 40px;
}
.btn-lg { padding: 12px 28px; font-size: 15px; }
.hero-stats {
  display: flex;
  gap: 36px;
}
.stat { display: flex; flex-direction: column; gap: 2px; }
.stat-num { font-size: 22px; font-weight: 700; color: var(--color-primary); }
.stat-label { font-size: 12px; color: var(--color-text-secondary); }
.hero-visual {
  display: flex;
  align-items: center;
  justify-content: center;
}
.hero-logo {
  width: 200px;
  height: 200px;
  object-fit: contain;
  border-radius: 24px;
  box-shadow: var(--shadow-lg);
}

/* 강의 섹션 */
.popular-section { padding: 64px 0; }
.section-inner { max-width: 1200px; margin: 0 auto; padding: 0 24px; }
.section-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 24px;
}
.section-title { font-size: 22px; font-weight: 700; color: var(--color-text-primary); }
.section-title.center { text-align: center; margin-bottom: 40px; }
.section-link { font-size: 14px; color: var(--color-primary); font-weight: 500; }
.section-link:hover { text-decoration: underline; }

.course-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 16px;
}
.course-card-landing {
  background: var(--color-bg-primary);
  border-radius: var(--radius-lg);
  overflow: hidden;
  transition: var(--transition);
}
.course-card-landing:hover {
  border-color: var(--color-primary-light);
  transform: translateY(-3px);
  box-shadow: var(--shadow-md);
}
.card-thumb {
  height: 110px;
  display: flex;
  align-items: center;
  justify-content: center;
  overflow: hidden;
}
.thumb-teal   { background: #E1F5EE; }
.thumb-blue   { background: var(--color-secondary-light); }
.thumb-amber  { background: #FAEEDA; }
.thumb-purple { background: #EEEDFE; }
.thumb-pink   { background: #FBEAF0; }
.thumb-gray   { background: #F1EFE8; }
.thumb-icon { font-size: 40px; line-height: 1; }
.card-body { padding: 14px 16px; display: flex; flex-direction: column; gap: 6px; }
.card-title { font-size: 14px; font-weight: 600; color: var(--color-text-primary); line-height: 1.4; }
.card-meta { display: flex; justify-content: space-between; align-items: center; }
.owner { font-size: 12px; color: var(--color-text-secondary); }
.dept { font-size: 12px; font-weight: 500; color: var(--color-primary); }

/* 특징 */
.features-section { padding: 64px 0; background: var(--color-bg-primary); }
.features-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 20px;
}
.feature-card {
  padding: 28px 24px;
  background: linear-gradient(145deg, var(--color-bg-secondary), var(--color-primary-light));
  border-radius: var(--radius-lg);
  text-align: center;
  transition: var(--transition);
}
.feature-card:nth-child(even) { background: linear-gradient(145deg, var(--color-bg-secondary), var(--color-secondary-light)); }
.feature-card:hover { border-color: var(--color-primary-light); box-shadow: var(--shadow-md); transform: translateY(-2px); }
.feature-icon { font-size: 32px; margin-bottom: 12px; }
.feature-title { font-size: 15px; font-weight: 600; margin-bottom: 8px; }
.feature-desc { font-size: 13px; color: var(--color-text-secondary); line-height: 1.6; }

/* CTA */
.cta-section {
  padding: 80px 0;
  background: linear-gradient(135deg, var(--color-primary-dark) 45%, var(--color-secondary) 120%);
  text-align: center;
}
.cta-inner { max-width: 600px; margin: 0 auto; padding: 0 24px; }
.cta-inner h2 { font-size: 32px; font-weight: 700; color: #fff; margin-bottom: 12px; }
.cta-inner p { font-size: 16px; color: rgba(255,255,255,0.8); margin-bottom: 32px; }
.cta-inner .btn-primary {
  background: #fff;
  color: var(--color-primary);
  border-color: #fff;
  font-weight: 600;
}
.cta-inner .btn-primary:hover { background: var(--color-primary-light); }

/* 푸터 */
.footer {
  background: #32171D;
  padding: 32px 0;
}
.footer-inner {
  max-width: 1200px;
  margin: 0 auto;
  padding: 0 24px;
  display: flex;
  align-items: center;
  justify-content: space-between;
}
.footer-logo {
  display: flex;
  align-items: center;
  gap: 8px;
  color: #fff;
  font-size: 15px;
  font-weight: 600;
}
.footer-logo img { width: 28px; height: 28px; border-radius: 6px; }
.footer-copy { font-size: 13px; color: rgba(255,255,255,0.5); }
</style>
