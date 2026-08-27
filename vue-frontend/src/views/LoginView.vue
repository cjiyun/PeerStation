<template>
	<div class="login-page">
		<div class="login-layout">
			<!-- 좌측 브랜딩 -->
			<div class="login-left">
				<div class="brand">
					<img
						src="@/assets/images/logo/logo-symbol.png"
						:alt="BRAND_NAME"
						class="brand-logo"
					/>
					<span class="brand-name">{{ BRAND_NAME }}</span>
				</div>
				<div class="brand-content">
					<h2>다시 만나서<br />반갑습니다</h2>
					<p>사내 계정으로 로그인하고 온보딩 여정을 이어가세요.</p>
					<ul class="feature-list">
						<li v-for="f in features" :key="f">
							<span class="dot"></span>{{ f }}
						</li>
					</ul>
				</div>
			</div>

			<!-- 우측 -->
			<div class="login-right">
				<div class="login-box fade-in-up">
					<router-link to="/" class="back-link">← 홈으로</router-link>

					<!-- 로그인 영역 -->
					<div v-if="!showRegister && !showAdmin" class="section">
						<h3 class="section-title">로그인</h3>
						<p class="section-desc">
							{{ BRAND_NAME }} 사내 계정으로 로그인합니다.
						</p>
						<button class="btn btn-primary btn-full" @click="handleOAuth">
							로그인
						</button>
						<div class="switch-links">
							<div class="switch-link">
								계정이 없으신가요?
								<button class="text-btn" @click="showRegister = true">
									사내 계정 등록
								</button>
							</div>
							<div class="switch-link">
								관리자이신가요?
								<button class="text-btn" @click="showAdmin = true">
									관리자 로그인
								</button>
							</div>
						</div>
					</div>

					<!-- 회원가입 영역 -->
					<div v-else-if="showRegister" class="section">
						<h3 class="section-title">사내 계정 등록</h3>
						<form @submit.prevent="handleRegister" class="form">
							<div class="form-group">
								<label class="form-label">이름</label>
								<input
									v-model="registerForm.name"
									type="text"
									class="form-input"
									placeholder="홍길동"
									required
								/>
							</div>
							<div class="form-group">
								<label class="form-label">이메일</label>
								<input
									v-model="registerForm.email"
									type="email"
									class="form-input"
									placeholder="name@company.com"
									required
								/>
							</div>
							<div class="form-group">
								<label class="form-label">비밀번호</label>
								<input
									v-model="registerForm.password"
									type="password"
									class="form-input"
									placeholder="8자 이상"
									required
								/>
							</div>
							<div class="form-group">
								<label class="form-label">역할</label>
								<!--
                  role 값(STUDENT/INSTRUCTOR)은 백엔드 계약이라 그대로 두고 라벨만 매핑한다.
                  STUDENT    = 신입사원 / 온보딩 대상자 (New Joiner)
                  INSTRUCTOR = 인수인계 자료 작성자 (Knowledge Owner)
                -->
								<select v-model="registerForm.role" class="form-input">
									<option value="STUDENT">신입사원 (온보딩 대상자)</option>
									<option value="INSTRUCTOR">자료 작성자 (기존 직원)</option>
								</select>
							</div>
							<div v-if="error" class="error-msg">{{ error }}</div>
							<div v-if="success" class="success-msg">{{ success }}</div>
							<button
								type="submit"
								class="btn btn-primary btn-full"
								:disabled="loading"
							>
								<span v-if="loading">가입 중...</span>
								<span v-else>사내 계정 등록</span>
							</button>
						</form>
						<div class="switch-link">
							이미 계정이 있으신가요?
							<button class="text-btn" @click="showRegister = false">
								로그인
							</button>
						</div>
					</div>

					<!-- 관리자 로그인 영역 -->
					<div v-else class="section">
						<h3 class="section-title">관리자 로그인</h3>
						<p class="section-desc">온보딩 현황과 자료 이용률을 확인합니다.</p>
						<form class="form" @submit.prevent="handleAdminLogin">
							<div class="form-group">
								<label class="form-label">아이디</label>
								<input
									v-model="adminForm.username"
									class="form-input"
									autocomplete="username"
									required
								/>
							</div>
							<div class="form-group">
								<label class="form-label">비밀번호</label>
								<input
									v-model="adminForm.password"
									type="password"
									class="form-input"
									autocomplete="current-password"
									required
								/>
							</div>
							<div v-if="adminError" class="error-msg">{{ adminError }}</div>
							<button type="submit" class="btn btn-primary btn-full">
								관리자 로그인
							</button>
						</form>
						<div class="switch-link">
							일반 계정으로 로그인하시나요?
							<button class="text-btn" @click="showAdmin = false">
								일반 로그인
							</button>
						</div>
					</div>
				</div>
			</div>
		</div>
	</div>
</template>

<script setup>
import { ref } from "vue";
import { useRouter } from "vue-router";
import { useAuthStore } from "@/store/auth.js";
import { authApi } from "@/api/auth.js";
import { BRAND_NAME } from "@/constants/domain.js";

const auth = useAuthStore();
const router = useRouter();

const showRegister = ref(false);
const showAdmin = ref(false);
const loading = ref(false);
const error = ref("");
const success = ref("");
const adminError = ref("");
const adminForm = ref({ username: "", password: "" });

