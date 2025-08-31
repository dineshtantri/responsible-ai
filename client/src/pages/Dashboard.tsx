import React, { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import { userAPI, progressAPI } from '../services/api';
import { DashboardData } from '../types';
import LoadingSpinner from '../components/LoadingSpinner';

const Dashboard: React.FC = () => {
  const [dashboardData, setDashboardData] = useState<DashboardData | null>(null);
  const [analytics, setAnalytics] = useState<any>(null);
  const [isLoading, setIsLoading] = useState(true);

  useEffect(() => {
    const fetchDashboardData = async () => {
      try {
        const [dashboard, analyticsData] = await Promise.all([
          userAPI.getDashboard(),
          progressAPI.getAnalytics(),
        ]);
        setDashboardData(dashboard);
        setAnalytics(analyticsData);
      } catch (error) {
        console.error('Failed to fetch dashboard data:', error);
      } finally {
        setIsLoading(false);
      }
    };

    fetchDashboardData();
  }, []);

  if (isLoading) {
    return <LoadingSpinner />;
  }

  const getProgressPercentage = (completed: number, total: number) => {
    return total > 0 ? Math.round((completed / total) * 100) : 0;
  };

  const getProgressColor = (percentage: number) => {
    if (percentage >= 75) return 'bg-green-500';
    if (percentage >= 50) return 'bg-yellow-500';
    if (percentage >= 25) return 'bg-orange-500';
    return 'bg-red-500';
  };

  return (
    <div className="space-y-6">
      <div>
        <h1 className="text-3xl font-bold text-gray-900">Dashboard</h1>
        <p className="mt-2 text-gray-600">
          Welcome to your Responsible AI learning journey
        </p>
      </div>

      {analytics && (
        <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
          <div className="bg-white p-6 rounded-lg shadow">
            <div className="text-2xl font-bold text-blue-600">{analytics.courses_enrolled || 0}</div>
            <div className="text-gray-600">Courses Enrolled</div>
          </div>
          <div className="bg-white p-6 rounded-lg shadow">
            <div className="text-2xl font-bold text-green-600">{analytics.lessons_completed || 0}</div>
            <div className="text-gray-600">Lessons Completed</div>
          </div>
          <div className="bg-white p-6 rounded-lg shadow">
            <div className="text-2xl font-bold text-purple-600">{analytics.total_lessons_accessed || 0}</div>
            <div className="text-gray-600">Lessons Accessed</div>
          </div>
          <div className="bg-white p-6 rounded-lg shadow">
            <div className="text-2xl font-bold text-orange-600">
              {Math.round(analytics.average_progress || 0)}%
            </div>
            <div className="text-gray-600">Average Progress</div>
          </div>
        </div>
      )}

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <div className="bg-white p-6 rounded-lg shadow">
          <h2 className="text-xl font-semibold text-gray-900 mb-4">Course Progress</h2>
          {dashboardData?.courseProgress.length === 0 ? (
            <div className="text-center py-8">
              <p className="text-gray-500">No courses started yet</p>
              <Link
                to="/courses"
                className="mt-4 inline-block bg-blue-600 text-white px-4 py-2 rounded hover:bg-blue-700"
              >
                Browse Courses
              </Link>
            </div>
          ) : (
            <div className="space-y-4">
              {dashboardData?.courseProgress.map((course) => {
                const progressPercentage = getProgressPercentage(
                  course.completed_lessons,
                  course.total_lessons
                );
                return (
                  <div key={course.id} className="border-l-4 border-blue-500 pl-4">
                    <div className="flex justify-between items-start">
                      <div className="flex-1">
                        <Link
                          to={`/courses/${course.id}`}
                          className="text-lg font-medium text-blue-600 hover:text-blue-800"
                        >
                          {course.title}
                        </Link>
                        <p className="text-sm text-gray-600 mt-1">
                          Week {course.week} • {course.completed_lessons} of {course.total_lessons} lessons completed
                        </p>
                        <div className="mt-2">
                          <div className="bg-gray-200 rounded-full h-2">
                            <div
                              className={`h-2 rounded-full ${getProgressColor(progressPercentage)}`}
                              style={{ width: `${progressPercentage}%` }}
                            ></div>
                          </div>
                          <div className="text-sm text-gray-500 mt-1">{progressPercentage}% complete</div>
                        </div>
                      </div>
                    </div>
                  </div>
                );
              })}
            </div>
          )}
        </div>

        <div className="bg-white p-6 rounded-lg shadow">
          <h2 className="text-xl font-semibold text-gray-900 mb-4">Recent Activity</h2>
          {dashboardData?.recentActivity.length === 0 ? (
            <div className="text-center py-8">
              <p className="text-gray-500">No recent activity</p>
            </div>
          ) : (
            <div className="space-y-3">
              {dashboardData?.recentActivity.map((activity, index) => (
                <div key={index} className="flex items-center space-x-3">
                  <div className={`w-3 h-3 rounded-full ${
                    activity.status === 'completed' ? 'bg-green-400' : 
                    activity.status === 'in_progress' ? 'bg-yellow-400' : 'bg-gray-400'
                  }`}></div>
                  <div className="flex-1">
                    <p className="text-sm font-medium text-gray-900">
                      {activity.lesson_title ? 
                        `${activity.lesson_title} in ${activity.course_title}` : 
                        activity.course_title
                      }
                    </p>
                    <p className="text-xs text-gray-500">
                      {new Date(activity.last_accessed).toLocaleDateString()} • {activity.status.replace('_', ' ')}
                    </p>
                  </div>
                </div>
              ))}
            </div>
          )}
        </div>
      </div>

      <div className="bg-blue-50 border border-blue-200 rounded-lg p-6">
        <h3 className="text-lg font-semibold text-blue-900 mb-2">
          Ready to continue learning?
        </h3>
        <p className="text-blue-700 mb-4">
          Explore our structured curriculum designed to teach you responsible AI practices through hands-on examples.
        </p>
        <Link
          to="/courses"
          className="bg-blue-600 text-white px-6 py-2 rounded-md hover:bg-blue-700 transition-colors"
        >
          View All Courses
        </Link>
      </div>
    </div>
  );
};

export default Dashboard;