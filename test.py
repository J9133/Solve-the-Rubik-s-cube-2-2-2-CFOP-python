import tkinter as tk

COLOR_MAP = {'W':'white','Y':'yellow','G':'green','B':'blue','R':'red','O':'orange'}

cube_faces = {
    'U': ['O','O','O','O'],
    'F': ['W','W','W','W'],
    'R': ['B','B','B','B'],
    'B': ['Y','Y','Y','Y'],
    'L': ['G','G','G','G'],
    'D': ['R','R','R','R']
}
arr = [
    [0,0,0],
    [1,1,0],
    [2,2,0],
    [3,3,0],
    [4,4,0],
    [5,5,0],
    [6,6,0],
    [7,7,0]
]

cube_parts = {
    "0": ['W','G','O'],
    "1": ['W','O','B'],
    "2": ['W','R','G'],
    "3": ['W','B','R'],
    "4": ['Y','O','G'],
    "5": ['Y','B','O'],
    "6": ['Y','G','R'],
    "7": ['Y','R','B']
}

cube_faces = {'F':[None]*4,'L':[None]*4,'D':[None]*4,'R':[None]*4,'U':[None]*4,'B':[None]*4}

face_positions = {
    0:('F',0),1:('F',1),2:('F',2),3:('F',3),
    4:('L',0),5:('L',1),6:('L',2),7:('L',3),
    8:('R',0),9:('R',1),10:('R',2),11:('R',3),
    12:('B',0),13:('B',1),14:('B',2),15:('B',3),
    16:('U',0),17:('U',1),18:('U',2),19:('U',3),
    20:('D',0),21:('D',1),22:('D',2),23:('D',3)
}

for pid, place, rot in arr:
    colors = cube_parts[str(pid)]
    colors = colors[rot:] + colors[:rot]
    face, idx = face_positions[place]
    cube_faces[face][idx] = colors[0]

print("cube_faces = {")
for f in ['F','L','D','R','U','B']:
    print(f"    '{f}': {cube_faces[f]},")
print("}")


for item in arr:
    piece_id, place_id, rotation = item
    piece_colors = cube_parts[str(piece_id)]
    rotated = piece_colors[rotation:] + piece_colors[:rotation]
    face, idx = face_positions[place_id]
    cube_faces[face][idx] = rotated[0]
print("cube_faces = {")
for face, colors in cube_faces.items():
    print(f"    '{face}': {colors},")
print("}")


root = tk.Tk()
root.title("Cube 2x2 Flat View")
size = 50

positions = {
    'U': (1,0),
    'L': (0,1),
    'F': (1,1),
    'R': (2,1),
    'B': (3,1),
    'D': (1,2)
}

[[0, 0, 0], [1, 1, 0], [2, 6, 0], [3, 2, 1], [4, 5, 2], [5, 3, 1], [6, 7, 1], [7, 4, 1]]

for face, (fx, fy) in positions.items():
    for i in range(2):
        for j in range(2):
            idx = i*2 + j
            color = COLOR_MAP[cube_faces[face][idx]]
            b = tk.Label(root, bg=color, relief="raised", borderwidth=1)
            b.place(x=(fx*2+j)*size, y=(fy*2+i)*size, width=size, height=size)
    label = tk.Label(root, text=face, font=("Arial",12))
    label.place(x=(fx*2)*size, y=(fy*2-0.5)*size)

root.geometry("500x400")
root.mainloop()
