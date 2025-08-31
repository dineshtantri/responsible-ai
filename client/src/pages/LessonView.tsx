import React, { useState, useEffect } from 'react';
import { useParams, Link, useNavigate } from 'react-router-dom';
import { courseAPI, progressAPI } from '../services/api';
import { Lesson, Course } from '../types';
import LoadingSpinner from '../components/LoadingSpinner';
import CodeEditor from '../components/CodeEditor';

const LessonView: React.FC = () => {
  const { courseId, lessonId } = useParams<{ courseId: string; lessonId: string }>();
  const navigate = useNavigate();
  const [lesson, setLesson] = useState<Lesson | null>(null);
  const [course, setCourse] = useState<Course | null>(null);
  const [code, setCode] = useState('');
  const [output, setOutput] = useState('');
  const [isLoading, setIsLoading] = useState(true);
  const [isExecuting, setIsExecuting] = useState(false);
  const [currentLessonIndex, setCurrentLessonIndex] = useState(0);

  useEffect(() => {
    const fetchLessonData = async () => {
      if (!courseId || !lessonId) return;

      try {
        const [lessonData, courseData] = await Promise.all([
          courseAPI.getLesson(courseId, lessonId),
          courseAPI.getCourse(courseId),
        ]);
        
        setLesson(lessonData);
        setCourse(courseData);
        setCode(lessonData.code_template || '');
        
        if (courseData.lessons) {
          const index = courseData.lessons.findIndex(l => l.id === lessonId);
          setCurrentLessonIndex(index);
        }
        
        await updateProgress('in_progress', 25);
      } catch (error) {
        console.error('Failed to fetch lesson data:', error);
      } finally {
        setIsLoading(false);
      }
    };

    fetchLessonData();
  }, [courseId, lessonId]);

  const updateProgress = async (status: string, percentage: number) => {
    if (!courseId || !lessonId) return;
    
    try {
      await progressAPI.updateProgress({
        courseId,
        lessonId,
        status,
        completionPercentage: percentage,
      });
    } catch (error) {
      console.error('Failed to update progress:', error);
    }
  };

  const executeCode = async () => {
    setIsExecuting(true);
    setOutput('');
    
    // Simulate code execution (in a real implementation, this would send to a backend service)
    setTimeout(() => {
      if (lesson?.expected_output) {
        setOutput(`Execution completed!\n\nExpected output:\n${lesson.expected_output}\n\nYour code executed successfully.`);
      } else {
        setOutput('Code executed successfully!\n\nNote: This is a simulation. In a full implementation, your code would be executed in a secure Python environment.');
      }
      setIsExecuting(false);
    }, 2000);
  };

  const markAsCompleted = async () => {
    await updateProgress('completed', 100);
    // Navigate to next lesson or back to course
    if (course?.lessons && currentLessonIndex < course.lessons.length - 1) {
      const nextLesson = course.lessons[currentLessonIndex + 1];
      navigate(`/courses/${courseId}/lessons/${nextLesson.id}`);
    } else {
      navigate(`/courses/${courseId}`);
    }
  };

  const getNextLesson = () => {
    if (!course?.lessons || currentLessonIndex >= course.lessons.length - 1) {
      return null;
    }
    return course.lessons[currentLessonIndex + 1];
  };

  const getPreviousLesson = () => {
    if (!course?.lessons || currentLessonIndex <= 0) {
      return null;
    }
    return course.lessons[currentLessonIndex - 1];
  };

  if (isLoading) {
    return <LoadingSpinner />;
  }

  if (!lesson || !course) {
    return (
      <div className="text-center py-12">
        <p className="text-gray-500">Lesson not found</p>
        <Link to={`/courses/${courseId}`} className="mt-4 inline-block text-blue-600 hover:text-blue-800">
          Back to Course
        </Link>
      </div>
    );
  }

  const nextLesson = getNextLesson();
  const previousLesson = getPreviousLesson();

  return (
    <div className="space-y-6">
      {/* Navigation */}
      <div className="flex items-center justify-between">
        <Link
          to={`/courses/${courseId}`}
          className="text-blue-600 hover:text-blue-800 font-medium"
        >
          ← Back to {course.title}
        </Link>
        <div className="text-sm text-gray-600">
          Lesson {currentLessonIndex + 1} of {course.lessons?.length || 0}
        </div>
      </div>

      {/* Lesson Content */}
      <div className="bg-white rounded-lg shadow-md overflow-hidden">
        <div className="p-6">
          <div className="flex items-center space-x-3 mb-4">
            <span className={`inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium ${
              lesson.lesson_type === 'theory' ? 'bg-blue-100 text-blue-800' :
              lesson.lesson_type === 'interactive' ? 'bg-purple-100 text-purple-800' :
              'bg-green-100 text-green-800'
            }`}>
              {lesson.lesson_type}
            </span>
          </div>
          
          <h1 className="text-3xl font-bold text-gray-900 mb-4">
            {lesson.title}
          </h1>
          
          <div className="prose max-w-none mb-6">
            <div className="text-gray-700 leading-relaxed whitespace-pre-wrap">
              {lesson.content}
            </div>
          </div>

          {/* Code Editor Section */}
          {lesson.lesson_type !== 'theory' && (
            <div className="border-t pt-6">
              <div className="flex items-center justify-between mb-4">
                <h2 className="text-xl font-semibold text-gray-900">Interactive Code Lab</h2>
                <button
                  onClick={executeCode}
                  disabled={isExecuting}
                  className="bg-green-600 text-white px-4 py-2 rounded-md hover:bg-green-700 disabled:opacity-50"
                >
                  {isExecuting ? 'Executing...' : 'Run Code'}
                </button>
              </div>
              
              <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
                <div>
                  <h3 className="text-sm font-medium text-gray-700 mb-2">Python Code</h3>
                  <CodeEditor
                    value={code}
                    onChange={setCode}
                    language="python"
                  />
                </div>
                
                <div>
                  <h3 className="text-sm font-medium text-gray-700 mb-2">Output</h3>
                  <div className="bg-gray-900 text-green-400 p-4 rounded-md font-mono text-sm h-64 overflow-y-auto">
                    {isExecuting ? (
                      <div className="flex items-center space-x-2">
                        <div className="animate-spin rounded-full h-4 w-4 border-b-2 border-green-400"></div>
                        <span>Executing code...</span>
                      </div>
                    ) : (
                      <pre className="whitespace-pre-wrap">{output || 'Run your code to see the output here...'}</pre>
                    )}
                  </div>
                </div>
              </div>
              
              {lesson.expected_output && (
                <div className="mt-4 p-4 bg-blue-50 rounded-md">
                  <h3 className="text-sm font-medium text-blue-900 mb-2">Expected Output:</h3>
                  <pre className="text-blue-800 text-sm whitespace-pre-wrap">{lesson.expected_output}</pre>
                </div>
              )}
            </div>
          )}
        </div>
      </div>

      {/* Navigation and Actions */}
      <div className="flex items-center justify-between">
        <div>
          {previousLesson && (
            <Link
              to={`/courses/${courseId}/lessons/${previousLesson.id}`}
              className="bg-gray-300 text-gray-700 px-4 py-2 rounded-md hover:bg-gray-400"
            >
              ← Previous: {previousLesson.title}
            </Link>
          )}
        </div>
        
        <div className="flex space-x-3">
          <button
            onClick={markAsCompleted}
            className="bg-green-600 text-white px-6 py-2 rounded-md hover:bg-green-700"
          >
            Mark as Complete
          </button>
          
          {nextLesson && (
            <Link
              to={`/courses/${courseId}/lessons/${nextLesson.id}`}
              className="bg-blue-600 text-white px-4 py-2 rounded-md hover:bg-blue-700"
            >
              Next: {nextLesson.title} →
            </Link>
          )}
        </div>
      </div>
    </div>
  );
};

export default LessonView;