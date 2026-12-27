# Rollback for the legacy shell installer

This applies only to `install.sh`, `update.sh` and `scripts/harden-local.sh`, which need Linux, Bash 4+ and GNU tools. For `bootstrap.py`, follow [bootstrap and recovery](PORTABLE_BOOTSTRAP.md#rollback) instead.

## What a backup contains

With `--apply`, the scripts create a backup folder with mode `0700`. Each copy of an existing file has mode `0600`, and the manifest records:

- `backup_sha256` and `original_sha256`;
- `original_mode`, to reapply when restoring;
- `before_state` and `destination_sha256` for each copy.

Do not run the manifest as shell code or feed it to an unreviewed parser.

## Restore one file at a time

1. Stop the affected provider and check the exact destination and its manifest line.
2. Reject symlinks, non-regular files, ambiguous paths and hashes that do not match.
3. If `before_state=present`, verify `backup_sha256` and that the destination still matches `destination_sha256`. Restore to a temporary file, move it into place and apply `original_mode`. If the destination changed after installation, keep both versions and resolve the conflict by hand.
4. If `before_state=absent`, there is nothing to restore. Remove the file only if it is regular, is not a symlink and still matches `destination_sha256`; otherwise keep it for review.
5. Never delete folders recursively or remove extra files: the manifest does not prove who owns a folder.
6. Check permissions, hashes and provider discovery after each step.

Changes made by `scripts/harden-local.sh` to aliases and permissions need manual review before restoring. Do not delete `.bashrc`, credentials, settings, hooks or caches as a way to roll back.

If an original cannot be recovered or a hash does not match, stop and ask for human review.
