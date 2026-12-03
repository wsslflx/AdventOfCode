with open("input03.txt") as f:
    grid = [list(line.rstrip("\n")) for line in f if line.strip()]

def count_squares(grid):
    squares = 0
    for i in range(len(grid)-1):
        for j in range(len(grid[0])-1):
            if grid[i][j] == "#":
                for z in range(j+1,len(grid[0])):
                    if grid[i][z] == "#" and (i + abs(z - j)) < len(grid) and grid[i + abs(z - j)][j] == "#" and grid[i + abs(z - j)][z] == "#":
                        squares += 1
    return squares

def count_rotated_squares(grid):
    squares = 0
    for i in range(len(grid)-1):
        for j in range(len(grid[0])-1):
            if grid[i][j] == "#":
                for z in range(j+1,len(grid[0])):
                    for y in range(i,len(grid)):
                        if grid[y][z]=="#":
                            y_dis=abs(y-i)
                            x_dis=abs(z-j)
                            if (i+x_dis) < len(grid) and 0 <= (j-y_dis) < len(grid[0]) and y+x_dis<len(grid[0]) and 0 <= z-y_dis<len(grid):
                                if grid[i+x_dis][j-y_dis]=="#" and grid[y+x_dis][z-y_dis]=="#":
                                    squares += 1
    return squares




with open("test_grid") as f:
    test_grid = [list(line.rstrip("\n")) for line in f if line.strip()]

print(count_rotated_squares(grid))