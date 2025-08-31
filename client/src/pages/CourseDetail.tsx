import React, { useState, useEffect } from 'react';
import { useParams, Link } from 'react-router-dom';
import { courseAPI, progressAPI } from '../services/api';
import { Course, UserProgress } from '../types';
import LoadingSpinner from '../components/LoadingSpinner';

const CourseDetail: React.FC = () => {
  const { courseId } = useParams<{ courseId: string }>();
  const [course, setCourse] = useState<Course | null>(null);
  const [progress, setProgress] = useState<UserProgress[]>([]);
  const [isLoading, setIsLoading] = useState(true);

  useEffect(() => {
    const fetchCourseData = async () => {
      if (!courseId) return;
      
      try {
        const [courseData, progressData] = await Promise.all([
          courseAPI.getCourse(courseId),
          progressAPI.getCourseProgress(courseId),
        ]);
        setCourse(courseData);
        setProgress(progressData);
      } catch (error) {
        console.error('Failed to fetch course data:', error);
      } finally {
        setIsLoading(false);
      }
    };

    fetchCourseData();
  }, [courseId]);

  if (isLoading) {
    return <LoadingSpinner />;
  }

  if (!course) {
    return (
      <div className="text-center py-12">
        <p className="text-gray-500">Course not found</p>
        <Link to="/courses" className="mt-4 inline-block text-blue-600 hover:text-blue-800">
          Back to Courses
        </Link>
      </div>
    );
  }

  const getLessonProgress = (lessonId: string) => {
    return progress.find(p => p.lesson_id === lessonId);
  };

  const getStatusIcon = (status?: string) => {
    switch (status) {
      case 'completed':
        return '✅';
      case 'in_progress':
        return '🔄';
      default:
        return '⭕';
    }
  };

  const getStatusText = (status?: string) => {
    switch (status) {
      case 'completed':
        return 'Completed';
      case 'in_progress':
        return 'In Progress';
      default:
        return 'Not Started';
    }
  };

  const getDifficultyColor = (week: number) => {
    if (week === 1) return 'bg-green-100 text-green-800';
    if (week === 2) return 'bg-yellow-100 text-yellow-800';
    return 'bg-red-100 text-red-800';
  };

  const getDifficultyText = (week: number) => {
    if (week === 1) return 'Beginner';
    if (week === 2) return 'Intermediate';
    return 'Advanced';
  };

  const completedLessons = progress.filter(p => p.status === 'completed').length;
  const totalLessons = course.lessons?.length || 0;
  const progressPercentage = totalLessons > 0 ? Math.round((completedLessons / totalLessons) * 100) : 0;

  return (
    <div className="space-y-6">
      <div className="flex items-center space-x-4">
        <Link
          to="/courses"
          className="text-blue-600 hover:text-blue-800 font-medium"
        >
          ← Back to Courses
        </Link>
      </div>

      <div className="bg-white rounded-lg shadow-md overflow-hidden">
        <div className="p-6">
          <div className="flex items-start justify-between mb-4">
            <div className="flex-1">
              <div className="flex items-center space-x-3 mb-2">
                <span className={`inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium ${getDifficultyColor(course.week)}`}>
                  {getDifficultyText(course.week)}
                </span>
                <span className="text-sm text-gray-500">
                  Week {course.week}
                </span>
                <span className="text-sm text-gray-500">
                  {Math.round(course.estimated_duration / 60)} hours
                </span>
              </div>
              <h1 className="text-3xl font-bold text-gray-900 mb-2">
                {course.title}
              </h1>
              <p className="text-gray-600 mb-4">
                {course.description}
              </p>
            </div>
          </div>

          <div className="mb-6">
            <div className="flex items-center justify-between mb-2">
              <h3 className="text-lg font-semibold text-gray-900">Progress</h3>
              <span className="text-sm text-gray-600">
                {completedLessons} of {totalLessons} lessons completed
              </span>
            </div>
            <div className="bg-gray-200 rounded-full h-3">
              <div
                className="bg-blue-600 h-3 rounded-full transition-all duration-300"
                style={{ width: `${progressPercentage}%` }}
              ></div>
            </div>
            <div className="text-sm text-gray-600 mt-1">{progressPercentage}% complete</div>
          </div>

          <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
            <div>
              <h3 className="text-lg font-semibold text-gray-900 mb-2">Learning Objectives</h3>
              <p className="text-gray-600">
                {course.learning_objectives}
              </p>
            </div>
            {course.prerequisites && (
              <div>
                <h3 className="text-lg font-semibold text-gray-900 mb-2">Prerequisites</h3>
                <p className="text-gray-600">
                  {course.prerequisites}
                </p>
              </div>
            )}
          </div>
        </div>
      </div>

      <div className="bg-white rounded-lg shadow">
        <div className="p-6">
          <h2 className="text-xl font-semibold text-gray-900 mb-4">Course Lessons</h2>
          
          {!course.lessons || course.lessons.length === 0 ? (
            <div className="text-center py-8">
              <p className="text-gray-500">No lessons available yet</p>
            </div>
          ) : (
            <div className="space-y-4">
              {course.lessons
                .sort((a, b) => a.order_index - b.order_index)
                .map((lesson) => {
                  const lessonProgress = getLessonProgress(lesson.id);
                  return (
                    <div
                      key={lesson.id}
                      className="border border-gray-200 rounded-lg p-4 hover:shadow-md transition-shadow"
                    >
                      <div className="flex items-start justify-between">
                        <div className="flex-1">
                          <div className="flex items-center space-x-2 mb-2">
                            <span className="text-lg">{getStatusIcon(lessonProgress?.status)}</span>
                            <h3 className="text-lg font-medium text-gray-900">
                              {lesson.title}
                            </h3>
                            <span className={`inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium ${
                              lesson.lesson_type === 'theory' ? 'bg-blue-100 text-blue-800' :
                              lesson.lesson_type === 'interactive' ? 'bg-purple-100 text-purple-800' :
                              'bg-green-100 text-green-800'
                            }`}>
                              {lesson.lesson_type}
                            </span>
                          </div>
                          <p className="text-gray-600 mb-3">
                            {lesson.content.length > 150 
                              ? `${lesson.content.substring(0, 150)}...`
                              : lesson.content
                            }
                          </p>
                          <div className="flex items-center justify-between">
                            <span className="text-sm text-gray-500">
                              Status: {getStatusText(lessonProgress?.status)}
                            </span>
                            <Link
                              to={`/courses/${courseId}/lessons/${lesson.id}`}
                              className="bg-blue-600 text-white px-4 py-2 rounded-md hover:bg-blue-700 transition-colors"
                            >
                              {lessonProgress?.status === 'completed' ? 'Review' : 
                               lessonProgress?.status === 'in_progress' ? 'Continue' : 'Start'}
                            </Link>
                          </div>
                        </div>
                      </div>
                    </div>
                  );
                })}
            </div>
          )}
        </div>
      </div>
    </div>
  );
};

export default CourseDetail;