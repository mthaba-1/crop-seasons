# What I Learned in crop-seasons

## Terminal (Termux) — Day 1
 * ~: Shorthand for the home directory.
 * pwd: Print current working directory.
 * ls: List contents; use wildcards to filter (e.g., ls *crop*).
 * cd: Change directory (cd → home, cd .. → parent directory).
 * cp <src> <dst>: Copy files (can rename during copy).
 * mv <src> <dst>: Move or rename files.
 * mkdir -p: Create directories, including missing parents; safe if it already exists.
 * termux-setup-storage: Grant Termux access to phone storage.
---
# Gotchas & Errors
 * Spaces matter: data/ x is not data/x.
 * No such file or directory: Wrong name, typo, or wrong path.
 * I looked for the CSV in Downloads, but I had saved it to ~/storage/shared myself.
 * I ran mv from inside data while the file was in the parent folder, so it was not found. Every path is relative to where you stand.
---
# Principles & Editor
 * Separate code from data: Keep season.py at the root and datasets in data/.
 * Nano shortcuts: Ctrl+O then Enter to save; Ctrl+X to exit.
