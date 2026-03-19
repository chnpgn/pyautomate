"""The schedule module"""

import time
import schedule


def task():
    """The function containing the actual work to be done."""
    current_time = time.strftime("%H:%M:%S")
    print(f"[{current_time}] Task executed! Press Ctrl+C to stop.")


def main():
    """Initializes the schedule and starts the infinite loop."""

    # 1. Clear any existing jobs to prevent duplicates on restart
    schedule.clear()

    # 2. Define the schedule ONCE
    # You can change this to .minutes, .hour, or .day.at("10:30")
    schedule.every(10).seconds.do(task)

    print("Scheduler started. Running every 10 seconds...")

    # 3. The Main Loop
    try:
        while True:
            # Checks if any scheduled task is ready to run
            schedule.run_pending()

            # Vital: Pause for 1 second to keep CPU usage at 0%
            time.sleep(1)

    except KeyboardInterrupt:
        print("\nStopping scheduler... Goodbye!")


if __name__ == "__main__":
    main()
