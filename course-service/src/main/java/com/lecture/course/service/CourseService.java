package com.lecture.course.service;

import com.lecture.course.dto.CourseDto;
import com.lecture.course.entity.Course;
import com.lecture.course.repository.CourseRepository;
import lombok.RequiredArgsConstructor;
import org.springframework.data.domain.PageRequest;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.util.List;
import java.util.stream.Collectors;

@Service
@RequiredArgsConstructor
@Transactional(readOnly = true)
public class CourseService {

    private final CourseRepository courseRepository;

    /**
     * 강의 등록 (강사만 가능 - SecurityConfig에서 role 검증)
     */
    @Transactional
    public CourseDto.CourseResponse createCourse(CourseDto.CreateRequest request, Long instructorId) {
        Course course = Course.builder()
                .title(request.getTitle())
                .description(request.getDescription())
                .category(request.getCategory())
                .price(request.getPrice())
                .instructorId(instructorId)
                .build();

        return CourseDto.CourseResponse.from(courseRepository.save(course));
    }

    /**
     * 강의 단건 조회
     */
    public CourseDto.CourseResponse getCourse(Long id) {
        Course course = findCourseById(id);
        return CourseDto.CourseResponse.from(course);
    }

    /**
     * 전체 활성 강의 목록 조회
     */
    public List<CourseDto.CourseResponse> getAllCourses() {
        return courseRepository.findByStatus(Course.Status.ACTIVE).stream()
                .map(CourseDto.CourseResponse::from)
                .collect(Collectors.toList());
    }

    /**
     * 카테고리별 강의 조회
     */
    public List<CourseDto.CourseResponse> getCoursesByCategory(Course.Category category) {
        return courseRepository.findByCategoryAndStatus(category, Course.Status.ACTIVE).stream()
                .map(CourseDto.CourseResponse::from)
                .collect(Collectors.toList());
    }

    /**
     * 강의 존재 여부 확인 (Enrollment Service → Course Service REST 호출용)
     */
    public boolean existsCourse(Long id) {
        return courseRepository.existsById(id);
    }

    /**
     * 수강생 수 증가 (Enrollment Service 수강 활성화 시 호출)
     */
    @Transactional
    public void increaseEnrollmentCount(Long courseId) {
        Course course = findCourseById(courseId);
        course.increaseEnrollmentCount();
    }

    /**
     * 추천 서비스가 전체 강의 목록을 조회하지 않도록 수강 자료와 추천 후보만 반환한다.
     */
    public CourseDto.RecommendationDataResponse getRecommendationData(
            List<Long> enrolledCourseIds) {

        List<Course> enrolledCourses = enrolledCourseIds.isEmpty()
                ? List.of()
                : courseRepository.findAllById(enrolledCourseIds);
        List<Course.Category> categories = enrolledCourses.stream()
                .map(Course::getCategory)
                .distinct()
                .toList();
        List<Course> candidates = categories.isEmpty()
                ? List.of()
                : courseRepository.findByCategoryInAndStatusAndIdNotIn(
                        categories, Course.Status.ACTIVE, enrolledCourseIds);
        List<Course> popularCourses = enrolledCourseIds.isEmpty()
                ? courseRepository.findByStatusOrderByEnrollmentCountDescIdAsc(
                        Course.Status.ACTIVE, PageRequest.of(0, 5))
                : courseRepository.findByStatusAndIdNotInOrderByEnrollmentCountDescIdAsc(
                        Course.Status.ACTIVE, enrolledCourseIds, PageRequest.of(0, 5));

        return new CourseDto.RecommendationDataResponse(
                enrolledCourses.stream().map(CourseDto.CourseResponse::from).toList(),
                candidates.stream().map(CourseDto.CourseResponse::from).toList(),
                popularCourses.stream().map(CourseDto.CourseResponse::from).toList()
        );
    }

    private Course findCourseById(Long id) {
        return courseRepository.findById(id)
                .orElseThrow(() -> new IllegalArgumentException("강의를 찾을 수 없습니다: " + id));
    }
}
