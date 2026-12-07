
from backend.database import get_database_status

print("Checking Supabase connection...")

if get_database_status():
    print("SUCCESS: Supabase connected!")
else:
    print("FAILED: Check your .env credentials and RLS policies.")
