# python goblin

python is never just running your code. it is always up to something. now you get to know what.

## how to run?

```bash
python3 python_goblin.py yourscript.py
```
or make it permanent and suffer every time (put it in your `.bashrc`):

```bash
alias python='python3 ~/Downloads/Gimmicks/python-goblin/python_goblin.py'
```

## HowTo

1. you run python like you always do
2. the goblin tells you what python is currently doing instead of your work
3. then it steps aside and the real python runs your thing like nothing happened. same arguments, same exit code, same errors you wrote yourself

Example ↓

```
$ python hello.py
Python is currently teaching a rock to use Git.
hello world
```

## hint
the goblin talks on stderr, so piping still works. `python script.py | jq` gets only your output, the goblin stays in the terminal where he belongs.

Pro tip: it uses whatever python started it, so inside a venv it runs the venv python. the goblin respects your venv.

## known problems
- 45 moods. run python enough and you'll see repeats. the goblin is creative, not infinite
- only the alias gets the goblin, IDEs and scripts that call `python3` directly skip
