# Folder Diff Report

Check a backup or copy without modifying either directory. Requires Python 3.8 or later; no additional packages.

```sh
python folder_diff.py ./original ./backup
```

The report lists files missing from the copy, extra files, and files with different byte counts. The last line summarizes file counts on both sides and the number of differences. Same-size files are not compared byte by byte. It skips symlinks, Windows reparse points, special files, and empty directories. Output uses relative names; review them before sharing.

Exit codes: 0 means no reported differences, 1 means differences, and 2 means the comparison could not complete or the arguments were invalid.
