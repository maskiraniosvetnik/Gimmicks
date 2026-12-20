# museum of rants
Something bothering you? Type it in and the Museum of Human Suffering turns it into an exhibit, treated with the utmost academic respect.

## how to run?

```bash
python3 main.py
```

## HowTo

1. Type your grievance and press enter
2. The museum figures out how you feel (anger, tired, sad, frustrated or anxious)
3. It makes an exhibit out of it: name, wing, description, significance and a curator note
4. It asks `Save artifact? (y/n)`, type `y` to keep it
5. Type `gallery` to walk through the saved ones
6. `exit`, `quit` or `q` closes the archive

Example ↓

› my printer jammed again five minutes before the deadline

and your printer becomes a priceless artifact in some wing of the museum.

## hint
Saved exhibits go into `artifacts.json` in the folder you start it from, so start it from the same folder every time or your gallery looks empty.

Pro tip: every now and then an exhibit comes out wrong on purpose: glitched, redacted, backwards, repeating, and very rarely CLASSIFIED. Thats not a bug, the museum just has bad days too.

## known problems
- if `artifacts.json` gets broken the program crashes when you save or open the gallery
