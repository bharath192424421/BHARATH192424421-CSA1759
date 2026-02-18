# Map Coloring Problem using CSP and Backtracking

# Step 1: Define the map regions and their neighbors
neighbors = {
    'WA': ['NT', 'SA'],
    'NT': ['WA', 'SA', 'Q'],
    'SA': ['WA', 'NT', 'Q', 'NSW', 'V'],
    'Q': ['NT', 'SA', 'NSW'],
    'NSW': ['SA', 'Q', 'V'],
    'V': ['SA', 'NSW'],
    'T': []  # Tasmania has no neighbors
}

# Step 2: Define possible colors
colors = ['Red', 'Green', 'Blue']

# Step 3: Backtracking function to assign colors
def is_valid(region, color, assignment):
    """Check if assigning 'color' to 'region' violates constraints"""
    for neighbor in neighbors[region]:
        if neighbor in assignment and assignment[neighbor] == color:
            return False
    return True

def map_coloring(assignment={}):
    """Recursive backtracking function"""
    # If all regions are assigned, return assignment
    if len(assignment) == len(neighbors):
        return assignment

    # Choose an unassigned region
    unassigned = [r for r in neighbors if r not in assignment]
    region = unassigned[0]

    # Try all colors for this region
    for color in colors:
        if is_valid(region, color, assignment):
            assignment[region] = color  # assign color
            result = map_coloring(assignment)
            if result:  # solution found
                return result
            assignment.pop(region)  # backtrack

    return None  # No valid assignment found

# Step 4: Solve the problem
solution = map_coloring()
print("Map Coloring Solution:")
print(solution)
 
