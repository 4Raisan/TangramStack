<h1><img src="assets/banner.svg" width="100%" alt="Legacy Schema Repair"></h1>

Add a missing version column only if absent after checking the baseline.

![Schema baseline → Transaction → Add column → Verify contract](assets/architecture.svg)

## Use in your project

Copy [repair.sql](repair.sql) into your project. For PostgreSQL, review public.users, the integer tokenVersion default and lock budget against your migration history. Back up the database. Run psql with ON_ERROR_STOP enabled against staging first. An incompatible existing column aborts the transaction.

## Local check

Run `python example.py` with Python 3.10+ beside the file. The [offline check](example.py) inspects the configuration and prints `Passed`. YAML checks use PyYAML. Test production services in a staging environment before deployment.

## Source

Adapted from [Luxora · backend/prisma/migrations/20260829070000_reconcile_token_version_baseline/migration.sql line 6](https://github.com/4Raisan/Luxora/blob/cc2bc5b560f98ab9c428cd495a58e2bb70310048/backend/prisma/migrations/20260829070000_reconcile_token_version_baseline/migration.sql#L6) by Rashen Anupama (4Raisan). Inventory T018 · [MIT license](../../LICENSE).
