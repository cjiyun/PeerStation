import { defineStore } from 'pinia'
import { ref } from 'vue'
import { courseApi } from '@/api/course.js'
import { authApi } from '@/api/auth.js'
import { CATEGORY_FILTERS, categoryLabel } from '@/constants/domain.js'
import { FEATURED_DOCS } from '@/constants/featuredDocs.js'

const instructorNames = new Map()

export const useCourseStore = defineStore('course', () => {
  // courses = 인수인계 자료 목록
  const courses = ref([])
  const selectedCourse = ref(null)
  const loading = ref(false)
  const error = ref(null)
  const selectedCategory = ref('전체')

  // 업무/문서 카테고리 (개발, 기획, 인사, 재무, 사내규정, 기업문화)
  const categories = CATEGORY_FILTERS

  function normalizeCategory(category) {
    if (!category) return ''
    return categoryLabel(category)
  }

  function normalizeCourse(course) {
    if (!course || typeof course !== 'object') return course

    return {
      ...course,
      category: normalizeCategory(course.category)
    }
  }

  async function withInstructorName(course) {
    const normalized = normalizeCourse(course)
    if (!normalized?.instructorId || normalized.instructorName) return normalized

    if (!instructorNames.has(normalized.instructorId)) {
      const request = authApi.getUser(normalized.instructorId)
        .then(res => res.data?.data?.name ?? res.data?.name ?? null)
        .catch(() => null)
      instructorNames.set(normalized.instructorId, request)
    }

    return {
      ...normalized,
      instructorName: await instructorNames.get(normalized.instructorId)
    }
  }

  async function fetchCourses() {
    loading.value = true
    error.value = null

    try {
      const res = await courseApi.getAll()
      console.log('[CourseStore] fetchCourses response =', res.data)

      const rawCourses = Array.isArray(res.data?.data)
        ? res.data.data
        : Array.isArray(res.data)
          ? res.data
          : []

      courses.value = await Promise.all(rawCourses.map(withInstructorName))

      console.log('[CourseStore] normalized courses =', courses.value)
    } catch (e) {
      console.error('[CourseStore] fetchCourses failed:', e)
      error.value = e.message || '인수인계 자료 목록을 불러오지 못했습니다.'
      courses.value = []
    } finally {
      loading.value = false
    }
  }

  async function fetchCourse(id) {
    loading.value = true
    error.value = null

    try {
      const featuredDoc = FEATURED_DOCS.find(doc => doc.id === String(id))
      if (featuredDoc) {
        selectedCourse.value = {
          ...featuredDoc,
          instructorName: featuredDoc.owner,
          enrollmentCount: 0,
          mock: true
        }
        return
      }

      const res = await courseApi.getById(id)
      console.log('[CourseStore] fetchCourse response =', res.data)

      const rawCourse =
        res.data?.data && typeof res.data.data === 'object'
          ? res.data.data
          : res.data

      selectedCourse.value = await withInstructorName(rawCourse)

      console.log('[CourseStore] normalized selectedCourse =', selectedCourse.value)
    } catch (e) {
      console.error('[CourseStore] fetchCourse failed:', e)
      error.value = e.message || '인수인계 자료 정보를 불러오지 못했습니다.'
      selectedCourse.value = null
    } finally {
      loading.value = false
    }
  }

  function setCategory(cat) {
    selectedCategory.value = cat
  }

  return {
    courses,
    selectedCourse,
    loading,
    error,
    categories,
    selectedCategory,
    normalizeCategory,
    normalizeCourse,
    fetchCourses,
    fetchCourse,
    setCategory
  }
})
