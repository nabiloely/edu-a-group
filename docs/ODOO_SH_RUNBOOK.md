# Odoo.sh Runbook for edu-a-group

## Import the Database

Use the Odoo.sh project UI to import the full backup ZIP:

`C:\Users\dell\Downloads\edu-a-group.dump.zip`

The ZIP already contains:

- `dump.sql`
- `filestore/`

Do not unzip it before importing through Odoo.sh.

## Reset Administrator Password

After the database is restored, reset the administrator account password.

Known administrator login found in the dump:

`nabilo.ely@gmail.com`

Recommended temporary password policy:

- Generate a unique password at execution time.
- Share it only with the project owner.
- Change it after first login.

If using Odoo shell on Odoo.sh, the reset can be done with:

```python
user = env["res.users"].search([("login", "=", "nabilo.ely@gmail.com")], limit=1)
user.password = "REPLACE_WITH_TEMP_PASSWORD"
```

## Verify Restore

- The build is green.
- The public Odoo.sh URL opens.
- Login works with the reset administrator password.
- Attachments/images load, confirming the filestore was restored.
- Apps list can find `Education Custom Base`.
- Installing `Education Custom Base` succeeds without missing module errors.

## Branch Policy

- `main`: stable educational environment.
- `staging`: test environment for every change before promotion.

