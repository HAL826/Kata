
# PART 1

# - One million lights in a 1000x1000 grid.
# - Lights in your grid are numbered from 0 to 999 in each direction; the lights at each corner are at 0,0, 0,999, 999,999, and 999,0.
# - The instructions include whether to turn on, turn off, or toggle various inclusive ranges given as coordinate pairs.
# - Each coordinate pair represents opposite corners of a rectangle, inclusive; 
#   a coordinate pair like 0,0 through 2,2 therefore refers to 9 lights in a 3x3 square. 
# - The lights all start turned off.
# - Follow the instructions to determine how many lights are on.

def lights(instructions):
    grid = [[False]*1000 for _ in range(1000)]

    for inst in instructions:
        op, (x1, y1), (x2, y2) = inst
        for x in range(x1, x2+1):
            for y in range(y1, y2+1):
                if op == "turn on":
                    grid[x][y] = True
                elif op == "turn off":
                    grid[x][y] = False
                elif op == "toggle":
                    grid[x][y] = not grid[x][y]
    
    return sum(1 for x in range(1000) for y in range(1000) if grid[x][y])

instructions = [
    ("turn on", (887, 9), (959, 629)),
    ("turn on", (454, 398), (844, 448)),
    ("turn off", (539, 243), (559, 965)),
    ("turn off", (370, 819), (676, 868)),
    ("turn off", (145, 40), (370, 997)),
    ("turn off", (301, 3), (808, 453)),
    ("turn on", (351, 678), (951, 908)),
    ("toggle", (720, 196), (897, 994)),
    ("toggle", (831, 394), (904, 860))
]

result = lights(instructions)
print(f"After the instructions, {result} lights are lit")



# PART 2

# - Each light can have a brightness of zero or more.
# - The lights all start at zero.
# - The phrase turn on actually means that you should increase the brightness of those lights by 1.
# - The phrase turn off actually means that you should decrease the brightness of those lights by 1, to a minimum of zero.
# - The phrase toggle actually means that you should increase the brightness of those lights by 2.
# - Determine the total brightness.

def brightness(instructions):
    grid = [[0]*1000 for _ in range(1000)]

    for inst in instructions:
        op, (x1, y1), (x2, y2) = inst
        for x in range(x1, x2+1):
            for y in range(y1, y2+1):
                if op == "turn on":
                    grid[x][y] += 1
                elif op == "turn off":
                    grid[x][y] = max(0, grid[x][y] - 1)
                elif op == "toggle":
                    grid[x][y] += 2

    return sum(grid[x][y] for x in range(1000) for y in range(1000))

result = brightness(instructions)
print(f"The total brightness is {result}")