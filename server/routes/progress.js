const express = require('express');
const { v4: uuidv4 } = require('uuid');
const { db } = require('../database/schema');
const { authenticateToken } = require('./auth');

const router = express.Router();

router.get('/', authenticateToken, (req, res) => {
  const query = `
    SELECT 
      up.*,
      c.title as course_title,
      l.title as lesson_title
    FROM user_progress up
    LEFT JOIN courses c ON up.course_id = c.id
    LEFT JOIN lessons l ON up.lesson_id = l.id
    WHERE up.user_id = ?
    ORDER BY up.last_accessed DESC
  `;
  
  db.all(query, [req.user.userId], (err, progress) => {
    if (err) {
      return res.status(500).json({ error: 'Failed to fetch progress' });
    }
    res.json(progress);
  });
});

router.get('/course/:courseId', authenticateToken, (req, res) => {
  const { courseId } = req.params;
  
  const query = `
    SELECT 
      up.*,
      l.title as lesson_title,
      l.order_index
    FROM user_progress up
    LEFT JOIN lessons l ON up.lesson_id = l.id
    WHERE up.user_id = ? AND up.course_id = ?
    ORDER BY l.order_index
  `;
  
  db.all(query, [req.user.userId, courseId], (err, progress) => {
    if (err) {
      return res.status(500).json({ error: 'Failed to fetch course progress' });
    }
    res.json(progress);
  });
});

router.post('/update', authenticateToken, (req, res) => {
  const { courseId, lessonId, status, completionPercentage } = req.body;
  const userId = req.user.userId;
  
  const checkQuery = 'SELECT * FROM user_progress WHERE user_id = ? AND course_id = ? AND lesson_id = ?';
  
  db.get(checkQuery, [userId, courseId, lessonId], (err, existing) => {
    if (err) {
      return res.status(500).json({ error: 'Failed to check progress' });
    }
    
    if (existing) {
      const updateQuery = `
        UPDATE user_progress 
        SET status = ?, completion_percentage = ?, last_accessed = CURRENT_TIMESTAMP,
            completed_at = CASE WHEN ? = 'completed' THEN CURRENT_TIMESTAMP ELSE completed_at END
        WHERE user_id = ? AND course_id = ? AND lesson_id = ?
      `;
      
      db.run(updateQuery, [status, completionPercentage, status, userId, courseId, lessonId], function(err) {
        if (err) {
          return res.status(500).json({ error: 'Failed to update progress' });
        }
        res.json({ message: 'Progress updated successfully' });
      });
    } else {
      const insertQuery = `
        INSERT INTO user_progress (id, user_id, course_id, lesson_id, status, completion_percentage, completed_at)
        VALUES (?, ?, ?, ?, ?, ?, CASE WHEN ? = 'completed' THEN CURRENT_TIMESTAMP ELSE NULL END)
      `;
      
      const progressId = uuidv4();
      db.run(insertQuery, [progressId, userId, courseId, lessonId, status, completionPercentage, status], function(err) {
        if (err) {
          return res.status(500).json({ error: 'Failed to create progress record' });
        }
        res.json({ message: 'Progress created successfully' });
      });
    }
  });
});

router.get('/analytics', authenticateToken, (req, res) => {
  const analyticsQuery = `
    SELECT 
      COUNT(DISTINCT course_id) as courses_enrolled,
      COUNT(CASE WHEN status = 'completed' THEN 1 END) as lessons_completed,
      COUNT(*) as total_lessons_accessed,
      AVG(completion_percentage) as average_progress
    FROM user_progress 
    WHERE user_id = ?
  `;
  
  db.get(analyticsQuery, [req.user.userId], (err, analytics) => {
    if (err) {
      return res.status(500).json({ error: 'Failed to fetch analytics' });
    }
    res.json(analytics);
  });
});

module.exports = router;