from .db.db import init_db, create_stops

def main():
    init_db()
    create_stops()

if __name__ == "__main__":
    main()