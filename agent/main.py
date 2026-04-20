import json

# Load Tree
with open(r"C:\Users\rupes\OneDrive\Desktop\Reflection_Agent\tree\reflection-tree.json") as f:
    tree = json.load(f)

nodes = tree["nodes"]
current = tree["start"]

# State tracking
state = {
    "locus": 0,
    "orientation": 0,
    "radius": 0
}

print("\n--- Daily Reflection Agent ---\n")

while current:

    node = nodes[current]

    # Reflection Node
    if node["type"] == "reflection":
        print("\n" + node["text"])
        current = node.get("next")

    # Bridge Node
    elif node["type"] == "bridge":
        print("\n" + node["text"])
        current = node.get("next")

    # Question Node
    elif node["type"] == "question":
        print("\n" + node["text"])

        options = node["options"]

        for i, opt in enumerate(options):
            print(f"{i+1}. {opt['text']}")

        while True:
            try:
                choice = int(input("Choose option: ")) - 1
                if 0 <= choice < len(options):
                    break
                else:
                    print("Invalid choice. Try again.")
            except:
                print("Enter number only.")

        selected = options[choice]["id"]

        current = node["next"][selected]

    # Decision Node
    elif node["type"] == "decision":

        for k, v in node["signal"].items():
            state[k] += v

        current = node["next"]


# Final Summary

print("\n--- Reflection Summary ---\n")

print(f"Locus Score: {state['locus']}")
print(f"Orientation Score: {state['orientation']}")
print(f"Radius Score: {state['radius']}")

print("\nInterpretation:")

# Locus Interpretation
if state["locus"] < 0:
    print("- You leaned toward external factors today.")
elif state["locus"] == 0:
    print("- You balanced external and internal control.")
else:
    print("- You demonstrated strong personal agency.")

# Orientation Interpretation
if state["orientation"] < 0:
    print("- Your focus leaned toward expectations.")
elif state["orientation"] == 0:
    print("- You balanced role and contribution.")
else:
    print("- You showed strong contribution mindset.")

# Radius Interpretation
if state["radius"] < 0:
    print("- Your concern stayed mostly personal.")
elif state["radius"] == 0:
    print("- You considered team-level impact.")
else:
    print("- You showed broad organizational concern.")

print("\nEnd of Reflection\n")