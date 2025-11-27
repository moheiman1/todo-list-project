#!/usr/bin/env python3
"""
زمان‌بندی خودکار برای اجرای دستورات
"""
import schedule
import time
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from scripts.close_overdue_tasks import close_overdue_tasks

def run_scheduler():
    """اجرای زمان‌بند برای دستورات مختلف"""
    print("⏰ Starting task scheduler...")
    
    # زمان‌بندی بستن تسک‌های overdue هر روز ساعت ۸ صبح
    schedule.every().day.at("08:00").do(close_overdue_tasks)
    
    # برای تست: هر ۲ دقیقه یکبار
    schedule.every(2).minutes.do(close_overdue_tasks)
    
    print("✅ Scheduler started. Running every 2 minutes for testing...")
    print("🛑 Press Ctrl+C to stop")
    
    try:
        while True:
            schedule.run_pending()
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n🛑 Scheduler stopped")

if __name__ == "__main__":
    run_scheduler()