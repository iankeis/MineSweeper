import random

class MineSweeperModel:
    def __init__(self, rows, cols, numMines):
        self.rows = rows
        self.cols = cols
        self.mines = [[0]*(self.cols+2) for i in range(self.rows+2)]
        self.revealed = [[False]*(self.cols+2) for i in range(self.rows+2)]
        self.mineCount = numMines
        self.moveCount = 0
        self.playCount = 0
        self.newGame()

    # initizes mine array with 10 mines in randoms locations
    ### returns nothing
    def newGame(self):
        self.mines = [[0]*(self.cols+2) for i in range(self.rows+2)]
        self.revealed = [[False]*(self.cols+2) for i in range(self.rows+2)]
        self.moveCount = 0
        mines = 0
        for row in range(self.rows+2):
            for col in range(self.cols+2):
                if(col==0 or col==self.cols+1 or row==0 or row==self.rows+1):
                    continue
                # the randomizer is an effort to make the mine placements for random
                randomizer = random.choice([0,1])
                if(col%2 == randomizer and row%2 == randomizer):
                    choice = random.choice([0,1])
                    if(choice == 1):
                        self.mines[row][col] = choice
                        mines += 1
                        if(mines == self.mineCount):
                            return

    # used in conjunction with setFlag method to keep track of number
    # of mines flagged
    ### returns current mine count
    def getMineCount(self, decrement):
        if(decrement == True):
            self.mineCount-=1
        else:
            self.mineCount+=1
        return self.mineCount

    # increments move count
    ### returns current move count
    def getMoveCount(self):
        self.moveCount+=1
        return self.moveCount

    # counts number of adjacent mines
    ### returns number of adjacent mines
    def countAdj(self, row, col):
        adj = 0
        for i in range(-1,2):
            for j in range(-1,2):
                if(i==0 and j==0):
                    continue
                if(self.isAMine(row+i, col+j)):
                    adj+=1
        return adj

    ### returns true if tile at indicated row and col is a mine
    def isAMine(self, row, col):
        if(self.mines[row+1][col+1] == 1):
            return True
        else:
            return False

    ### returns 1 if all spaces have been revealed
    # returns 0 otherwise
    def getGameState(self):
        count = self.rows*self.cols
        for row in range(self.rows+2):
            for col in range(self.cols+2):
                if(row==0 or row==self.rows+1 or col==0 or col==self.cols+1):
                    continue
                if(self.revealed[row][col] == True):
                    count-=1
                    if(count == 1):
                        # win
                        return 1
        if(count > 0):
            # in progress
            return 0
