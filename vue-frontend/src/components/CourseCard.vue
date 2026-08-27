<template>
  <router-link :to="`/courses/${course.id}`" class="course-card">
    <!-- 카테고리 아이콘 -->
    <div class="card-thumb" :class="cat.bg">
      <span class="thumb-icon">{{ cat.icon }}</span>
    </div>

    <!-- 내용 -->
    <div class="card-body">
      <span class="badge" :class="cat.badge">{{ cat.label }}</span>
      <h3 class="card-title">{{ course.title }}</h3>
      <div class="card-meta">
        <!-- instructorName = 인수인계 자료 작성자 (Knowledge Owner) -->
        <span class="instructor">작성자 {{ course.instructorName || '-' }}</span>

        <!--
          TODO(frontend): 매핑표상 '결제'는 '신입사원의 필요 인수인계 자료 신청'으로 바뀐다.
          즉 이 화면에서 금액 노출은 사라지는 것이 맞다.
          다만 백엔드 Course.price 가 @NotNull 이라 로직은 그대로 두었으니,
          제거 여부가 확정되면 아래 한 줄과 등록 폼의 가격 입력란을 함께 정리할 것.
        -->
        <span class="price">₩{{ formattedPrice }}</span>
      </div>
      <div class="card-footer">
        <!-- enrollmentCount = 온보딩 참여자 수 -->
        <span class="enrolled">온보딩 참여자 {{ formattedCount }}명</span>
      </div>
    </div>
  </router-link>
</template>

<script setup>
import { computed } from 'vue'
import { resolveCategory } from '@/constants/domain.js'

const props = defineProps({
  course: { type: Object, required: true }
})

// enum(BACKEND...) 이든 이미 변환된 라벨('개발')이든 모두 처리
const cat = computed(() => resolveCategory(props.course.category))

const formattedPrice = computed(() => {
  const value = Number(props.course.price ?? 0)
  return Number.isNaN(value) ? '0' : value.toLocaleString()
})

const formattedCount = computed(() => {
  const value = Number(props.course.enrollmentCount ?? 0)
  return Number.isNaN(value) ? '0' : value.toLocaleString()
})
</script>

<style scoped>
.course-card {
  display: flex;
  flex-direction: column;
  background: var(--color-bg-primary);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-lg);
  overflow: hidden;
  transition: var(--transition);
  cursor: pointer;
}
.course-card:hover {
  transform: translateY(-3px);
  box-shadow: var(--shadow-md);
  border-color: var(--color-border-hover);
}
.card-thumb {
  height: 120px;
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
.thumb-icon {
  font-size: 44px;
  line-height: 1;
}
.card-body {
  padding: 14px 16px;
  display: flex;
  flex-direction: column;
  gap: 6px;
  flex: 1;
}
.card-title {
  font-size: 14px;
  font-weight: 600;
  color: var(--color-text-primary);
  line-height: 1.4;
}
.card-meta {
  display: flex;
  justify-content: space-between;
  align-items: center;
}
.instructor {
  font-size: 12px;
  color: var(--color-text-secondary);
}
.price {
  font-size: 14px;
  font-weight: 600;
  color: var(--color-primary);
}
.card-footer {
  margin-top: 2px;
}
.enrolled {
  font-size: 11px;
  color: var(--color-text-muted);
}
</style>
