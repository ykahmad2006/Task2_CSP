# Task 2 (a): Australia Map Coloring CSP

from constraint import Problem

problem = Problem()

regions = ["WA", "NT", "SA", "QLD", "NSW"]

colors = ["Red", "Green", "Blue"]

for region in regions:
    problem.addVariable(region, colors)

adjacent = [
    ("WA", "NT"),
    ("WA", "SA"),
    ("NT", "SA"),
    ("NT", "QLD"),
    ("SA", "QLD"),
    ("SA", "NSW"),
    ("QLD", "NSW")
]

for r1, r2 in adjacent:
    problem.addConstraint(lambda a, b: a != b, (r1, r2))

solutions = problem.getSolutions()

print("Number of solutions:", len(solutions))
print("Sample solution:", solutions[0])