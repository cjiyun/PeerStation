<template>
	<section class="dashboard-content">
		<div class="summary-grid">
			<article class="summary-card"><span>전체 자료</span><strong>36개</strong><small>6개 카테고리</small></article>
			<article class="summary-card"><span>평균 이용률</span><strong>72%</strong><small>지난달 대비 6%p 상승</small></article>
			<article class="summary-card"><span>누적 신청</span><strong>284건</strong><small>최근 30일 81건</small></article>
		</div>

		<div class="usage-layout">
			<article class="panel">
				<div class="panel-title"><div><h2>자료별 이용률</h2><p>온보딩 대상자 중 자료를 신청한 인원의 비율입니다.</p></div></div>
				<div class="material-list">
					<div v-for="(item, index) in materials" :key="item.title" class="material-row">
						<span class="rank">{{ index + 1 }}</span>
						<div class="material-info"><strong>{{ item.title }}</strong><small>{{ item.category }} · {{ item.users }}명 이용</small></div>
						<div class="usage-bar"><span :style="{ width: `${item.rate}%` }"></span></div><b>{{ item.rate }}%</b>
					</div>
				</div>
			</article>

			<article class="panel category-panel">
				<div class="panel-title"><div><h2>카테고리별 이용 비중</h2><p>전체 자료 신청 기준</p></div></div>
				<div class="donut" :style="{ background: donutBackground }" aria-label="카테고리 이용 비중 차트"><span>284<small>전체 신청</small></span></div>
				<div class="legend"><div v-for="item in categoryUsage" :key="item.name"><i :style="{ background: item.color }"></i><span>{{ item.name }}</span><b>{{ item.rate }}%</b></div></div>
			</article>
		</div>
	</section>
</template>

<script setup>
import { computed } from "vue";

const materials = [
	{ title: "신입사원 온보딩 체크리스트", category: "신입 온보딩", users: 22, rate: 92 },
	{ title: "우리 회사의 일하는 방식", category: "공통 온보딩", users: 21, rate: 88 },
	{ title: "정보보안 준수 규정", category: "공통 온보딩", users: 19, rate: 79 },
	{ title: "개발 환경 설정 가이드", category: "개발팀", users: 17, rate: 71 },
	{ title: "신규 서비스 기획 프로세스", category: "프로젝트-X", users: 14, rate: 58 },
	{ title: "비용 처리 및 정산 매뉴얼", category: "영업팀", users: 11, rate: 46 },
];

const categoryUsage = [
	{ name: "공통 온보딩", rate: 18, color: "#EA002C" }, { name: "신입 온보딩", rate: 17, color: "#F47725" },
	{ name: "개발팀", rate: 16, color: "#0F6E56" }, { name: "영업팀", rate: 12, color: "#534AB7" },
	{ name: "인사팀", rate: 10, color: "#993556" }, { name: "프로젝트-X", rate: 11, color: "#854F0B" },
	{ name: "프로젝트-Y", rate: 9, color: "#185FA5" }, { name: "프로젝트-Z", rate: 7, color: "#8B7C80" },
];

const donutBackground = computed(() => {
	let start = 0;
	return `conic-gradient(${categoryUsage.map((item) => {
		const end = start + item.rate;
		const stop = `${item.color} ${start}% ${end}%`;
		start = end;
		return stop;
	}).join(", ")})`;
});
</script>
