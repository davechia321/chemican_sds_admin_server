-- Fix the assistant_log_reanalysis table to add proper defaults for timestamp columns

-- Add default values to created_at and updated_at columns
ALTER TABLE assistant_log_reanalysis 
    ALTER COLUMN created_at SET DEFAULT CURRENT_TIMESTAMP,
    ALTER COLUMN updated_at SET DEFAULT CURRENT_TIMESTAMP;

-- Also set NOT NULL constraints if they aren't already set
ALTER TABLE assistant_log_reanalysis 
    ALTER COLUMN created_at SET NOT NULL,
    ALTER COLUMN updated_at SET NOT NULL;

-- Update any existing rows that might have NULL values (if any)
UPDATE assistant_log_reanalysis 
SET 
    created_at = CURRENT_TIMESTAMP 
WHERE created_at IS NULL;

UPDATE assistant_log_reanalysis 
SET 
    updated_at = CURRENT_TIMESTAMP 
WHERE updated_at IS NULL;

