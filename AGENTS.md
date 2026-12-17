# Working on Rice

- Extend `setup.yaml` and the existing task files. Keep install defaults in `vars/main.yaml` and instructions in the root README.
- Rice installs software. User configuration, wallpaper, shell history paths and editor plugins belong in dotfiles; build defaults and bindings belong in the forks. Do not copy them here or assert personal preferences.
- Preserve tracked edits, initial conflict backups and existing clones. Never run historical migrations during setup.
- Bootstrap over HTTPS. Only `gitssh` may restore credentials or switch recognized origins after strict SSH verification. Never print secrets or commit plaintext identities.
- Keep ordinary builds unprivileged. Review the pinned setuid slock source before updating it.
- Run the offline checks in README.md. A desktop install changes the real home and system; ask before running it or publishing changes.
