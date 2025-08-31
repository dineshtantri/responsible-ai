export interface User {
  id: string;
  email: string;
  firstName: string;
  lastName: string;
  first_name?: string;
  last_name?: string;
  role: 'student' | 'instructor' | 'admin';
  created_at?: string;
}

export interface Course {
  id: string;
  title: string;
  description: string;
  week: number;
  order_index: number;
  learning_objectives: string;
  prerequisites: string;
  estimated_duration: number;
  lessons?: Lesson[];
}

export interface Lesson {
  id: string;
  course_id: string;
  title: string;
  content: string;
  lesson_type: 'theory' | 'interactive' | 'hands-on';
  code_template?: string;
  expected_output?: string;
  order_index: number;
}

export interface UserProgress {
  id: string;
  user_id: string;
  course_id: string;
  lesson_id?: string;
  status: 'not_started' | 'in_progress' | 'completed';
  completion_percentage: number;
  last_accessed: string;
  completed_at?: string;
  course_title?: string;
  lesson_title?: string;
}

export interface AuthState {
  user: User | null;
  token: string | null;
  isAuthenticated: boolean;
  isLoading: boolean;
}

export interface DashboardData {
  courseProgress: Array<{
    id: string;
    title: string;
    description: string;
    week: number;
    total_lessons: number;
    completed_lessons: number;
    last_accessed: string;
  }>;
  recentActivity: Array<{
    last_accessed: string;
    course_title: string;
    lesson_title: string;
    status: string;
  }>;
}