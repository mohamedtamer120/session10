treasure = {
    "clues": ["beach", "cave", "waterfall"],
    "locations": {
        "beach": {
            "items": ["compass", "shovel"],
            "hint": "dig here"
        },
        "cave": {
            "items": ["lantern", "gold coin"],
            "hint": "look behind rocks"
        }
    },
    "crew": ["First Mate", "Navigator"]
}
treasure["crew"].append("Cook")
treasure["locations"]["volcano"] = {
    "items": ["diamond", "lava boots"],
    "hint": "wear protection"
}
treasure["clues"].append("volcano")
treasure["crew"].remove("Navigator")
print("=== Pirate Treasure Dictionary Challenge ===")
for location, data in treasure["locations"].items():
    if "gold coin" in data["items"]:
        print(f"Treasure! In {location}")
for location, data in treasure["locations"].items():
    print(f"{location} : {', '.join(data['items'])}")
print("\n")
sentence = "The sky is blue"
flipped = ' '.join(word[::-1] for word in sentence.split())
print("=== Word Flipper Mission ===")
print(flipped)
print("\n")
def is_balanced(s):
    stack = []
    pairs = {')': '(', '}': '{', ']': '['}
    for char in s:
        if char in "({[":
            stack.append(char)
        elif char in ")}]":
            if not stack or stack[-1] != pairs[char]:
                return False
            stack.pop()
    return not stack
print("=== Bracket Balance Mission ===")
print(is_balanced("{{()}}"))   # True
print(is_balanced("(()[])"))   # True
print(is_balanced("(()]"))     # False
print(is_balanced("{{())}}"))  # False
print("\n")
people = [
    ("Alex", "VIP"),
    ("Bob", "Regular"),
    ("Sarah", "Regular"),
    ("Maria", "VIP"),
    ("Mike", "Regular")
]
vips = [name for name, status in people if status == "VIP"]
regulars = [name for name, status in people if status == "Regular"]
order = vips + regulars
print("=== Help Desk Hero Mission ===")
print(order)
print("\n")
signups = [
    ("Liam", "Science"),
    ("Emma", "Art"),
    ("Olivia", "Science"),
    ("Liam", "Art"),       
    ("Noah", "Art"),
    ("Emma", "Science") ]
science_club = set()
art_club = set()
signed_up = set()
for name, club in signups:
    if name not in signed_up:
        signed_up.add(name)
        if club == "Science":
            science_club.add(name)
        else:
            art_club.add(name)
print("School Club Signup Mission")
print("Science Club:", science_club)
print("Art Club:", art_club)