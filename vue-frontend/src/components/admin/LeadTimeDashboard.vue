<template>
	<section class="dashboard-content">
		<div class="summary-grid">
			<article class="summary-card">
				<span>전체 평균 리드타임</span><strong>8.4일</strong>
				<small>완료한 대상자 68명 기준</small>
			</article>
			<article class="summary-card">
				<span>가장 빠른 카테고리</span><strong>프로젝트-Z</strong>
				<small>평균 4.8일</small>
			</article>
			<article class="summary-card">
				<span>개선 필요 카테고리</span><strong>개발팀</strong>
				<small>평균 12.8일</small>
			</article>
		</div>

		<article class="panel chart-panel">
			<div class="panel-title">
				<div>
					<h2>카테고리 평균 리드타임</h2>
					<p>첫 자료 신청부터 카테고리 내 모든 자료 신청까지 걸린 평균 시간</p>
				</div>
				<span>단위: 일</span>
			</div>
			<div class="bar-chart">
				<div v-for="item in leadTimes" :key="item.category" class="bar-row">
					<span class="bar-label">{{ item.category }}</span>
					<div class="bar-track">
						<div class="bar-fill" :style="{ width: `${item.rate}%` }"></div>
					</div>
					<strong>{{ item.days }}일</strong>
				</div>
			</div>
		</article>
	</section>
</template>

<script setup>
const leadTimes = [
	{ category: "공통 온보딩", days: 6.2, rate: 44 },
	{ category: "신입 온보딩", days: 8.4, rate: 60 },
	{ category: "개발팀", days: 12.8, rate: 91 },
	{ category: "영업팀", days: 7.1, rate: 51 },
	{ category: "인사팀", days: 5.6, rate: 40 },
	{ category: "프로젝트-X", days: 10.2, rate: 73 },
	{ category: "프로젝트-Y", days: 9.3, rate: 66 },
	{ category: "프로젝트-Z", days: 4.8, rate: 34 },
];
</script>
