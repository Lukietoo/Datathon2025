const express = require('express');
const router = express.Router();
const { body, param } = require('express-validator');
const taskController = require('../controllers/taskController');
const auth = require('../middleware/auth');

// All task routes require authentication
router.use(auth);

// Get all tasks for the current user
router.get('/', taskController.getAllTasks);

// Get a specific task
router.get('/:id', [
  param('id').isInt().withMessage('Invalid task ID')
], taskController.getTask);

// Create a new task
router.post('/', [
  body('title').trim().notEmpty().withMessage('Title is required'),
  body('description').optional().trim(),
  body('status').optional().isIn(['pending', 'in_progress', 'completed']).withMessage('Invalid status'),
  body('priority').optional().isIn(['low', 'medium', 'high']).withMessage('Invalid priority'),
  body('due_date').optional().isISO8601().withMessage('Invalid date format')
], taskController.createTask);

// Update a task
router.put('/:id', [
  param('id').isInt().withMessage('Invalid task ID'),
  body('title').optional().trim().notEmpty().withMessage('Title cannot be empty'),
  body('description').optional().trim(),
  body('status').optional().isIn(['pending', 'in_progress', 'completed']).withMessage('Invalid status'),
  body('priority').optional().isIn(['low', 'medium', 'high']).withMessage('Invalid priority'),
  body('due_date').optional().isISO8601().withMessage('Invalid date format')
], taskController.updateTask);

// Delete a task
router.delete('/:id', [
  param('id').isInt().withMessage('Invalid task ID')
], taskController.deleteTask);

module.exports = router;
