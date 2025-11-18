import tkinter as tk
import json
from main import main
json.dump([], open("arr.json", "w"), indent=4)

COLORS = ['W', 'Y', 'G', 'B', 'R', 'O']
COLOR_MAP = {'W':'white','Y':'yellow','G':'green','B':'blue','R':'red','O':'orange'}

cube_faces = {
    'F': ['W','W','W','W'],
    'L': ['G','G','G','G'],
    'D': ['R','R','R','R'],
    'R': ['B','B','B','B'],
    'U': ['O','O','O','O'],
    'B': ['Y','Y','Y','Y']
}

cube_parts={
    "0": ['W','G','O'],
    "1": ['W','O','B'],
    "2": ['W','R','G'],
    "3": ['W','B','R'],
    "4": ['Y','O','G'],
    "5": ['Y','B','O'],
    "6": ['Y','G','R'],
    "7": ['Y','R','B']
}

cube_parts2={
    "0": ['W','G','O'],
    "1": ['W','O','B'],
    "2": ['W','R','G'],
    "3": ['W','B','R'],
    "4": ['Y','O','G'],
    "5": ['Y','B','O'],
    "6": ['Y','G','R'],
    "7": ['Y','R','B']
}

buttons = {}

def change_color(face, idx, direction=1):
    current = cube_faces[face][idx]
    i = COLORS.index(current)
    new_index = (i + direction) % len(COLORS)
    cube_faces[face][idx] = COLORS[new_index]
    buttons[(face, idx)].config(bg=COLOR_MAP[COLORS[new_index]])

def show_state():
    state = [cube_faces['U'], cube_faces['F'], cube_faces['R'],
             cube_faces['B'], cube_faces['L'], cube_faces['D']]
    cube_parts2["0"] = [state[1][0], state[4][1], state[0][2]]
    cube_parts2["1"] = [state[1][1], state[0][3], state[2][0]]
    cube_parts2["2"] = [state[1][2], state[5][0], state[4][3]]
    cube_parts2["3"] = [state[1][3], state[2][2], state[5][1]]
    cube_parts2["4"] = [state[3][1], state[0][0], state[4][0]]
    cube_parts2["5"] = [state[3][0], state[2][1], state[0][1]]
    cube_parts2["6"] = [state[3][3], state[4][2], state[5][2]]
    cube_parts2["7"] = [state[3][2], state[5][3], state[2][3]]
    fin = get_arr(get_rotate(cube_parts2), plase(cube_parts2))
    json.dump(fin, open("arr.json", "w"), indent=4)
    print(fin)
    r = []
    r = json.load(open("arr.json"))
    if r != []:
        #main()
        r = []
        json.dump([], open("arr.json", "w"), indent=4)
root = tk.Tk()
root.title("Cube 2x2 Map")

face_order = ['U','L','F','R','B','D']
row_offset = {'U':0,'L':2,'F':2,'R':2,'B':2,'D':4}
col_offset = {'U':2,'L':0,'F':2,'R':4,'B':6,'D':2}

for face in face_order:
    ro = row_offset[face]
    co = col_offset[face]
    for i in range(2):
        for j in range(2):
            idx = i*2 + j
            b = tk.Button(root, width=4, height=2, bg=COLOR_MAP[cube_faces[face][idx]])
            b.grid(row=ro+i, column=co+j, padx=2, pady=2)
            def make_bind(f, idx, dir):
                return lambda e: change_color(f, idx, dir)

            b.bind("<Button-1>", make_bind(face, idx, 1))
            b.bind("<Button-3>", make_bind(face, idx, -1))

            buttons[(face,idx)] = b

tk.Button(root, text="عرض الحالة", command=show_state).grid(row=6,column=0,columnspan=2,pady=5)

def plase(new_positions):
    place_to_piece = {}
    for place, colors in new_positions.items():
        found = False
        for pid, orig_colors in cube_parts.items():
            if set(colors) == set(orig_colors):
                place_to_piece[place] = pid
                found = True
                break
        if not found:
            place_to_piece[place] = None
    return place_to_piece 

def get_rotate(new):
    rotat = []
    for i in sorted(new.keys(), key=int):
        colors = new[i]
        if 'W' in colors:
            rotat.append(colors.index('W'))
        elif 'Y' in colors:
            rotat.append(colors.index('Y'))
    return rotat


def get_arr(lst, d):
    result = []
    for i, key in enumerate(sorted(d.keys(), key=int)):
        result.append([int(key), int(d[key]), int(lst[i])])
    return result

root.mainloop()
