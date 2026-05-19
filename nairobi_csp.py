# Task 2(b): Nairobi Sub-counties Coloring CSP (simplified model)

from constraint import Problem

problem = Problem()

# Example simplified Nairobi sub-counties (you can expand later if needed)
subcounties = [
    "Westlands", "Dagoretti", "Langata",
    "Kibra", "Roysambu", "Kasarani"
]

colors = ["Red", "Green", "Blue"]

for area in subcounties:
    problem.addVariable(area, colors)

# Adjacency (simplified)
adjacent = [
    ("Westlands", "Dagoretti"),
    ("Westlands", "Kibra"),
    ("Dagoretti", "Langata"),
    ("Langata", "Kibra"),
    ("Roysambu", "Kasarani"),
    ("Kasarani", "Westlands")
]

for a, b in adjacent:
    problem.addConstraint(lambda x, y: x != y, (a, b))

solutions = problem.getSolutions()

print("Number of solutions:", len(solutions))
print("Sample solution:", solutions[0])