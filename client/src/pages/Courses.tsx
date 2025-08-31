import React, { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import { courseAPI } from '../services/api';
import { Course } from '../types';
import LoadingSpinner from '../components/LoadingSpinner';

const Courses: React.FC = () => {
  const [courses, setCourses] = useState<Course[]>([]);
  const [isLoading, setIsLoading] = useState(true);
  const [selectedWeek, setSelectedWeek] = useState<number | 'all'>('all');

  useEffect(() => {
    const fetchCourses = async () => {
      try {
        const coursesData = await courseAPI.getAllCourses();
        setCourses(coursesData);
      } catch (error) {
        console.error('Failed to fetch courses:', error);
      } finally {
        setIsLoading(false);
      }
    };

    fetchCourses();
  }, []);

  if (isLoading) {
    return <LoadingSpinner />;
  }

  const weeks = Array.from(new Set(courses.map(course => course.week))).sort();
  const filteredCourses = selectedWeek === 'all' 
    ? courses 
    : courses.filter(course => course.week === selectedWeek);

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

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-3xl font-bold text-gray-900">Courses</h1>
        <p className="mt-2 text-gray-600">
          Master responsible AI through our structured curriculum
        </p>
      </div>

      <div className="bg-white p-6 rounded-lg shadow">
        <h2 className="text-lg font-semibold text-gray-900 mb-4">Learning Path</h2>
        <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
          <div className="text-center">
            <div className="bg-green-100 rounded-full w-16 h-16 flex items-center justify-center mx-auto mb-2">
              <span className="text-2xl font-bold text-green-600">1</span>
            </div>
            <h3 className="font-semibold text-gray-900">Week 1: Foundation</h3>
            <p className="text-sm text-gray-600">Bias detection and fairness metrics</p>
          </div>
          <div className="text-center">
            <div className="bg-yellow-100 rounded-full w-16 h-16 flex items-center justify-center mx-auto mb-2">
              <span className="text-2xl font-bold text-yellow-600">2</span>
            </div>
            <h3 className="font-semibold text-gray-900">Week 2: Advanced</h3>
            <p className="text-sm text-gray-600">Explainability and privacy techniques</p>
          </div>
          <div className="text-center">
            <div className="bg-red-100 rounded-full w-16 h-16 flex items-center justify-center mx-auto mb-2">
              <span className="text-2xl font-bold text-red-600">3</span>
            </div>
            <h3 className="font-semibold text-gray-900">Week 3: Applied</h3>
            <p className="text-sm text-gray-600">Documentation and governance</p>
          </div>
        </div>
      </div>

      <div className="flex space-x-4 mb-6">
        <button
          onClick={() => setSelectedWeek('all')}
          className={`px-4 py-2 rounded-md ${
            selectedWeek === 'all'
              ? 'bg-blue-600 text-white'
              : 'bg-gray-200 text-gray-700 hover:bg-gray-300'
          }`}
        >
          All Courses
        </button>
        {weeks.map(week => (
          <button
            key={week}
            onClick={() => setSelectedWeek(week)}
            className={`px-4 py-2 rounded-md ${
              selectedWeek === week
                ? 'bg-blue-600 text-white'
                : 'bg-gray-200 text-gray-700 hover:bg-gray-300'
            }`}
          >
            Week {week}
          </button>
        ))}
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {filteredCourses.map((course) => (
          <div key={course.id} className="bg-white rounded-lg shadow-md overflow-hidden hover:shadow-lg transition-shadow">
            <div className="p-6">
              <div className="flex items-center justify-between mb-2">
                <span className={`inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium ${getDifficultyColor(course.week)}`}>
                  {getDifficultyText(course.week)}
                </span>
                <span className="text-sm text-gray-500">
                  {Math.round(course.estimated_duration / 60)} hours
                </span>
              </div>
              
              <h3 className="text-xl font-semibold text-gray-900 mb-2">
                {course.title}
              </h3>
              
              <p className="text-gray-600 mb-4">
                {course.description}
              </p>
              
              <div className="mb-4">
                <h4 className="font-medium text-gray-900 mb-1">Learning Objectives:</h4>
                <p className="text-sm text-gray-600">
                  {course.learning_objectives}
                </p>
              </div>
              
              {course.prerequisites && (
                <div className="mb-4">
                  <h4 className="font-medium text-gray-900 mb-1">Prerequisites:</h4>
                  <p className="text-sm text-gray-600">
                    {course.prerequisites}
                  </p>
                </div>
              )}
              
              <div className="flex items-center justify-between">
                <span className="text-sm text-gray-500">
                  Week {course.week}
                </span>
                <Link
                  to={`/courses/${course.id}`}
                  className="bg-blue-600 text-white px-4 py-2 rounded-md hover:bg-blue-700 transition-colors"
                >
                  Start Course
                </Link>
              </div>
            </div>
          </div>
        ))}
      </div>

      {filteredCourses.length === 0 && (
        <div className="text-center py-12">
          <p className="text-gray-500">No courses found for the selected filter.</p>
        </div>
      )}
    </div>
  );
};

export default Courses;