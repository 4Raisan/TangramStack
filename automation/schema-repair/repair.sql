BEGIN;
SET LOCAL lock_timeout = '5s';
ALTER TABLE public.users ADD COLUMN IF NOT EXISTS "tokenVersion" integer NOT NULL DEFAULT 0;

DO $check$
BEGIN
  IF NOT EXISTS (
    SELECT 1 FROM information_schema.columns
    WHERE table_schema = 'public' AND table_name = 'users'
      AND column_name = 'tokenVersion' AND data_type = 'integer'
      AND is_nullable = 'NO' AND column_default = '0'
  ) THEN
    RAISE EXCEPTION 'Review the existing tokenVersion definition';
  END IF;
END
$check$;
COMMIT;
