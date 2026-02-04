from .db.db import init_db, create_stops, create_stop_times, create_calendar

def main():
    init_db()
    # create_stops()
    # create_stop_times()
    create_calendar()

if __name__ == "__main__":
    main()