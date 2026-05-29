from flask import Flask, redirect, render_template, request, url_for, jsonify
import mysql.connector
from mysql.connector import Error

app = Flask(__name__)

ROWS = 10
COL_LABELS = ['A', 'B', 'C', 'D', 'E', 'F']

#DATABASE CONNECTION
DB_CONFIG = {
    'host': 'localhost',
    'port': 3306,
    'user': 'root',
    'password': 'anirudh2502',
    'database': 'airline_booking'
}

#DB HELPER --> it opens and returns a new connection to the database each time it's called.
def get_db():
    conn = mysql.connector.connect (**DB_CONFIG)
    return conn


#ADDING APP ROUTES 
@app.route('/')      #IT SHOWS THE SEAT MAP (AVAILABLE OR BOOKED)
def index():
    conn = get_db()
    cursor = conn.cursor(dictionary=True)
    cursor.execute('SELECT * FROM seats ORDER BY row_num, col_label')
    all_seats = cursor.fetchall()
    cursor.close()
    conn.close()

    #BUILDING THE SEATING ARRANGEMENT LIKE A 2-D GRID (LIST OF 6 SEATS DICTIONARY 
    seats_grid = []
    for row_num in range(1, ROWS + 1):
        row = [s for s in all_seats if s['row_num'] == row_num]
        seats_grid.append(row)
    total = len(all_seats)
    booked = sum(1 for s in all_seats if s['status'] == 'booked')
    available = total - booked
    return render_template('index.html',
                            seats_grid=seats_grid,
                            col_labels=COL_LABELS,
                            total=total,
                            booked=booked,
                            available=available)


#ENDPOINT TO BOOK A SEAT AND UPDATE THE STATUS IN THE DATABASE
@app.route('/book', methods=['POST'])
def book_seat():
    seat_id = request.form.get('seat_id', '').strip().upper()           #.strip() removes any accidental spaces from the beginning and end  of what the user has typed.
    passenger_name = request.form.get('passenger_name', '').strip()
    if not seat_id or not passenger_name:
        return redirect(url_for('index'))       #redirect back to '/' 
    conn = get_db()
    cursor = conn.cursor(dictionary=True)
    #checking the current status in MySQL db before updating --> important if they are 2 users trying to book the same seat at the same time
    cursor.execute('SELECT status FROM seats WHERE seat_id = %s', (seat_id,))
    seat  = cursor.fetchone()

    #WE NEED TO ENSURE IF A SEAT WITH A PARTICULAR ID EXISTS OR NOT, IF YES THEN CHECK THE AVAILABILITY 
    if seat and seat['status'] == 'available':
        cursor.execute("UPDATE seats SET status = 'booked', passenger_name = %s, booked_at = NOW() WHERE seat_id = %s", (passenger_name, seat_id))
        conn.commit()     #COMMITS TO MYSQL IMMEDIATELY 
    cursor.close()
    conn.close()
    return redirect(url_for('index'))        #REDIRECTS BACK TO '/'


@app.route('/cancel', methods=['POST'])
def cancel_seat():
    seat_id = request.form.get('seat_id', '').strip().upper()       #.strip() removes any accidental spaces from the beginning nd end of what the user has typed
    conn = get_db()
    cursor = conn.cursor()
    
    cursor.execute("UPDATE seats SET status = 'available', passenger_name = NULL, booked_at = NOW() WHERE seat_id = %s", (seat_id,))
    conn.commit()     #commits to MySQL immediately
    cursor.close()
    conn.close()
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True, port=5001)
