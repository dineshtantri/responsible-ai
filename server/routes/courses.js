const express = require('express');
const { v4: uuidv4 } = require('uuid');
const { db } = require('../database/schema');
const { authenticateToken } = require('./auth');

const router = express.Router();

router.get('/', (req, res) => {
  const query = `SELECT * FROM courses ORDER BY week, order_index`;
  
  db.all(query, [], (err, courses) => {
    if (err) {
      return res.status(500).json({ error: 'Failed to fetch courses' });
    }
    res.json(courses);
  });
});

router.get('/:courseId', (req, res) => {
  const { courseId } = req.params;
  
  const courseQuery = 'SELECT * FROM courses WHERE id = ?';
  const lessonsQuery = 'SELECT * FROM lessons WHERE course_id = ? ORDER BY order_index';
  
  db.get(courseQuery, [courseId], (err, course) => {
    if (err) {
      return res.status(500).json({ error: 'Failed to fetch course' });
    }
    
    if (!course) {
      return res.status(404).json({ error: 'Course not found' });
    }
    
    db.all(lessonsQuery, [courseId], (err, lessons) => {
      if (err) {
        return res.status(500).json({ error: 'Failed to fetch lessons' });
      }
      
      res.json({ ...course, lessons });
    });
  });
});

router.get('/:courseId/lessons/:lessonId', (req, res) => {
  const { lessonId } = req.params;
  
  const query = 'SELECT * FROM lessons WHERE id = ?';
  
  db.get(query, [lessonId], (err, lesson) => {
    if (err) {
      return res.status(500).json({ error: 'Failed to fetch lesson' });
    }
    
    if (!lesson) {
      return res.status(404).json({ error: 'Lesson not found' });
    }
    
    res.json(lesson);
  });
});

router.post('/', authenticateToken, (req, res) => {
  if (req.user.role !== 'instructor' && req.user.role !== 'admin') {
    return res.status(403).json({ error: 'Insufficient permissions' });
  }

  const { title, description, week, orderIndex, learningObjectives, prerequisites, estimatedDuration } = req.body;
  const courseId = uuidv4();

  const query = `INSERT INTO courses 
    (id, title, description, week, order_index, learning_objectives, prerequisites, estimated_duration)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?)`;

  db.run(query, [courseId, title, description, week, orderIndex, learningObjectives, prerequisites, estimatedDuration], function(err) {
    if (err) {
      return res.status(500).json({ error: 'Failed to create course' });
    }

    res.status(201).json({ id: courseId, message: 'Course created successfully' });
  });
});

router.post('/:courseId/lessons', authenticateToken, (req, res) => {
  if (req.user.role !== 'instructor' && req.user.role !== 'admin') {
    return res.status(403).json({ error: 'Insufficient permissions' });
  }

  const { courseId } = req.params;
  const { title, content, lessonType, codeTemplate, expectedOutput, orderIndex } = req.body;
  const lessonId = uuidv4();

  const query = `INSERT INTO lessons 
    (id, course_id, title, content, lesson_type, code_template, expected_output, order_index)
    VALUES (?, ?, ?, ?, ?, ?, ?, ?)`;

  db.run(query, [lessonId, courseId, title, content, lessonType, codeTemplate, expectedOutput, orderIndex], function(err) {
    if (err) {
      return res.status(500).json({ error: 'Failed to create lesson' });
    }

    res.status(201).json({ id: lessonId, message: 'Lesson created successfully' });
  });
});

module.exports = router;