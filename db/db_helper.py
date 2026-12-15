import sqlite3 

class DBHelper:
    def __init__(self, db_path = ":memory:"):
        self.conn = sqlite3.connect(db_path)
        self.conn.row_factory = sqlite3.Row
        self.cursor = self.conn.cursor()
        
    def create_booking_table(self):
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS bookings (
                booking_id INTEGER PRIMARY KEY,
                firstname TEXT NOT NULL,
                lastname TEXT NOT NULL,
                totalprice INTEGER NOT NULL,
                depositpaid BOOLEAN NOT NULL
            )
        """)
        self.conn.commit()

    def insert_booking(self, booking_id, booking_data):
        self.cursor.execute(
            """
            INSERT INTO bookings (booking_id, firstname, lastname, totalprice, depositpaid)
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                booking_id,
                booking_data["firstname"],
                booking_data["lastname"],
                booking_data["totalprice"],
                booking_data["depositpaid"],
            ),
        )
        self.conn.commit()

    def get_booking_by_id(self,booking_id):
        self.cursor.execute("SELECT * from  bookings WHERE booking_id = ? ",
                            (booking_id,),
                            )
        return self.cursor.fetchone()

    def close(self):
        self.conn.close()

    def update_booking_firstname(self,booking_id,new_firstname):
        self.cursor.execute("UPDATE bookings SET firstname = ? WHERE booking_id = ?",
                            (new_firstname,booking_id))
        self.conn.commit()

    def delete_booking(self,booking_id):
        self.cursor.execute("DELETE FROM bookings WHERE booking_id = ?",
            (booking_id,),
        )
        self.conn.commit()
