#!/usr/bin/env python3
import json
import os
import sys

SAVE_FILE = os.path.join(os.path.dirname(os.path.realpath(__file__)), "tamagotchi_save.json")

class Tamagotchi:
    def __init__(self, name):
        self.name = name
        self.hunger = 30   # 0 is full, 100 is starving
        self.boredom = 30  # 0 is entertained, 100 is bored to death
        self.energy = 70   # 100 is bursting with energy, 0 is exhausted
        self.alive = True

    def check_status(self):
        """Updates the pet's life status based on stats."""
        if self.hunger >= 100:
            print(f"\n💀 Oh no! {self.name} starved to death.")
            self.alive = False
        elif self.boredom >= 100:
            print(f"\n💀 Oh no! {self.name} died of utter boredom.")
            self.alive = False
        elif self.energy <= 0:
            print(f"\n💀 Oh no! {self.name} fainted from exhaustion and never woke up.")
            self.alive = False

    def pass_time(self):
        """Simulates time passing after an action."""
        self.hunger = min(100, self.hunger + 10)
        self.boredom = min(100, self.boredom + 10)
        self.energy = max(0, self.energy - 5)
        self.check_status()

    def feed(self):
        print(f"\n🍏 You fed {self.name}!")
        self.hunger = max(0, self.hunger - 30)
        self.energy = min(100, self.energy + 5)
        self.pass_time()

    def play(self):
        # Playing costs 15 energy and the turn costs 5 more, so 20 or less would be fatal.
        if self.energy <= 20:
            print(f"\n😴 {self.name} is too tired to play right now!")
            return
        print(f"\n🥎 You played fetch with {self.name}!")
        self.boredom = max(0, self.boredom - 30)
        self.energy = max(0, self.energy - 15)
        self.pass_time()

    def sleep(self):
        # Sleeping adds 15 hunger; at 85 or more the pet would starve in its sleep.
        if self.hunger >= 85:
            print(f"\n🍽️ {self.name} is too hungry to fall asleep. Feed it first!")
            return
        print(f"\n💤 {self.name} took a nice long nap.")
        self.energy = min(100, self.energy + 40)
        self.hunger = min(100, self.hunger + 15)  # Wakes up hungry
        self.boredom = min(100, self.boredom + 5)  # A long nap is a little dull too
        self.check_status() # Sleep counts as its own time progression

    # --- Save / Load Mechanics ---
    def to_dict(self):
        return {
            "name": self.name,
            "hunger": self.hunger,
            "boredom": self.boredom,
            "energy": self.energy,
            "alive": self.alive
        }

    @classmethod
    def from_dict(cls, data):
        pet = cls(data["name"])
        pet.hunger = data["hunger"]
        pet.boredom = data["boredom"]
        pet.energy = data["energy"]
        pet.alive = data["alive"]
        return pet


def save_game(pet):
    with open(SAVE_FILE, "w") as f:
        json.dump(pet.to_dict(), f)


def load_game():
    if os.path.exists(SAVE_FILE):
        try:
            with open(SAVE_FILE, "r") as f:
                data = json.load(f)
                if data.get("alive", True):
                    return Tamagotchi.from_dict(data)
                else:
                    print("🪦 Found a previous save, but the pet had passed away. Starting fresh!")
                    os.remove(SAVE_FILE)
        except Exception:
            print("⚠️ Save file corrupted. Starting a new game.")
    return None


def main():
    print("👾 WELCOME TO TERMINAL TAMAGOTCHI 👾")
    print("-------------------------------------")

    pet = load_game()

    if pet is None:
        name = input("Give your new pet a name: ").strip()
        if not name:
            name = "Bob"
        pet = Tamagotchi(name)
        print(f"\n✨ {pet.name} is born!")
        save_game(pet)
    else:
        print(f"\n💾 Welcome back! Loading {pet.name}'s save file...")

    while pet.alive:
        print("\n==============================")
        print(f"🐾 PET: {pet.name}")
        print(f"🍖 Hunger:  [{'🔴' * (pet.hunger // 10)}{'⚪' * (10 - pet.hunger // 10)}] ({pet.hunger}/100)")
        print(f"⚽ Boredom: [{'🔴' * (pet.boredom // 10)}{'⚪' * (10 - pet.boredom // 10)}] ({pet.boredom}/100)")
        print(f"⚡ Energy:  [{'🟢' * (pet.energy // 10)}{'⚪' * (10 - pet.energy // 10)}] ({pet.energy}/100)")
        print("==============================")
        print("What do you want to do?")
        print("1. Feed")
        print("2. Play")
        print("3. Sleep")
        print("4. Quit")

        choice = input("Choose (1-4): ").strip()

        if choice == "1":
            pet.feed()
        elif choice == "2":
            pet.play()
        elif choice == "3":
            pet.sleep()
        elif choice == "4":
            save_game(pet)
            print(f"\n💾 Game saved. Goodbye from {pet.name}!")
            sys.exit()
        else:
            print("\n❌ Invalid choice. Try again.")
            continue

        # Auto-save after every action turn
        if pet.alive:
            save_game(pet)
        else:
            # If the pet died during the turn, delete the save file so they don't loop-die
            if os.path.exists(SAVE_FILE):
                os.remove(SAVE_FILE)

if __name__ == "__main__":
    main()
