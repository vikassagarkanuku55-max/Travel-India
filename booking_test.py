
import database

print("Booking database connection ready!")

# Test database table
bookings = database.get_all_bookings()

print("Total saved bookings:", len(bookings))
