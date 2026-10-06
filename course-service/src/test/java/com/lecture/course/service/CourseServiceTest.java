package com.lecture.course.service;

import com.lecture.course.dto.CourseDto;
import com.lecture.course.entity.Course;
import com.lecture.course.repository.CourseRepository;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.api.extension.ExtendWith;
import org.mockito.InjectMocks;
import org.mockito.Mock;
import org.mockito.junit.jupiter.MockitoExtension;
import org.springframework.data.domain.PageRequest;

import java.math.BigDecimal;
import java.util.List;

import static org.assertj.core.api.Assertions.assertThat;
import static org.mockito.Mockito.verify;
import static org.mockito.Mockito.when;

@ExtendWith(MockitoExtension.class)
class CourseServiceTest {

    @Mock
    private CourseRepository courseRepository;

    @InjectMocks
    private CourseService courseService;

    @Test
    void returnsOnlyEnrolledCoursesAndSameCategoryCandidates() {
        Course enrolled = course(1L, Course.Category.BACKEND);
        Course candidate = course(2L, Course.Category.BACKEND);
        Course popular = course(3L, Course.Category.DEVOPS);
        when(courseRepository.findAllById(List.of(1L))).thenReturn(List.of(enrolled));
        when(courseRepository.findByCategoryInAndStatusAndIdNotIn(
                List.of(Course.Category.BACKEND), Course.Status.ACTIVE, List.of(1L)))
                .thenReturn(List.of(candidate));
        when(courseRepository.findByStatusAndIdNotInOrderByEnrollmentCountDescIdAsc(
                Course.Status.ACTIVE, List.of(1L), PageRequest.of(0, 5)))
                .thenReturn(List.of(popular));

        CourseDto.RecommendationDataResponse response =
                courseService.getRecommendationData(List.of(1L));

        assertThat(response.getEnrolledCourses()).extracting(CourseDto.CourseResponse::getId)
                .containsExactly(1L);
        assertThat(response.getCandidateCourses()).extracting(CourseDto.CourseResponse::getId)
                .containsExactly(2L);
        assertThat(response.getPopularCourses()).extracting(CourseDto.CourseResponse::getId)
                .containsExactly(3L);
        verify(courseRepository).findByCategoryInAndStatusAndIdNotIn(
                List.of(Course.Category.BACKEND), Course.Status.ACTIVE, List.of(1L));
    }

    private Course course(Long id, Course.Category category) {
        return Course.builder()
                .id(id)
                .title("course-" + id)
                .category(category)
                .price(BigDecimal.ZERO)
                .instructorId(1L)
                .build();
    }
}
