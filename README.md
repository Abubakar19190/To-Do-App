# Petcon Digital Diary - Task Management with Notifications

A Flask-based task management application with automatic email notifications for overdue tasks.

## Features

- ✅ Add tasks with deadlines
- ✅ Email notifications for overdue tasks
- ✅ Background task monitoring (checks every 5 minutes)
- ✅ Visual indicators for overdue tasks
- ✅ Mark tasks as complete
- ✅ Delete tasks

## Setup Instructions

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure Email Settings

Create a `.env` file in the project root with your email credentials:

```env
EMAIL_USER=your-email@gmail.com
EMAIL_PASS=your-app-password
TEST_EMAIL=test@example.com
```

**Important:** For Gmail, you need to use an "App Password" instead of your regular password:
1. Enable 2-factor authentication on your Google account
2. Generate an App Password for this application
3. Use that App Password in the EMAIL_PASS field

### 3. Run the Application

```bash
python app.py
```

The application will start on `http://localhost:5000`

## How Notifications Work

### Automatic Background Monitoring
- The application runs a background scheduler that checks for overdue tasks every 5 minutes
- When a task becomes overdue, an email notification is automatically sent to the user
- Each task will only receive one notification (tracked by `notification_sent` field)

### Manual Testing
You can test the notification system using the test script:

```bash
python test_notifications.py
```

### Adding Tasks with Notifications
1. Enter an email address in the "name" field when adding a task
2. Set a deadline using the datetime picker
3. The system will automatically send an email when the deadline passes

## Database Schema

The application uses SQLite with the following Task model:
- `id`: Primary key
- `name`: Email address for notifications (optional)
- `title`: Task description
- `completed`: Boolean flag for completion status
- `deadline`: DateTime for task deadline
- `created_at`: Timestamp when task was created
- `notification_sent`: Boolean flag to prevent duplicate notifications

## Troubleshooting

### Email Notifications Not Working
1. Check your `.env` file has correct email credentials
2. Ensure you're using an App Password for Gmail
3. Check the console output for error messages
4. Verify the email address format is correct

### Background Scheduler Issues
- The scheduler runs in the background and logs to console
- Check console output for scheduler status messages
- Restart the application if scheduler stops working

## Security Notes

- Change the `secret_key` in production
- Use environment variables for sensitive data
- Consider using a production-grade database for larger deployments
- Implement proper user authentication for production use

## Dependencies

- Flask: Web framework
- Flask-SQLAlchemy: Database ORM
- Flask-Mail: Email functionality
- APScheduler: Background task scheduling
- python-dotenv: Environment variable management
