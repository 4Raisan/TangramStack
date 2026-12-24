from pathlib import Path
sql = Path('repair.sql').read_text().strip()
assert sql.startswith('BEGIN;') and sql.endswith('COMMIT;')
assert 'ADD COLUMN IF NOT EXISTS' in sql and 'RAISE EXCEPTION' in sql
assert 'DROP ' not in sql
print('Passed')
