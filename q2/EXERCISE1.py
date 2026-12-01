# This prints a heading with the words “Science Club Supply Organizer”
print("Science Club Supply Organizer")

# This creates a list named supplies with “Glue", "Scissors", and "Paper" in it
supplies = ["Glue", "Scissors", "Paper"]

# This creates a heading with the words “Original Supplies:”
print("Original Supplies:")
# This prints the list supplies
print(supplies)

# This adds "Tape" to the list using append().
supplies.append("Tape")
# This creates a heading with the words "After Adding Tape:”
print("After Adding Tape:")
# This prints the updated list, supplies (after adding tape at the end of the list).
print(supplies)

# 4. Use insert() to add "Markers" at index 1
supplies.insert(1, "Markers")
print("After Inserting Markers:")
print(supplies)

# 5. This uses remove() to remove "Glue"
supplies.remove("Glue")
print("After Removing Glue:")
print(supplies)

# This displys the updated list and total count using len()
print(f"Total Supplies: {len(supplies)}")

