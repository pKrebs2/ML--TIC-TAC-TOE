import random as r
import copy as c
import math as m
import traceback


def checkWin(board):
    #Horizontal stripes
    checkStart = 0
    if(board[checkStart] != 0 and board[checkStart] == board[checkStart + 1] and board[checkStart + 1] == board[checkStart + 2]):
        return True
    checkStart = 3
    if(board[checkStart] != 0 and board[checkStart] == board[checkStart + 1] and board[checkStart + 1] == board[checkStart + 2]):
        return True
    checkStart = 6
    if(board[checkStart] != 0 and board[checkStart] == board[checkStart + 1] and board[checkStart + 1] == board[checkStart + 2]):
        return True
    #Vertical stripes
    checkStart = 0
    if(board[checkStart] != 0 and board[checkStart] == board[checkStart + 3] and board[checkStart + 3] == board[checkStart + 6]):
        return True
    checkStart = 1
    if(board[checkStart] != 0 and board[checkStart] == board[checkStart + 3] and board[checkStart + 3] == board[checkStart + 6]):
        return True
    checkStart = 2
    if(board[checkStart] != 0 and board[checkStart] == board[checkStart + 3] and board[checkStart + 3] == board[checkStart + 6]):
        return True
    #Diagonals
    if(board[0] != 0 and board[0] == board[4] and board[4] == board[8]):
        return True
    if(board[6] != 0 and board[6] == board[4] and board[4] == board[2]):
        return True
    
    return False


def game(board, weights):
    allGameboards = []
    turn = True
    arnoldJsGoingFirst = True
    arnoldJsGoingSecond = False

    allGameboards.append(c.deepcopy(board))
    while(not checkWin(board) and len(allGameboards) <= 9):
        if len(allGameboards) % 2 == 1 and arnoldJsGoingFirst:  
            arnoldJsOutput = arnoldJ(board, weights, 1 if turn else -1)
            move = arnoldJsOutput[0]
        elif len(allGameboards) % 2 == 0 and arnoldJsGoingSecond:
            arnoldJsOutput = arnoldJ(board, weights, 1 if turn else -1)
            move = arnoldJsOutput[0]
        else:
            move = int(input("0-8 >>> "))
        # move = arnoldJ(board, weights)
        if turn:
            board[move] = 1
        else:
            board[move] = -1
        turn = not turn
        allGameboards.append(c.deepcopy(board))

        printBoard(board)
        print("\n")
        

    winner = 0
    if checkWin(board) and not turn:
        winner = 1
    elif checkWin(board) and turn:
        winner = -1

    if arnoldJsGoingFirst or arnoldJsGoingSecond:
        pass
        # adjustWeights(allGameboards, weights, winner)

def printBoard(board):
    print("X" if board[0] == 1 else "O" if board[0] == -1 else "-", "X" if board[1] == 1 else "O" if board[1] == -1 else "-", "X" if board[2] == 1 else "O" if board[2] == -1 else "-")
    print("X" if board[3] == 1 else "O" if board[3] == -1 else "-", "X" if board[4] == 1 else "O" if board[4] == -1 else "-", "X" if board[5] == 1 else "O" if board[5] == -1 else "-")
    print("X" if board[6] == 1 else "O" if board[6] == -1 else "-", "X" if board[7] == 1 else "O" if board[7] == -1 else "-", "X" if board[8] == 1 else "O" if board[8] == -1 else "-")

def arnoldJ(board, weights, turnToken):
    dps = {}
    for i in range (len(board)):
        if(board[i] == 0):
            arnoldsBoard = c.deepcopy(board)
            arnoldsBoard[i] = turnToken
            if turnToken == 1:
                dp = dotProduct(arnoldsBoard, weights)
            else:
                dp = dotProduct(negativizeArray(arnoldsBoard), weights)
            dps[i] = dp
            print("ab", arnoldsBoard)
            print("dp", dp)
    
    maxKey = max(dps, key=dps.get)
    maxValue = max(dps.values())
    return [maxKey, maxValue]


def adjustWeights(allGameboards, weights, trueY):
    for i in range (1, len(allGameboards)):
        if i % 2 == 0:
            allGameboards[i] = negativizeArray(allGameboards[i])
        dp = dotProduct(allGameboards[i], weights)
        for j in range(len(weights)):
            # print("dp", dp, "trueY", trueY, "allGameboards[i]", allGameboards[i])
            weights[j] -= .1 * (dp - trueY) * allGameboards[i][j]

        # print("allGameboards[i]", allGameboards[i], "trueY", trueY)
        # input(" >>> ")
        trueY = -trueY

    print(weights)

def dotProduct(board, weights):
    retVal = 0
    for i in range(len(board)):
        retVal += (board[i] * weights[i])

    return retVal

def negativizeArray(array):
    for i in range(len(array)):
        array[i] = -array[i]
    return array

def createRandomFirstWeights():
    totalWeight = 1.0
    array = []

    for i in range(9):
        if(i != 8):
            x = r.uniform((1/(10-i)),(1/(8-i))) * (totalWeight)
        else:
            x = totalWeight
        array.append(x)
        totalWeight -=x

    print(array)

    sum = 0
    for i in range(9):
        sum += array[i]
    print(sum)  





def main():
    # createRandomFirstWeights()
    weightsFile = open("weights.txt", "r+")
    weights = weightsFile.readline()
    weights = weights.split(",")
    weightsFile.close()

    for i in range(len(weights)):
        weights[i] = float(weights[i])
    
    try:
        while True:

            print("weights 1,", weights)
            board = [0, 0, 0, 0, 0, 0, 0, 0, 0] 
            game(board, weights)
            # createRandomFirstWeights()
            
            # input("GAME OVER")
            # print("weights 2,", weights)
    except KeyboardInterrupt:
        print(traceback.print_stack())
        weightsFile = open("weights.txt", "w")
        for i in range(len(weights)):
            weightsFile.write(str(weights[i]))
            if(i < len(weights) - 1):
                weightsFile.write(", ")

        weightsFile.close()



if __name__ == '__main__':
    main()