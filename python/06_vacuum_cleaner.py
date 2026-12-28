# 6. Vacuum Cleaner problem (simple reflex agent, two rooms A and B)


def vacuum_cleaner(rooms, location):
    cost = 0
    print("Initial state:", rooms, "| Vacuum in room", location)
    for step in range(2):
        if rooms[location] == "Dirty":
            print(f"Room {location} is Dirty -> Suck")
            rooms[location] = "Clean"
            cost += 1
        else:
            print(f"Room {location} is already Clean")
        if step == 0:
            other = "B" if location == "A" else "A"
            print(f"Move from {location} to {other}")
            location = other
            cost += 1
    print("Final state:", rooms)
    print("Total cost:", cost)


vacuum_cleaner({"A": "Dirty", "B": "Dirty"}, "A")
