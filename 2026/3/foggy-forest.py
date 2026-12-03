import sys

with open(sys.argv[1]) as f:
    map = [list(line.strip()) for line in f] # Convert to 2d array in form map[row][column]

def part1(map):
    squares = 0
    col_width = len(map)
    row_width = len(map[0]) # Assuming all columns are the same width
    # To prevent double counting I will check each square only from the top left corner downwards
    for row in range(col_width):
        for col in range(row_width):

            if map[row][col] == "#":
                # Potential start of square
                for offset in range(1,row_width-col): # Don't recheck the current item so start at 1
                    if row+offset < col_width and col+offset < row_width:
                        if map[row][col+offset] == "#" and map[row+offset][col] == "#" and map[row+offset][col+offset] == "#":
                            squares += 1
                    else:
                        break # No more squares to be found

    return squares

print(part1(map))
