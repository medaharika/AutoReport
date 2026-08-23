from apscheduler.schedulers.blocking import BlockingScheduler
from ..pipeline import generate_report

def run_schedule(source, template, output_format, interval_minutes=None, daily_hour=9):
    scheduler = BlockingScheduler()
    kwargs = {"source": source, "template_path": template, "output_format": output_format}
    if interval_minutes:
        scheduler.add_job(lambda: generate_report(**kwargs), "interval", minutes=interval_minutes)
        print(f"Scheduled every {interval_minutes} minute(s). Press Ctrl+C to stop.")
    else:
        scheduler.add_job(lambda: generate_report(**kwargs), "cron", hour=daily_hour, minute=0)
        print(f"Scheduled daily at {daily_hour:02d}:00. Press Ctrl+C to stop.")
    try:
        scheduler.start()
    except (KeyboardInterrupt, SystemExit):
        scheduler.shutdown(wait=False)
