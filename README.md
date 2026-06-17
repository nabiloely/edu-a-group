# edu-a-group Odoo.sh Project

This repository is prepared for the standalone educational Odoo database `edu-a-group`.

## Target

- Odoo version: 19.0
- Hosting: Odoo.sh
- Database backup to import: `C:\Users\dell\Downloads\edu-a-group.dump.zip`
- Production branch: `main`
- Test branch: `staging`
- Custom modules folder: `custom_addons`

## Odoo.sh Setup

1. Create a new Odoo.sh project named `edu-a-group`.
2. Connect this repository to the project.
3. Set the project version to Odoo 19.0.
4. Push `main` as the production branch.
5. Create/push `staging` and set it as a staging branch in Odoo.sh.
6. Import the backup ZIP from `C:\Users\dell\Downloads\edu-a-group.dump.zip`.
7. After restore, reset the administrator password from Odoo.sh or the Odoo shell.
8. Open Apps, update the app list, then install `Education Custom Base`.

Odoo.sh automatically detects folders containing Odoo modules, so modules under `custom_addons` are deployable without a local `odoo.conf`.

## Development Flow

Build every requested change as a custom module or as an extension of an existing custom module.

1. Develop and push to `staging`.
2. Test the Odoo.sh staging build and database.
3. Install/upgrade the custom module in staging.
4. After approval, merge the change into `main`.

Do not mix this project with any rental project database, filestore, or repository.

## Local Git Helper

Git is required by Odoo.sh/GitHub. If Git is installed later, run:

```powershell
.\scripts\init_git_after_install.ps1 -RemoteUrl "https://github.com/YOUR_ACCOUNT/edu-a-group.git"
```

Replace the remote URL with the GitHub repository connected to Odoo.sh.
