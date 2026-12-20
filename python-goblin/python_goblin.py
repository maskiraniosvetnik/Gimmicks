import sys
import os
import subprocess
import random

moods = [
    "aggressively microwaving a fork",
    "debugging with a Ouija board",
    "legally becoming a semicolon",
    "teaching a toaster tax fraud",
    "summoning spaghetti from /dev/null",
    "fighting a refrigerator for custody of the ice cubes",
    "installing Windows on a potato",
    "selling extended warranties to raccoons",
    "convincing a duck that it is a database",
    "downloading more RAM from a suspicious wizard",
    "translating dolphin screams into Java",
    "replacing all variable names with ancient curses",
    "attempting to divide by cucumber",
    "forking the universe into production",
    "merging a pull request directly into reality",
    "optimizing a shopping cart with dark magic",
    "teaching Linux to experience fear",
    "inventing new error messages out of spite",
    "rewriting physics in Python",
    "running sudo on the moon",
    "feeding stack traces to wild goats",
    "accidentally creating sentient CSS",
    "benchmarking different brands of screaming",
    "deleting System32 emotionally",
    "training pigeons to perform code reviews",
    "arguing with a smart fridge about philosophy",
    "opening 17 tabs of existential dread",
    "using machine learning to predict toast",
    "installing antivirus on a ghost",
    "reverse-engineering a cursed sandwich",
    "compiling thoughts into executable regret",
    "teaching a rock to use Git",
    "performing surgery on a JPEG",
    "encrypting soup",
    "porting Minecraft to a calculator powered by bees",
    "creating infinite ducks with recursion",
    "simulating taxes in Doom",
    "asking ChatGPT where the bodies are buried",
    "replacing every if statement with pure faith",
    "rendering a black hole in Microsoft Paint",
    "connecting a neural network to a Magic 8-Ball",
    "benchmarking goblins per second",
    "converting caffeine directly into source code",
    "hosting a LAN party in the afterlife",
    "patching reality without a maintenance window",
]

# stderr, so the goblin never ends up in piped output
print(f"Python is currently {random.choice(moods)}.", file=sys.stderr, flush=True)

# sys.executable is whatever Python started the goblin (works in venvs too)
python = sys.executable
if os.name == "nt":
    # execv on Windows doesn't really replace the process, so run it and pass the exit code on
    sys.exit(subprocess.call([python, *sys.argv[1:]]))
os.execv(python, [python, *sys.argv[1:]])
