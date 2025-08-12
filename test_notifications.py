#!/usr/bin/env python3
"""
Test script for the notification system
"""
import os
from datetime import datetime, timedelta
from dotenv import load_dotenv
from app import app, db, Task, send_notification_email

# Load environment variables
load_dotenv()

def test_notification_system():
    """Test the notification system"""
    with app.app_context():
        # Create a test task that's overdue
        test_email = os.getenv("TEST_EMAIL", "test@example.com")
        
        # Create an overdue task
        overdue_task = Task(
            name=test_email,
            title="Test Overdue Task",
            deadline=datetime.now() - timedelta(hours=1),  # 1 hour ago
            completed=False,
            notification_sent=False
        )
        
        db.session.add(overdue_task)
        db.session.commit()
        
        print(f"Created test task: {overdue_task.title}")
        print(f"Deadline: {overdue_task.deadline}")
        print(f"Email: {overdue_task.name}")
        
        # Test sending notification
        print("\nTesting notification email...")
        success = send_notification_email(overdue_task)
        
        if success:
            print("✅ Notification email sent successfully!")
        else:
            print("❌ Failed to send notification email")
        
        # Clean up
        db.session.delete(overdue_task)
        db.session.commit()
        print("Test task cleaned up")

if __name__ == "__main__":
    test_notification_system()
