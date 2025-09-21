def get_letter_grade(avg):
    """Return the letter grade for a given average score."""
    if avg >= 90:
        return "A"
    elif avg >= 80:
        return "B"
    elif avg >= 70:
        return "C"
    elif avg >= 60:
        return "D"
    else:
        return "F"

# Input
name = input("Enter the student's name: ")

# Ask for 5 grades (no loops)
g1 = float(input("Enter grade 1: "))
g2 = float(input("Enter grade 2: "))
g3 = float(input("Enter grade 3: "))
g4 = float(input("Enter grade 4: "))
g5 = float(input("Enter grade 5: "))

# Store grades in a list
grades = [g1, g2, g3, g4, g5]

# Calculate average
average = sum(grades) / len(grades)

# Get letter grade
letter = get_letter_grade(average)

# Output
print("\n" + name)
print("Average:", average)
print("Letter Grade:", letter)
