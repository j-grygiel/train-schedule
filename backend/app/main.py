from .db.db import init_db, create_stops, create_stop_times

def main():
    init_db()
    create_stops()
    create_stop_times()

if __name__ == "__main__":
    main()