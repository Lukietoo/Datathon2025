# Task Manager API

A RESTful API for managing tasks with user authentication, built with Node.js, Express, and SQLite.

![Node.js](https://img.shields.io/badge/Node.js-18.x-green)
![Express](https://img.shields.io/badge/Express-4.18-blue)
![SQLite](https://img.shields.io/badge/SQLite-3-lightblue)
![License](https://img.shields.io/badge/license-MIT-green)

## Features

- **User Authentication**: Secure registration and login with JWT tokens
- **CRUD Operations**: Create, Read, Update, and Delete tasks
- **Task Management**: Organize tasks with status, priority, and due dates
- **Filtering & Sorting**: Filter tasks by status/priority and sort by various fields
- **Input Validation**: Comprehensive request validation using express-validator
- **Secure Passwords**: Password hashing with bcryptjs
- **SQLite Database**: Lightweight, file-based database
- **RESTful Design**: Clean, intuitive API endpoints

## Technologies Used

- **Node.js** - JavaScript runtime
- **Express.js** - Web application framework
- **SQLite3** - Embedded database
- **JWT** - JSON Web Tokens for authentication
- **bcryptjs** - Password hashing
- **express-validator** - Request validation
- **CORS** - Cross-Origin Resource Sharing
- **dotenv** - Environment variable management

## Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd task-manager-api
   ```

2. **Install dependencies**
   ```bash
   npm install
   ```

3. **Configure environment variables**
   ```bash
   cp .env.example .env
   ```
   Edit `.env` and update the values:
   ```
   PORT=3000
   JWT_SECRET=your-super-secret-jwt-key
   ```

4. **Start the server**
   ```bash
   # Production
   npm start

   # Development (with auto-reload)
   npm run dev
   ```

The API will be available at `http://localhost:3000`

## API Endpoints

### User Endpoints

#### Register a new user
```http
POST /api/users/register
Content-Type: application/json

{
  "username": "johndoe",
  "email": "john@example.com",
  "password": "securepassword123"
}
```

#### Login
```http
POST /api/users/login
Content-Type: application/json

{
  "email": "john@example.com",
  "password": "securepassword123"
}
```

Response includes a JWT token for authentication.

#### Get current user profile
```http
GET /api/users/me
Authorization: Bearer <your-jwt-token>
```

### Task Endpoints

All task endpoints require authentication via JWT token in the Authorization header.

#### Get all tasks
```http
GET /api/tasks
Authorization: Bearer <your-jwt-token>

# Optional query parameters:
# ?status=pending|in_progress|completed
# ?priority=low|medium|high
# ?sort=created_at|updated_at|due_date|priority|status
# ?order=ASC|DESC
```

#### Get a specific task
```http
GET /api/tasks/:id
Authorization: Bearer <your-jwt-token>
```

#### Create a new task
```http
POST /api/tasks
Authorization: Bearer <your-jwt-token>
Content-Type: application/json

{
  "title": "Complete project documentation",
  "description": "Write comprehensive README and API docs",
  "status": "pending",
  "priority": "high",
  "due_date": "2024-12-31T23:59:59.000Z"
}
```

#### Update a task
```http
PUT /api/tasks/:id
Authorization: Bearer <your-jwt-token>
Content-Type: application/json

{
  "status": "completed",
  "priority": "medium"
}
```

#### Delete a task
```http
DELETE /api/tasks/:id
Authorization: Bearer <your-jwt-token>
```

## Project Structure

```
task-manager-api/
├── src/
│   ├── config/
│   │   └── database.js       # Database configuration and helpers
│   ├── controllers/
│   │   ├── userController.js # User-related logic
│   │   └── taskController.js # Task-related logic
│   ├── middleware/
│   │   └── auth.js           # Authentication middleware
│   ├── routes/
│   │   ├── userRoutes.js     # User routes
│   │   └── taskRoutes.js     # Task routes
│   └── server.js             # Application entry point
├── .env.example              # Example environment variables
├── .gitignore
├── package.json
└── README.md
```

## Database Schema

### Users Table
```sql
CREATE TABLE users (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  username TEXT UNIQUE NOT NULL,
  email TEXT UNIQUE NOT NULL,
  password TEXT NOT NULL,
  created_at DATETIME DEFAULT CURRENT_TIMESTAMP
);
```

### Tasks Table
```sql
CREATE TABLE tasks (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  user_id INTEGER NOT NULL,
  title TEXT NOT NULL,
  description TEXT,
  status TEXT DEFAULT 'pending',
  priority TEXT DEFAULT 'medium',
  due_date DATETIME,
  created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
  updated_at DATETIME DEFAULT CURRENT_TIMESTAMP,
  FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);
```

## Usage Examples

### Using cURL

```bash
# Register a user
curl -X POST http://localhost:3000/api/users/register \
  -H "Content-Type: application/json" \
  -d '{"username":"john","email":"john@example.com","password":"password123"}'

# Login
curl -X POST http://localhost:3000/api/users/login \
  -H "Content-Type: application/json" \
  -d '{"email":"john@example.com","password":"password123"}'

# Create a task (replace <TOKEN> with your JWT)
curl -X POST http://localhost:3000/api/tasks \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <TOKEN>" \
  -d '{"title":"My Task","description":"Task description","priority":"high"}'

# Get all tasks
curl -X GET http://localhost:3000/api/tasks \
  -H "Authorization: Bearer <TOKEN>"
```

### Using JavaScript (Fetch API)

```javascript
// Register
const response = await fetch('http://localhost:3000/api/users/register', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({
    username: 'john',
    email: 'john@example.com',
    password: 'password123'
  })
});
const data = await response.json();
const token = data.token;

// Create a task
await fetch('http://localhost:3000/api/tasks', {
  method: 'POST',
  headers: {
    'Content-Type': 'application/json',
    'Authorization': `Bearer ${token}`
  },
  body: JSON.stringify({
    title: 'My Task',
    description: 'Task description',
    priority: 'high'
  })
});
```

## Security Features

- **Password Hashing**: All passwords are hashed using bcryptjs before storage
- **JWT Authentication**: Secure token-based authentication
- **Input Validation**: All inputs are validated and sanitized
- **SQL Injection Protection**: Parameterized queries prevent SQL injection
- **CORS**: Configurable cross-origin resource sharing

## Future Enhancements

- Add task categories and tags
- Implement task sharing and collaboration
- Add file attachments to tasks
- Implement email notifications for due dates
- Add pagination for large task lists
- Create comprehensive unit and integration tests
- Add API rate limiting
- Implement refresh tokens
- Add task comments and activity history

## Contributing

Pull requests are welcome! For major changes, please open an issue first to discuss what you would like to change.

## License

MIT License - feel free to use this project for learning and portfolio purposes!
