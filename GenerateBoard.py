import numpy as np
import random

from numpy.ma.core import append

#2,3,bomba
# LEVELS = {
#     "1": [[5, 0, 6], [4, 1, 6], [3, 1, 6], [2, 2, 6], [0 ,3 ,6]],
#     "2": [[6, 0, 7], [5, 1, 7], [3, 2, 7], [1, 3, 7], [0, 4, 7]],
#     "3":[[6, 1, 8], [5, 2, 8], [4, 2, 8], [2, 3, 8], [1, 4, 8]],
#     "4": [[7, 1, 8], [6, 2, 8], [4, 3, 8], [2, 4, 9], [1, 5, 9]],
#     "5": [[9, 0, 10], [7, 1, 10], [6, 2, 10], [4, 3, 10], [1, 5, 10]]
# }
LEVELS = {
    "1": [[3, 1, 6], [0, 3, 6], [5, 0, 6], [2, 2, 6], [4 ,1 ,6]],
    "2": [[1, 3, 7], [6, 0, 7], [3, 2, 7], [0, 4, 7], [5, 1, 7]],
    "3": [[2, 3, 8], [7, 0, 8], [4, 2, 8], [1, 4, 8], [6, 1, 8]],
    "4": [[3, 3, 8], [0, 5, 8], [8, 0, 10], [5, 2, 10], [2, 4, 10]],
    "5": [[7, 1, 10], [4, 3, 10], [1, 5, 10], [9, 0, 10], [6, 2, 10]],
    "6": [[3, 4, 10], [0, 6, 10], [8, 1, 10], [5, 3, 10], [2, 5, 10]],
    "7": [[7, 2,10], [4, 4, 10], [1, 6, 13], [9, 1, 13], [6, 3, 10]],
    "8": [[0, 7, 10], [8, 2, 10], [5, 4, 10], [2, 6, 10], [7, 3, 10]],
}

def createBoard(level):

    maxlvl = len(LEVELS)
    board = np.ones([5,5], dtype=int)
    fliped = np.zeros([5,5],dtype=int)
    notation = np.full((5, 5, 4),4,dtype=int)
    data = LEVELS[level][random.randint(0,4)]
    num2,num3,bomb=data

    values = (
        [2]*num2+
        [3]*num3+
        [0]*bomb
    )

    #aqui haremos un array que tenga todas las coordenadas, lo pondremos al azar y lo usaremos para poblarlo de 2 3 y bombas
    spetial = []
    for i in range(5):
        for j in range(5):
            spetial.append((i,j))

    random.shuffle(spetial)

    for (i,j), v in zip(spetial, values):
        board[i,j] = v

    maxmoney = pow(2,data[0])*pow(3,data[1])

    print(board)
    print("")

    return board,fliped,maxmoney,notation,maxlvl





