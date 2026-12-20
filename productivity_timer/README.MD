# productivity timer

you said "just 5 minutes" 40 minutes ago. we both know it.
this is a timer that counts your work down and your breaks UP, and while you're on a break someone roasts you every minute. you pick who.

## how to run?

```bash
python3 productivity_timer.py
```
no pip install, no nothing. just python and your guilt.

## HowTo

1. pick who roasts you (the list is just whatever is in the `roasters` folder)
2. type how many minutes you are *planning* to work
3. ANY key during work = break starts, the roaster gets a word in
4. ANY key during break = back to work, the roaster gets another word in
5. every full minute of break you get a fresh roast, they get worse
6. `q` or Ctrl+C to run away. they will notice.

## roasters

- 4chan troll
- gordon ramsay (yes that one, he is not affiliated, he would hate this)
- absent father figure (he went to get milk, dont ask about him)
- angry coworker
- disappointed father figure
- not so motivational speaker
- surveilance agent (his name is not important, the chair's name is gerald)

## make your own

drop a `.json` file in `roasters/` and it shows up in the list. it needs these:

```json
{
    "break_roasts_by_minute": ["minute 1 roast", "minute 2 roast", "..."],
    "interrupt_roasts": ["said when you start a break"],
    "resume_roasts": ["said when you come back"],
    "finish_lines": ["said when you actually finish"],
    "quit_line": "said when you give up"
}
```
file name becomes the name in the menu, `not_so_motivational_speaker.json` -> Not So Motivational Speaker.

## known problems
- after the last minute roast (35 for most of them) it just keeps repeating the last one. if you're on a 35 minute break thats on you honestly
- if you toggle break/work super fast you lose a fraction of a second each time. i am not fixing this, stop pressing keys and work
