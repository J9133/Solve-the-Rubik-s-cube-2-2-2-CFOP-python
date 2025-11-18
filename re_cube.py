

def re_cube(cube, x):
    cube_re = [c[:] for c in cube]
    if x == "R":
        cube_re = copy_cube(cube_re, [1,5,7,3])
        cube_re = pm_rot(cube_re, [3,5], [1,7])
    elif x == "Ri":
        cube_re = copy_cube(cube_re, [1,3,7,5])
        cube_re = pm_rot(cube_re, [3,5], [1,7])
    elif x == "L":
        cube_re = copy_cube(cube_re, [0,2,6,4])
        cube_re = pm_rot(cube_re, [0,6], [2,4])
    elif x == "Li":
        cube_re = copy_cube(cube_re, [0,4,6,2])
        cube_re = pm_rot(cube_re, [2,4], [0,6])
    elif x == "B":
        cube_re = copy_cube(cube_re, [1,0,4,5])
        cube_re = pm_rot(cube_re, [1,4], [0,5])
    elif x == "Bi":
        cube_re = copy_cube(cube_re, [0,1,5,4])
        cube_re = pm_rot(cube_re, [0,5], [1,4])
    elif x == "F":
        cube_re = copy_cube(cube_re, [2,3,7,6])
        cube_re = pm_rot(cube_re, [2,7], [3,6])
    elif x == "Fi":
        cube_re = copy_cube(cube_re, [2,6,7,3])
        cube_re = pm_rot(cube_re, [3,6], [2,7])
    elif x == "D":
        cube_re = copy_cube(cube_re, [4,6,7,5])
        cube_re = pm_rot(cube_re, [4,7], [5,6])
    elif x == "Di":
        cube_re = copy_cube(cube_re, [4,5,7,6])
        cube_re = pm_rot(cube_re, [5,6], [4,7])
    elif x == "U":
        cube_re = copy_cube(cube_re, [0,1,3,2])
        cube_re = pm_rot(cube_re, [0,3], [1,2])
    elif x == "Ui":
        cube_re = copy_cube(cube_re, [0,2,3,1])
        cube_re = pm_rot(cube_re, [1,2], [0,3])
    return cube_re

def pm_rot(cube, increase_indices, decrease_indices):
    cube_re = [c[:] for c in cube]
    for i in increase_indices:
        cube_re[i][2] = (cube_re[i][2] - 1) % 3
    for i in decrease_indices:
        cube_re[i][2] = (cube_re[i][2] + 1) % 3
    return cube_re

def copy_cube(cube, o):
    cube_re = [c[:] for c in cube]
    c0, c1, c2, c3 = cube_re[o[0]][1], cube_re[o[1]][1], cube_re[o[2]][1], cube_re[o[3]][1]
    cube_re[o[0]][1] = c3
    cube_re[o[1]][1] = c0
    cube_re[o[2]][1] = c1
    cube_re[o[3]][1] = c2
    return cube_re

