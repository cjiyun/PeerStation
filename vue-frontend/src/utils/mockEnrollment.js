const key = userId => `mock_enrollments_${userId}`

export function getMockEnrollmentIds(userId) {
  if (!userId) return []
  return JSON.parse(localStorage.getItem(key(userId)) || '[]')
}

export function enrollMockCourse(userId, courseId) {
  const ids = new Set(getMockEnrollmentIds(userId))
  ids.add(courseId)
  localStorage.setItem(key(userId), JSON.stringify([...ids]))
}
