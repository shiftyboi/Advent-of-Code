import sys

with open(sys.argv[1]) as f:
    map = [list(line.strip()) for line in f] # Convert to 2d array in form map[row][column]

def part1(map):
    squares = 0
    # To prevent double counting I will check each square only from the top left corner downwards
    for row in range(len(map)):
        for col in range(len(map[row])):

            if map[row][col] == "#":
                # Potential start of square
                for offset in range(1,len(map[row])-col): # Don't recheck the current item so start at 1
                    if row+offset < len(map) and col+offset < len(map[row]):
                        if map[row][col+offset] == "#" and map[row+offset][col] == "#" and map[row+offset][col+offset] == "#":
                            squares += 1
                    else:
                        break # No more squares to be found

    return squares

print(part1(map))
