const express = require('express');
const { db } = require('../database/schema');
const { authenticateToken } = require('./auth');

const router = express.Router();

router.get('/profile', authenticateToken, (req, res) => {
  const query = 'SELECT id, email, first_name, last_name, role, created_at FROM users WHERE id = ?';
  
  db.get(query, [req.user.userId], (err, user) => {
    if (err) {
      return res.status(500).json({ error: 'Failed to fetch profile' });
    }
    
    if (!user) {
      return res.status(404).json({ error: 'User not found' });
    }
    
    res.json(user);
  });
});

router.put('/profile', authenticateToken, (req, res) => {
  const { firstName, lastName } = req.body;
  
  if (!firstName || !lastName) {
    return res.status(400).json({ error: 'First name and last name are required' });
  }
  
  const query = 'UPDATE users SET first_name = ?, last_name = ?, updated_at = CURRENT_TIMESTAMP WHERE id = ?';
  
  db.run(query, [firstName, lastName, req.user.userId], function(err) {
    if (err) {
      return res.status(500).json({ error: 'Failed to update profile' });
    }
    
    res.json({ message: 'Profile updated successfully' });
  });
});

router.get('/dashboard', authenticateToken, (req, res) => {
  const progressQuery = `
    SELECT 
      c.id,
      c.title,
      c.description,
      c.week,
      COUNT(l.id) as total_lessons,
      COUNT(CASE WHEN up.status = 'completed' THEN 1 END) as completed_lessons,
      MAX(up.last_accessed) as last_accessed
    FROM courses c
    LEFT JOIN lessons l ON c.id = l.course_id
    LEFT JOIN user_progress up ON c.id = up.course_id AND up.user_id = ?
    GROUP BY c.id, c.title, c.description, c.week
    ORDER BY c.week, c.order_index
  `;
  
  db.all(progressQuery, [req.user.userId], (err, courseProgress) => {
    if (err) {
      return res.status(500).json({ error: 'Failed to fetch dashboard data' });
    }
    
    const recentActivityQuery = `
      SELECT 
        up.last_accessed,
        c.title as course_title,
        l.title as lesson_title,
        up.status
      FROM user_progress up
      JOIN courses c ON up.course_id = c.id
      LEFT JOIN lessons l ON up.lesson_id = l.id
      WHERE up.user_id = ?
      ORDER BY up.last_accessed DESC
      LIMIT 5
    `;
    
    db.all(recentActivityQuery, [req.user.userId], (err, recentActivity) => {
      if (err) {
        return res.status(500).json({ error: 'Failed to fetch recent activity' });
      }
      
      res.json({
        courseProgress,
        recentActivity
      });
    });
  });
});

module.exports = router;