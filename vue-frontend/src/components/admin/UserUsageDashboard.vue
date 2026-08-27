<template>
	<section class="dashboard-content">
		<div class="summary-grid">
			<article class="summary-card">
				<span>전체 대상자</span><strong>24명</strong><small>이번 온보딩 기수</small>
			</article>
			<article class="summary-card">
				<span>활발히 이용 중</span><strong>18명</strong><small>최근 7일 내 활동</small>
			</article>
			<article class="summary-card">
				<span>완료 대상자</span><strong>9명</strong><small>완료율 37.5%</small>
			</article>
		</div>

		<article class="panel">
			<div class="panel-title">
				<div>
					<h2>온보딩 대상자별 이용 현황</h2>
					<p>대상자의 신청 자료와 진행 상태를 확인합니다.</p>
				</div>
				<span>총 {{ users.length }}명</span>
			</div>
			<div class="table-wrap">
				<table>
					<thead><tr><th>대상자</th><th>소속</th><th>신청 자료</th><th>마지막 활동</th><th>진행률</th><th>상태</th></tr></thead>
					<tbody>
						<tr v-for="item in users" :key="item.email">
							<td><div class="person"><span class="avatar">{{ item.name.charAt(0) }}</span><div><strong>{{ item.name }}</strong><small>{{ item.email }}</small></div></div></td>
							<td>{{ item.team }}</td><td>{{ item.materials }}개</td><td>{{ item.lastActive }}</td>
							<td><div class="progress-cell"><div class="progress-track"><span :style="{ width: `${item.progress}%` }"></span></div><b>{{ item.progress }}%</b></div></td>
							<td><span class="status" :class="item.statusClass">{{ item.status }}</span></td>
						</tr>
					</tbody>
				</table>
			</div>
		</article>
	</section>
</template>

<script setup>
const users = [
	{ name: "김민준", email: "minjun@company.com", team: "플랫폼개발팀", materials: 8, lastActive: "오늘", progress: 88, status: "진행 중", statusClass: "active" },
	{ name: "이서연", email: "seoyeon@company.com", team: "서비스기획팀", materials: 6, lastActive: "어제", progress: 100, status: "완료", statusClass: "done" },
	{ name: "박지호", email: "jiho@company.com", team: "데이터팀", materials: 5, lastActive: "2일 전", progress: 62, status: "진행 중", statusClass: "active" },
	{ name: "최유진", email: "yujin@company.com", team: "인사팀", materials: 7, lastActive: "4일 전", progress: 35, status: "관심 필요", statusClass: "warning" },
	{ name: "정하늘", email: "haneul@company.com", team: "재무팀", materials: 4, lastActive: "오늘", progress: 100, status: "완료", statusClass: "done" },
	{ name: "한도윤", email: "doyun@company.com", team: "보안팀", materials: 3, lastActive: "7일 전", progress: 20, status: "관심 필요", statusClass: "warning" },
];
</script>
