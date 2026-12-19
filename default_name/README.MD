# default_name
Tired of `Untitled`, `New Folder (3)` and `Screenshot from...` everywhere? This renames them into something with more personality.

## how to run?

```bash
python3 main.py --dry-run
```
see what it would do first, then for real:

```bash
python3 main.py
```

## HowTo

1. It looks in Desktop, Downloads, Documents and Pictures (only the top, not inside folders)
2. Finds files with boring default names: `Untitled...`, `New Folder`, `file`, `Document1`, `image`, `video`, `audio`, `Screenshot...`, `copy (2)`, `temp...`, `tmp...`
3. The more it finds the worse the names get, thats the chaos level (1 to 5)
4. Renames them and keeps the extension

## hint
There is no undo. Every rename is written to `~/.rename_gimmick_log.txt` (old name -> new name) so you can atleast find what was what.

Pro tip: run it with `--dry-run` first, it only prints and touches nothing.

## known problems
- folders called `New Folder` are skipped, only files get renamed
- on linux if a file with the new name is already there it gets overwritten without asking, so running it twice in the same folder can eat a file from the first run
