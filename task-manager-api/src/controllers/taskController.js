const { validationResult } = require('express-validator');
const db = require('../config/database');

// Get all tasks for the current user
exports.getAllTasks = async (req, res) => {
  try {
    const { status, priority, sort = 'created_at', order = 'DESC' } = req.query;

    let sql = 'SELECT * FROM tasks WHERE user_id = ?';
    const params = [req.user.id];

    // Filter by status
    if (status) {
      sql += ' AND status = ?';
      params.push(status);
    }

    // Filter by priority
    if (priority) {
      sql += ' AND priority = ?';
      params.push(priority);
    }

    // Add sorting
    const validSortFields = ['created_at', 'updated_at', 'due_date', 'priority', 'status'];
    const validOrders = ['ASC', 'DESC'];

    if (validSortFields.includes(sort) && validOrders.includes(order.toUpperCase())) {
      sql += ` ORDER BY ${sort} ${order}`;
    }

    const tasks = await db.all(sql, params);

    res.json({
      count: tasks.length,
      tasks
    });
  } catch (error) {
    res.status(500).json({ error: error.message });
  }
};

// Get a specific task
exports.getTask = async (req, res) => {
  try {
    const errors = validationResult(req);
    if (!errors.isEmpty()) {
      return res.status(400).json({ errors: errors.array() });
    }

    const task = await db.get(
      'SELECT * FROM tasks WHERE id = ? AND user_id = ?',
      [req.params.id, req.user.id]
    );

    if (!task) {
      return res.status(404).json({ error: 'Task not found' });
    }

    res.json({ task });
  } catch (error) {
    res.status(500).json({ error: error.message });
  }
};

// Create a new task
exports.createTask = async (req, res) => {
  try {
    const errors = validationResult(req);
    if (!errors.isEmpty()) {
      return res.status(400).json({ errors: errors.array() });
    }

    const { title, description, status, priority, due_date } = req.body;

    const result = await db.run(
      `INSERT INTO tasks (user_id, title, description, status, priority, due_date)
       VALUES (?, ?, ?, ?, ?, ?)`,
      [
        req.user.id,
        title,
        description || null,
        status || 'pending',
        priority || 'medium',
        due_date || null
      ]
    );

    const task = await db.get('SELECT * FROM tasks WHERE id = ?', [result.lastID]);

    res.status(201).json({
      message: 'Task created successfully',
      task
    });
  } catch (error) {
    res.status(500).json({ error: error.message });
  }
};

// Update a task
exports.updateTask = async (req, res) => {
  try {
    const errors = validationResult(req);
    if (!errors.isEmpty()) {
      return res.status(400).json({ errors: errors.array() });
    }

    // Check if task exists and belongs to user
    const existingTask = await db.get(
      'SELECT * FROM tasks WHERE id = ? AND user_id = ?',
      [req.params.id, req.user.id]
    );

    if (!existingTask) {
      return res.status(404).json({ error: 'Task not found' });
    }

    const { title, description, status, priority, due_date } = req.body;

    await db.run(
      `UPDATE tasks
       SET title = COALESCE(?, title),
           description = COALESCE(?, description),
           status = COALESCE(?, status),
           priority = COALESCE(?, priority),
           due_date = COALESCE(?, due_date),
           updated_at = CURRENT_TIMESTAMP
       WHERE id = ?`,
      [title, description, status, priority, due_date, req.params.id]
    );

    const task = await db.get('SELECT * FROM tasks WHERE id = ?', [req.params.id]);

    res.json({
      message: 'Task updated successfully',
      task
    });
  } catch (error) {
    res.status(500).json({ error: error.message });
  }
};

// Delete a task
exports.deleteTask = async (req, res) => {
  try {
    const errors = validationResult(req);
    if (!errors.isEmpty()) {
      return res.status(400).json({ errors: errors.array() });
    }

    // Check if task exists and belongs to user
    const task = await db.get(
      'SELECT * FROM tasks WHERE id = ? AND user_id = ?',
      [req.params.id, req.user.id]
    );

    if (!task) {
      return res.status(404).json({ error: 'Task not found' });
    }

    await db.run('DELETE FROM tasks WHERE id = ?', [req.params.id]);

    res.json({
      message: 'Task deleted successfully',
      task
    });
  } catch (error) {
    res.status(500).json({ error: error.message });
  }
};