const registerForm = ref({
	name: "",
	email: "",
	password: "",
	role: "STUDENT",
});

const features = [
	"내 온보딩 미션 이어서 수행",
	"직무 맞춤 인수인계 자료 추천",
	"소속 부서·직무 정보 확인",
];

function handleOAuth() {
	auth.redirectToLogin();
}

function handleAdminLogin() {
	adminError.value = "";

	if (
		adminForm.value.username !== "admin" ||
		adminForm.value.password !== "admin"
	) {
		adminError.value = "관리자 아이디 또는 비밀번호가 올바르지 않습니다.";
		return;
	}

	auth.loginAsAdmin();
	router.replace("/admin");
}

async function handleRegister() {
	error.value = "";
	success.value = "";
	loading.value = true;
	try {
		await authApi.register(registerForm.value);
		success.value = "사내 계정 등록 완료! 로그인 화면으로 이동합니다.";
		registerForm.value = { name: "", email: "", password: "", role: "STUDENT" };
		setTimeout(() => {
			showRegister.value = false;
			success.value = "";
		}, 2000);
	} catch (e) {
		error.value = e.response?.data?.message || "사내 계정 등록에 실패했습니다.";
	} finally {
		loading.value = false;
	}
}
</script>

<style scoped>
.login-page {
	min-height: 100vh;
	display: flex;
	align-items: stretch;
}
.login-layout {
	display: grid;
	grid-template-columns: 1fr 1fr;
	width: 100%;
	min-height: 100vh;
}
.login-left {
	background: linear-gradient(
		160deg,
		var(--color-primary-dark) 0%,
		var(--color-primary) 50%,
		var(--color-secondary) 100%
	);
	padding: 48px;
	display: flex;
	flex-direction: column;
	gap: 48px;
}
.brand {
	display: flex;
	align-items: center;
	gap: 10px;
}
.brand-logo {
	width: 40px;
	height: 40px;
	border-radius: 10px;
	object-fit: contain;
}
.brand-name {
	font-size: 18px;
	font-weight: 700;
	color: #fff;
}
.brand-content h2 {
	font-size: 32px;
	font-weight: 700;
	color: #fff;
	line-height: 1.35;
	margin-bottom: 14px;
}
.brand-content p {
	font-size: 15px;
	color: rgba(255, 255, 255, 0.75);
	margin-bottom: 28px;
}
.feature-list {
	list-style: none;
	display: flex;
	flex-direction: column;
	gap: 12px;
}
.feature-list li {
	display: flex;
	align-items: center;
	gap: 10px;
	font-size: 14px;
	color: rgba(255, 255, 255, 0.85);
}
.dot {
	width: 7px;
	height: 7px;
	border-radius: 50%;
	background: rgba(255, 255, 255, 0.6);
	flex-shrink: 0;
}

.login-right {
	display: flex;
	align-items: center;
	justify-content: center;
	padding: 48px;
	background: var(--color-bg-primary);
}
.login-box {
	width: 100%;
	max-width: 400px;
}
.back-link {
	display: inline-block;
	font-size: 13px;
	color: var(--color-text-secondary);
	margin-bottom: 32px;
	transition: var(--transition);
}
.back-link:hover {
	color: var(--color-primary);
}

.section {
	display: flex;
	flex-direction: column;
	gap: 16px;
}
.section-title {
	font-size: 22px;
	font-weight: 700;
	color: var(--color-text-primary);
	margin-bottom: 4px;
}
.section-desc {
	font-size: 14px;
	color: var(--color-text-secondary);
	margin-bottom: 4px;
}

.form {
	display: flex;
	flex-direction: column;
	gap: 14px;
}
.form-group {
	display: flex;
	flex-direction: column;
	gap: 6px;
}
.form-label {
	font-size: 13px;
	font-weight: 500;
	color: var(--color-text-secondary);
}
.form-input {
	padding: 10px 14px;
	border: 1.5px solid var(--color-border);
	border-radius: var(--radius-md);
	font-size: 14px;
	font-family: var(--font-sans);
	color: var(--color-text-primary);
	background: var(--color-bg-primary);
	transition: var(--transition);
	outline: none;
}
.form-input:focus {
	border-color: var(--color-primary);
	box-shadow: 0 0 0 3px var(--color-primary-light);
}
.btn-full {
	width: 100%;
	padding: 12px;
	font-size: 15px;
	justify-content: center;
	margin-top: 4px;
}
.switch-links {
	display: flex;
	flex-direction: column;
	gap: 8px;
	margin-top: 4px;
}
.switch-link {
	text-align: center;
	font-size: 13px;
	color: var(--color-text-secondary);
	margin-top: 4px;
}
.switch-links .switch-link {
	margin-top: 0;
}
.text-btn {
	background: none;
	border: none;
	color: var(--color-primary);
	font-size: 13px;
	font-weight: 500;
	cursor: pointer;
	padding: 0 2px;
	text-decoration: underline;
}
.error-msg {
	padding: 10px 14px;
	background: #fef2f2;
	border: 1px solid #fecaca;
	border-radius: var(--radius-md);
	font-size: 13px;
	color: #dc2626;
}
.success-msg {
	padding: 10px 14px;
	background: #f0fdf4;
	border: 1px solid #bbf7d0;
	border-radius: var(--radius-md);
	font-size: 13px;
	color: #16a34a;
}
</style>
