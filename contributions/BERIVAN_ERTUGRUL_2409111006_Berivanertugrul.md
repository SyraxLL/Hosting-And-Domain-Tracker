# Berivan Ertuğrul

Student ID: 2409111006

GitHub: Berivanertugrul

Assigned area: CLI arguments, CRUD commands and examples.

## Actual contributions

- Wrote `cli.py` with `argparse`. The five actions (`--add`, `--list`, `--update`, `--delete`, `--days-left`) are in a mutually exclusive group, so exactly one runs at a time.
- Each action has its own set of required options. The CLI compares the options the user gave with the required set and rejects missing or extra ones.
- The service ID must be a positive integer, and `--days-left` must be at least 1.
- Database and validation errors are caught and printed as a short `Error:` message with exit code 1, instead of a traceback.

## Verification

- `python cli.py --list --add` → `argument --add: not allowed with argument --list`
- `python cli.py --delete --id 2 --customer x` → `Missing or extra options. Required options for this command: --id`
- `python cli.py --update --id abc --expires 2027-01-01` → `invalid int value: 'abc'`
- `python cli.py --days-left 0` → `Days left must be a positive integer.`

## Commit references

- https://github.com/SyraxLL/Hosting-And-Domain-Tracker/commit/33f499a5387b5be154a5535ae7612b75ff0c27e5
