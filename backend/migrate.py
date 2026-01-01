"""
Migration script to add profile fields and confirmation status
"""
import psycopg2

# Database connection string
DATABASE_URL = "postgresql://postgres:root@localhost:5432/caabmo_db"

def run_migration():
    try:
        # Connect to the database
        conn = psycopg2.connect(DATABASE_URL)
        cursor = conn.cursor()
        
        print("Connected to database successfully!")
        print("Running migration...")
        
        # Add new columns to users table
        print("Adding profile columns to users table...")
        cursor.execute("""
            ALTER TABLE users 
            ADD COLUMN IF NOT EXISTS phone VARCHAR,
            ADD COLUMN IF NOT EXISTS address VARCHAR,
            ADD COLUMN IF NOT EXISTS profile_image VARCHAR;
        """)
        
        # Add status column to match_assignments table
        print("Adding status column to match_assignments table...")
        cursor.execute("""
            ALTER TABLE match_assignments 
            ADD COLUMN IF NOT EXISTS status VARCHAR DEFAULT 'pending';
        """)
        
        # Update existing records to have default status
        print("Updating existing records with default status...")
        cursor.execute("""
            UPDATE match_assignments 
            SET status = 'pending' 
            WHERE status IS NULL;
        """)
        
        # Commit the changes
        conn.commit()
        
        print("\n✅ Migration completed successfully!")
        print("   - Added phone, address, profile_image to users table")
        print("   - Added status column to match_assignments table")
        print("   - Updated existing records with default status")
        
        cursor.close()
        conn.close()
        
    except psycopg2.Error as e:
        print(f"\n❌ Migration failed: {e}")
        if conn:
            conn.rollback()
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")

if __name__ == "__main__":
    run_migration()
