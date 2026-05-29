Airline Seat Booking System:- A full-stack seat reservation system built with Flask and MySQL, featuring real-time seat availability, live database sync, and an interactive cabin map UI.

Features:-

1. Interactive cabin seat map with 60 seats (10 rows × 6 columns A–F).
2. Real-time seat availability — green for available, red for booked.
3. Seat booking with passenger name stored directly in MySQL.
4. Instant cancellation of any booked seat from the UI.
5. Live database sync — every page load fires a fresh query to MySQL.
6. Auto-refresh every 10 seconds so all users always see the latest status.
7. Double-booking prevention — seat availability is validated in the DB before every write.

Technologies used:-

1. Backend: Python, Flask
2. Database: MySQL
3. Frontend: HTML, CSS, JavaScript
4. Templating: Jinja2
5. DB Connector: mysql-connector-python
