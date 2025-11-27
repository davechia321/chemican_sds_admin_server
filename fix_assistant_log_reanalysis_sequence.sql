-- Fix the assistant_log_reanalysis sequence
-- Run this if the table exists but the sequence doesn't

-- Create the sequence if it doesn't exist
CREATE SEQUENCE IF NOT EXISTS assistant_log_reanalysis_id_seq START WITH 1;

-- Set the sequence as the default for the id column
ALTER TABLE assistant_log_reanalysis 
    ALTER COLUMN id SET DEFAULT nextval('assistant_log_reanalysis_id_seq');

-- Set the sequence to start from the current max id + 1 (if there are existing rows)
DO $$
DECLARE
    max_id INTEGER;
BEGIN
    SELECT COALESCE(MAX(id), 0) INTO max_id FROM assistant_log_reanalysis;
    IF max_id > 0 THEN
        PERFORM setval('assistant_log_reanalysis_id_seq', max_id + 1);
    END IF;
END $$;

