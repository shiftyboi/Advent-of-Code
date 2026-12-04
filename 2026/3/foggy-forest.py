import sys

with open(sys.argv[1]) as f:
    map = [list(line.strip()) for line in f] # Convert to 2d array in form map[y][x]

def part1(map):
    squares = 0
    col_width = len(map)
    row_width = len(map[0]) # Assuming all columns are the same width
    # To prevent double counting I will check each square only from the top left second downwards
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

def part2(map):
    squares = 0
    trees = set()
    for row in range(len(map)):
        for col in range(len(map[row])):
            if map[row][col] == "#":
                trees.add((row,col))

    for first in trees:

        for second in trees:
            if first != second: # Mustn't be the same first
                if first[0] >= second[0] or first[1] > second[1]: continue # Only count squares via the down-right second to stop overcounting

                offset = second[0] - first[0], second[1] - first[1]

                offsetT = offset[1], -offset[0]

                third = second[0] + offsetT[0], second[1] + offsetT[1]

                fourth = first[0] + offsetT[0], first[1] + offsetT[1]

                if third in trees and fourth in trees:
                    squares += 1

    return squares

print(part1(map))
print(part2(map))

# I completed this problem about an hour before midnight
#
# Big shoutout to @acquitelol for telling me I was processing the data stupidly
# and to not do it like that
#
# Dear whoever wrote this problem, Sleep with one eye open.
