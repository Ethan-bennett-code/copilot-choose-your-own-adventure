"""A small command-line adventure in a mysterious forest."""


def choose(prompt, options):
    """Display numbered options and return the selected option number."""
    print(prompt)
    for number, option in enumerate(options, start=1):
        print(f"  {number}. {option}")

    while True:
        choice = input("> ").strip()
        if choice in {str(number) for number in range(1, len(options) + 1)}:
            return int(choice)
        print(f"Please enter a number from 1 to {len(options)}.")


def show_inventory(inventory):
    if inventory:
        print("Inventory: " + ", ".join(inventory))
    else:
        print("Inventory: empty")


def play_adventure():
    inventory = []

    print("\n" + "=" * 52)
    print("THE WHISPERING WOODS")
    print("=" * 52)
    print(
        "At dusk, you find a narrow trail leading into a mysterious forest. "
        "The trees murmur your name, and somewhere among them a bell rings."
    )

    first_choice = choose(
        "\nAt the forest edge, what do you do?",
        [
            "Follow a silver fox into the trees",
            "Search an old traveler's pack",
            "Pick a glowing blue mushroom",
        ],
    )
    starting_items = ["fox feather", "brass compass", "blue glowcap"]
    inventory.append(starting_items[first_choice - 1])
    print(f"\nYou tuck the {inventory[-1]} safely away.")
    show_inventory(inventory)

    clearing_choice = choose(
        "\nYou reach a clearing beneath a sky with no stars. Where next?",
        [
            "Explore a ranger's cabin",
            "Visit the moonwell",
            "Approach the heartwood gate",
        ],
    )

    if clearing_choice == 1:
        print(
            "\nInside the cabin, a lantern flickers to life as you enter. "
            "You take it before the door slams shut behind you."
        )
        inventory.append("lantern")
    elif clearing_choice == 2:
        if "blue glowcap" in inventory:
            print(
                "\nThe glowcap shines over the moonwell. Its reflection is "
                "a staircase leading beneath the forest, where a hidden "
                "kingdom welcomes you as its long-awaited guest."
            )
            print("\nSECRET ENDING: The Kingdom Below")
            show_inventory(inventory)
            return
        print(
            "\nThe moonwell is dry, but you find a silver key wedged between "
            "its stones."
        )
        inventory.append("silver key")

    show_inventory(inventory)

    if clearing_choice == 3:
        print(
            "\nThe heartwood gate towers above you. Its roots curl around "
            "your feet, and the forest waits to see what you will do."
        )

    ending_choice = choose(
        "\nHow will you face the heartwood gate?",
        [
            "Use what you have to open it",
            "Offer the forest a blue glowcap",
            "Turn back and follow the whispering trail",
        ],
    )

    if ending_choice == 1:
        if any(item in inventory for item in ("brass compass", "lantern", "silver key")):
            print(
                "\nThe compass points to a hidden latch, the lantern reveals "
                "the lock, and the key turns with a satisfying click. Beyond "
                "the gate, dawn spills across a safe road home."
            )
            print("\nWINNING ENDING: Dawn Beyond the Gate")
        else:
            print(
                "\nYou search for a way through, but the gate will not move. "
                "The roots close around the trail, and the forest keeps you "
                "until the last light fades."
            )
            print("\nLOSING ENDING: Lost Among the Roots")
    elif ending_choice == 2:
        if "blue glowcap" in inventory:
            print(
                "\nThe glowcap sinks into the earth. The gate opens onto a "
                "starlit staircase, and a hidden kingdom invites you inside."
            )
            print("\nSECRET ENDING: The Kingdom Below")
        else:
            print(
                "\nYou have no glowcap to offer. The forest takes your empty "
                "hands as an insult, and the path vanishes behind you."
            )
            print("\nLOSING ENDING: The Forest's Bargain")
    else:
        print(
            "\nYou follow the whispers into a thickening fog. By morning, "
            "even your footprints have disappeared."
        )
        print("\nLOSING ENDING: The Vanishing Trail")

    show_inventory(inventory)


def play_again():
    while True:
        answer = input("\nWould you like to play again? (y/n) ").strip().lower()
        if answer in {"y", "yes"}:
            return True
        if answer in {"n", "no"}:
            return False
        print("Please enter y or n.")


def main():
    while True:
        play_adventure()
        if not play_again():
            print("\nThanks for exploring the Whispering Woods!")
            break


if __name__ == "__main__":
    main()
