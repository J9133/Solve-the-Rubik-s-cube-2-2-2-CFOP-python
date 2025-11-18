import tkinter as tk

COLOR_MAP = {'W':'white','Y':'yellow','G':'green','B':'blue','R':'red','O':'orange'}

cube_arr = [[0, 0, 2], [1, 1, 0], [2, 6, 1], [3, 2, 1], [4, 5, 1], [5, 3, 1], [6, 7, 0], [7, 4, 0]]

[[0, 0, 2], [1, 1, 0], [2, 6, 1], [3, 2, 1], [4, 5, 1], [5, 3, 1], [6, 7, 0], [7, 4, 0]]
[[0, 0, 0], [1, 1, 0], [2, 6, 0], [3, 2, 1], [4, 5, 2], [5, 3, 1], [6, 7, 1], [7, 4, 1]]

cube_parts={
    0:['W','G','O'],
    1:['W','O','B'],
    2:['W','R','G'],
    3:['W','B','R'],
    4:['Y','O','G'],
    5:['Y','B','O'],
    6:['Y','G','R'],
    7:['Y','R','B']
}


cube_parts2={
}

cube_faces = {
    'U': ['O','O','O','O'],
    'F': ['W','W','W','W'],
    'R': ['B','B','B','B'],
    'B': ['Y','Y','Y','Y'],
    'L': ['G','G','G','G'],
    'D': ['R','R','R','R']
}

for i in range(len(cube_arr)):
    cube_item = cube_arr[i]
    item_rotate = cube_item[2]
    item = cube_parts[cube_item[1]]
    value = []
    if item_rotate == 0:
        value = item
    elif item_rotate == 1:
        value = [item[2], item[0], item[1]]
    elif item_rotate == 2:
        value = [item[1], item[2], item[0]]
    cube_parts2[i] = value


cube_faces['U'] = [cube_parts2[1][1], cube_parts2[0][2], cube_parts2[5][2], cube_parts2[4][1]]
cube_faces['F'] = [cube_parts2[0][0], cube_parts2[1][0], cube_parts2[2][0], cube_parts2[3][0]]
cube_faces['R'] = [cube_parts2[1][2], cube_parts2[5][1], cube_parts2[3][1], cube_parts2[7][2]]
cube_faces['B'] = [cube_parts2[5][0], cube_parts2[4][0], cube_parts2[7][0], cube_parts2[6][0]]
cube_faces['L'] = [cube_parts2[4][2], cube_parts2[0][1], cube_parts2[6][1], cube_parts2[2][2]]
cube_faces['D'] = [cube_parts2[2][1], cube_parts2[3][2], cube_parts2[6][2], cube_parts2[7][1]]
print(cube_parts2)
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

for face, (fx, fy) in positions.items():
    for i in range(2):
        for j in range(2):
            idx = i*2 + j
            color = COLOR_MAP[cube_faces[face][idx]]
            b = tk.Label(root, bg=color, relief="raised", borderwidth=1)
            b.place(x=(fx*2+j)*size, y=(fy*2+i)*size, width=size, height=size)
    

root.geometry("500x400")
root.mainloop()
