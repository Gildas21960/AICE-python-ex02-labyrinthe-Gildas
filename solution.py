from collections import deque


def solution(matrice):
    lignes = len(matrice)
    colonnes = len(matrice[0])

    # 1. Trouver S et D
    depart = arrivee = None
    for i in range(lignes):
        for j in range(colonnes):
            if matrice[i][j] == 'S':
                depart = (i, j)
            elif matrice[i][j] == 'D':
                arrivee = (i, j)

    if depart is None or arrivee is None:
        return None

    # 2. File d'attente + mémoire des cases visitées (et de leur parent)
    file = deque([depart])
    parent = {depart: None}

    # 3. Parcours en largeur
    while file:
        i, j = file.popleft()
        if (i, j) == arrivee:
            break
        for di, dj in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            ni, nj = i + di, j + dj
            if (0 <= ni < lignes and 0 <= nj < colonnes   # dans la grille
                    and matrice[ni][nj] != 1           # pas un mur
                    and (ni, nj) not in parent):          # pas déjà visité
                parent[(ni, nj)] = (i, j)
                file.append((ni, nj))

    # 4. Pas de route
    if arrivee not in parent:
        return None

    # 5. Reconstruire le chemin de D vers S, puis l'inverser
    chemin = []
    case = arrivee
    while case is not None:
        chemin.append(case)
        case = parent[case]
    chemin.reverse()
    return chemin