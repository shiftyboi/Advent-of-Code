import sys
from collections import defaultdict

with open(sys.argv[1]) as f:
    waypoints = f.read().strip()

ORDER = ["r","o","y","g","b","v"] # This is hardcoded, for a generalised solution the order could be accepted as an argument

def jumps_to(current, waypoint):
    distance = ORDER.index(waypoint) - ORDER.index(current)
    if distance <= 0:
        distance += len(ORDER)
    return distance

def best_order(current): # This is horrid frankly
    best_order = sorted(ORDER, key=lambda x: ORDER.index(current) - ORDER.index(x))
    while best_order[0] != current:
        best_order.append(best_order.pop(0)) # Yeah sure that works i guess

    return best_order

def part1(waypoints):
    current = ORDER[0]
    total = 0
    for char in waypoints:
        total += jumps_to(current, char)
        current = char

    return total

def part2(waypoints):
    # Count up the number of each waypoint
    waypoint_sums = defaultdict(int)
    for char in waypoints:
        waypoint_sums[char] += 1

    current = ORDER[0]
    total = 0
    while not all(value[1] == 0 for value in waypoint_sums.items()): # While there are still items in the dict to use
        use_order = best_order(current)
        for char in use_order:
            if waypoint_sums[char] != 0:
                waypoint_sums[char] -= 1
                total += jumps_to(current, char)
                current = char
                break
    return total

print(part1(waypoints))
print(part2(waypoints))
