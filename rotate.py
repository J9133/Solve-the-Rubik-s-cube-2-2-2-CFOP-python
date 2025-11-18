def rotate(cube, status1):
    rotat = ""
    status = status1
    status_rotate = cube[1][2]
    status_pos = cube[1][1]
    m0 = 0
    m1 = 1
    m2 = 2
    m3 = 3
    if status_pos != status or status_rotate != 0:
        if status_rotate == 0:
            if status == m0:
                rotat = "U" if status_pos == m1 else rotat
                rotat = "Ui" if status_pos == m2 else rotat
                rotat = "U2" if status_pos == m3 else rotat
                return rotat
            elif status == m1:
                rotat = "Ui" if status_pos == m0 else rotat
                rotat = "U2" if status_pos == m2 else rotat
                rotat = "U" if status_pos == m3 else rotat
                return rotat
            elif status == m2:
                rotat = "U2" if status_pos == m0 else rotat
                rotat = "Ui" if status_pos == m1 else rotat
                rotat = "U" if status_pos == m3 else rotat
                return rotat
            elif status == m3:
                rotat = "Ui" if status_pos == m0 else rotat
                rotat = "U2" if status_pos == m1 else rotat
                rotat = "U" if status_pos == m2 else rotat
                return rotat
        else:
            if status_rotate == 1:
                rotat = "Bi" if status_pos == m0 else rotat
                rotat = "Ri" if status_pos == m1 else rotat
                rotat = "Li" if status_pos == m2 else rotat
                rotat = "Fi" if status_pos == m3 else rotat
                return rotat
            elif status_rotate == 2:
                rotat = "L" if status_pos == m0 else rotat
                rotat = "B" if status_pos == m1 else rotat
                rotat = "F" if status_pos == m2 else rotat
                rotat = "R" if status_pos == m3 else rotat
                return rotat
            
    elif status_pos == status and status_rotate == 0:
        if status == 1:
            if cube[m0][1] != m0 or (cube[m0][1] == m0 and cube[m0][2] != 0):
                pos = cube[m0][1]
                rotate = cube[m0][2]
                for i in range(len(cube)):
                    arr = cube[i]
                    if arr[1] == m0:
                        pos = arr[0]
                        rotate = arr[2]
                print(cube[m3+1])
                print(pos)
                if pos == m3 + 1:
                    rotat = "L" if rotate == 1 else rotat
                    rotat = "Ri Bi R" if rotate == 2 else rotat
                    rotat = "D L2" if rotate == 0 else rotat
                    return rotat
                elif pos == m3 + 2:
                    rotat = "D L" if rotate == 1 else rotat
                    rotat = "D Ri Bi R" if rotate == 2 else rotat
                    rotat = "D2 L2" if rotate == 0 else rotat
                    return rotat
                elif pos == m3 + 3:
                    rotat = "Di L" if rotate == 1 else rotat
                    rotat = "Di Ri Bi R" if rotate == 2 else rotat
                    rotat = "L2" if rotate == 0 else rotat
                    return rotat
                elif pos == m3 + 4:
                    rotat = "D2 L" if rotate == 1 else rotat
                    rotat = "D2 Ri Bi R" if rotate == 2 else rotat
                    rotat = "Di L2" if rotate == 0 else rotat
                    return rotat
                elif pos == m0:
                    rotat = "Li Ri Bi R" if rotate == 1 else rotat
                    rotat = "Li D L2" if rotate == 2 else rotat
                    return rotat
                elif pos == m2:
                    rotat = "Li" if rotate == 1 else rotat
                    rotat = "L2 Ri Bi R" if rotate == 2 else rotat
                    rotat = "L2 D L2" if rotate == 0 else rotat
                    return rotat
                elif pos == m3:
                    rotat = "Fi Li" if rotate == 1 else rotat
                    rotat = "D2 Ri Bi R" if rotate == 2 else rotat
                    rotat = "F2 L2" if rotate == 0 else rotat
                    return rotat
            elif (cube[m2][1] != m2 or (cube[m2][1] == m2 and cube[m2][2] != 0)) and (cube[m0][1] == m0 and cube[m0][2] == 0):
                pos = cube[m2][1]
                rotate = cube[m2][2]
                if pos == m3 + 1:
                    rotat = "U L Ui" if rotate == 1 else rotat
                    rotat = "D Fi Di F" if rotate == 2 else rotat
                    rotat = "U2 B2 U2" if rotate == 0 else rotat
                    return rotat
                elif pos == m3 + 2:
                    rotat = "D2 F" if rotate == 1 else rotat
                    rotat = "D2 Fi Di F" if rotate == 2 else rotat
                    rotat = "Di F2" if rotate == 0 else rotat
                    return rotat
                elif pos == m3 + 3:
                    rotat = "F" if rotate == 1 else rotat
                    rotat = "Fi Di F" if rotate == 2 else rotat
                    rotat = "U L2 Ui" if rotate == 0 else rotat
                    return rotat
                elif pos == m3 + 4:
                    rotat = "Ui R U" if rotate == 1 else rotat
                    rotat = "Li Di L" if rotate == 2 else rotat
                    rotat = "F2" if rotate == 0 else rotat
                    return rotat
                elif pos == m2:
                    rotat = "Fi D L Di Li" if rotate == 1 else rotat
                    rotat = "F2 L Di Li" if rotate == 2 else rotat
                    return rotat
                elif pos == m3:
                    rotat = "Fi" if rotate == 1 else rotat
                    rotat = "F Ui R U" if rotate == 2 else rotat
                    rotat = "F2 D F2" if rotate == 0 else rotat
                    return rotat
                