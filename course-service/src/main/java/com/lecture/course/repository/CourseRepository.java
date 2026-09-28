package com.lecture.course.repository;

import com.lecture.course.entity.Course;
import org.springframework.data.domain.Pageable;
import org.springframework.data.jpa.repository.JpaRepository;

import java.util.List;

public interface CourseRepository extends JpaRepository<Course, Long> {

    // 카테고리별 강의 조회 (추천 서비스 사용)
    List<Course> findByCategoryAndStatus(Course.Category category, Course.Status status);

    // 강사별 강의 조회
    List<Course> findByInstructorId(Long instructorId);

    // 활성 강의 전체 조회
    List<Course> findByStatus(Course.Status status);

    List<Course> findByCategoryInAndStatusAndIdNotIn(
            List<Course.Category> categories,
            Course.Status status,
            List<Long> excludeIds
    );

    List<Course> findByStatusOrderByEnrollmentCountDescIdAsc(
            Course.Status status, Pageable pageable);

    List<Course> findByStatusAndIdNotInOrderByEnrollmentCountDescIdAsc(
            Course.Status status, List<Long> excludeIds, Pageable pageable);
}
