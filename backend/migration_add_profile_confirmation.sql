-- Migration: Add profile fields and confirmation status
-- Run this script in PostgreSQL to update the database schema

-- Add new columns to users table
ALTER TABLE users 
ADD COLUMN IF NOT EXISTS phone VARCHAR,
ADD COLUMN IF NOT EXISTS address VARCHAR,
ADD COLUMN IF NOT EXISTS profile_image VARCHAR;

-- Add status column to match_assignments table
ALTER TABLE match_assignments 
ADD COLUMN IF NOT EXISTS status VARCHAR DEFAULT 'pending';

-- Update existing records to have default status
UPDATE match_assignments 
SET status = 'pending' 
WHERE status IS NULL;
