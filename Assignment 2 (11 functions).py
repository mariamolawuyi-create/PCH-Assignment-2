# Starting List
cars = ["Tesla", "Toyota", "Mini"]
print(f"Starting list: {cars}")

# --- 1. ADDING ELEMENTS ---

# 1. append(): Adds an item to the very end of the list
cars.append("Hyundai")
print(f"1. After append(): {cars}")

# 2. insert(): Adds an item at a specific index (index, value)
cars.insert(1, "Gac")
print(f"2. After insert(): {cars}")

# 3. extend(): Appends all items from another list to the end
more_cars = ["Kia", "Honda"]
cars.extend(more_cars)
print(f"3. After extend(): {cars}")


# --- 2. REMOVING ELEMENTS ---

# 4. remove(): Removes the first item that matches the value
cars.remove("Tesla")
print(f"4. After remove(): {cars}")

# 5. pop(): Removes and returns the item at a specific index (defaults to the last item)
popped_car = cars.pop(0)  # CHANGED TO 0: Removes "Gac" so "Mini" stays in the list!
print(f"5. After pop(): {cars} (Removed: {popped_car})")


# --- 3. SEARCHING & UTILITY ---

# 6. index(): Returns the position (index) of the first matching item
mini_index = cars.index("Mini")
print(f"6. The index of 'Mini' is: {mini_index}")

# 7. count(): Counts how many times an item appears in the list
cars.append("Toyota")  
toyota_count = cars.count("Toyota")
print(f"7. 'Toyota' appears in the list {toyota_count} times")  # FIXED: Changed 'Apple' to 'Toyota'


# --- 4. SORTING & REVERSING ---

# 8. reverse(): Reverses the order of the list in place
cars.reverse()
print(f"8. After reverse(): {cars}")

# 9. sort(): Sorts the list alphabetically (or numerically for numbers) in place
cars.sort()
print(f"9. After sort(): {cars}")


# --- 5. COPYING & CLEARING ---

# 10. copy(): Creates a brand new, identical copy of the list
cars_backup = cars.copy()
print(f"10. Backed up list copy: {cars_backup}")

# 11. clear(): Empties the entire list
cars.clear()
print(f"11. After clear(): {cars}")