import random

height = 60
width = 60

def generateMap():
    map = []
    for y in range(height):
        map.append([])
        for x in range(width):
            map[y].append(' ')       
    return map

def generateRoom(map):
    x = random.randint(1, width - 2)
    y = random.randint(1, height - 2)
    w = random.randint(1, width - x - 1)
    h = random.randint(1, height - y - 1)

    for i in range(y, y + h):
        for j in range(x, x + w):
            map[i][j] = random.choice(['#', '.'])

print(generateMap())