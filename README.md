# Rice

Debian 12+ desktop installer for x86_64 and ARM64. Run from this checkout as your desktop user, **not root**. Requires internet and sudo.

## Install

```sh
sudo apt update
sudo apt install -y ansible-core git ca-certificates
mkdir -p ~/.local/src ~/.local/share
git clone https://github.com/crlxs/rice.git ~/.local/src/rice
cd ~/.local/src/rice
ansible-playbook -i localhost, setup.yaml --ask-become-pass
```

Skip the clone for an existing checkout. The default installation uses HTTPS for new clones and does not restore credentials. For a full install **with SSH**, replace the last command with:

```sh
ansible-playbook -i localhost, setup.yaml --tags common,suckless,gitssh --ask-become-pass --ask-vault-pass
```

## Start

Log out and back in, then run `startx` from a local console. Without the Zsh environment use `startx "$HOME/.config/x11/xinitrc"`. The first Zsh and Neovim launches may download plugins.

[Detailed guide](docs/guide.md): desktop appearance, [keyboard shortcuts and clipboard bindings](docs/guide.md#shortcuts). For installation, SSH setup and reruns, follow this README instead of the guide's older instructions.

## Selective runs

Append `--tags NAME` to the default playbook command:

- `dotfiles`: check out [user configuration](https://github.com/crlxs/dotfiles) from a bare repository at `~/.local/share/dotfiles` with `$HOME` as its work tree.
- `fonts`: dotfiles plus fonts. This checks out **all** dotfiles, including X startup, wallpaper and fontconfig.
- `common`: dotfiles, fonts, shell tools, Zsh login shell and checksum-verified Neovim. Sets the user's Zsh directory via `/etc/zsh/zshenv` and disables their sudo home marker.
- `suckless`: dotfiles, fonts, X11, dwm, dmenu, st and slock. The first three forks build from `~/.local/src` into `~/.local` as your user. The pinned locker installs setuid root at `/usr/local/bin/slock`.
- `gitssh`: add `--ask-vault-pass`. Backs up replaced `~/.ssh/id_rsa` and `.pub` files and restores the vaulted identity. The key must already be authorized on GitHub and usable noninteractively. First contact uses GitHub's pinned Ed25519 host key. Existing trust is preserved.

`gitssh` verifies the staged key pair and GitHub account (`crlxs`) before replacing the default key. It checks SSH read access to all eligible repositories before switching fetch and push for rice, dotfiles and installed forks. Only matching HTTPS origins are converted; existing SSH origins, custom routes and multiple URLs are skipped. A failed Git read leaves remotes untouched but does not undo a verified key installation. No push is attempted. Rerun `gitssh` for forks added later. Check with `git remote -v` or `git --git-dir="$HOME/.local/share/dotfiles" remote -v`.

## Reruns and maintenance

Initial dotfile conflicts are moved to `~/.local/state/rice/backups/<timestamp>/`. Tracked edits and deletions are preserved. No legacy home migration or automatic pull: update existing clones manually. Keep user preferences in dotfiles and bindings/build defaults in the forks. Review local `config.h` before regenerating it from `config.def.h` and rebuilding. Edit packages and pinned versions in `vars/main.yaml`.

Offline checks (not a desktop installation):

```sh
ansible-playbook -i localhost, setup.yaml --syntax-check
ansible-playbook -i localhost, setup.yaml --list-tasks
python3 -m unittest discover -s tests -v
git diff --check
```

![Desktop](img/desktop.jpg)
