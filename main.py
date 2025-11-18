from rotate import rotate
from re_cube import re_cube
import json

with open("arr.json") as f:
    cube = json.load(f)
cube = [[0, 0, 0], [1, 3, 1], [2, 2, 0], [3, 7, 2], [4, 4, 0], [5, 1, 2], [6, 6, 0], [7, 5, 1]]
def get_status(cube):
    for i, piece in enumerate(cube):
        if piece[2] == 0 and piece[1] < 4:
            return i
    return 0

def parse_moves(moves_str):
    moves = moves_str.split()
    result = []
    for move in moves:
        base = move[0]
        modifier = move[1:] if len(move) > 1 else ''
        if modifier == '2':
            result.append(base)
            result.append(base)
        else:
            result.append(move)
    return result

def main():
    global cube
    if cube != [[0, 0, 0], [1, 1, 0], [2, 2, 0], [3, 3, 0], [4, 4, 0], [5, 5, 0], [6, 6, 0], [7, 7, 0]]:
        if cube != []:
            for i in range(3):
                status = 1
                print("Status:", status)
                x = rotate(cube, status)
                print(x)
                if x:
                    for move in parse_moves(x):
                        cube = re_cube(cube, move)
                    print(cube)
    else:
        print("Cube is in the solved state.")

main()
