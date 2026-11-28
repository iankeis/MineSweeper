from PyQt5.QtWidgets import *
from PyQt5.QtGui import *
from PyQt5.QtCore import *
from PyQt5 import QtCore, QtGui, QtWidgets
from MineSweeperModel import *
import time

class MineSweeperWindow(QMainWindow):
    def __init__(self, rows: int, cols: int, height: int, width: int, mines: int):
        super(MineSweeperWindow, self).__init__()
        self.rows = rows
        self.cols = cols
        self.height = height
        self.width = width
        self.mineCount = mines
        self.model = MineSweeperModel(self.rows, self.cols, self.mineCount)
        self.flagMode = False

        ########## icons ##########
        self.icon1 = QIcon("1.png")
        self.icon2 = QIcon("2.png")
        self.icon3 = QIcon("3.png")
        self.icon4 = QIcon("4.png")
        self.mineIcon = QIcon("mine.jpeg")
        self.tileIcon = QIcon("tile.png")
        self.blankIcon = QIcon("blank.png")
        self.flagIcon = QIcon("flag.jpg")
        ###########################

        QMainWindow.setMinimumSize(self, QtCore.QSize(self.width, self.height))
        QMainWindow.setMaximumSize(self, QtCore.QSize(self.width, self.height))
        widget = QWidget()
        self.setCentralWidget(widget)

        vLayout = QVBoxLayout()
        widget.setLayout(vLayout)
        self.hLayout = QHBoxLayout()
        self.InternLayout = QHBoxLayout()
        vLayout.addLayout(self.InternLayout)

        # dialog box for number of bombs
        self.mines = QLabel(f"Mines: {self.mineCount}")
        font = QFont("Arial", 12, QFont.Bold)
        self.mines.setFont(font)
        self.mines.setFrameStyle(QFrame.StyledPanel | QFrame.Sunken)
        self.mines.setAlignment(Qt.AlignCenter)

        # dialog box displaying number of moves so far
        self.moves = QLabel("Moves: 0")
        self.moves.setFont(font)
        self.moves.setFrameStyle(QFrame.StyledPanel | QFrame.Sunken)
        self.moves.setAlignment(Qt.AlignCenter)

        # button that toggles flag mode on and off
        self.flagModeButton = QPushButton()
        self.flagModeButton.setIcon(self.flagIcon)
        self.flagModeButton.setIconSize(QSize(int(self.height/self.rows-5), int(self.width/self.cols-2)))
        self.flagModeToggle = self.flagModeButton.clicked.connect(self.buttonClicked)

        # upper row of labels and flag button
        self.InternLayout.addWidget(self.mines)
        self.InternLayout.addWidget(self.flagModeButton)
        self.InternLayout.addWidget(self.moves)

        # array to hold buttons in grid
        self.buttons = [[0]*(self.cols) for i in range(self.rows)]

        self.hLayout.addStretch(0)
        grid = QGridLayout()
        grid.setSpacing(0)

        # initialize grid of buttons
        for row in range(self.rows):
            for col in range(self.cols):
                button = QPushButton()
                button.setProperty("myRow", row)
                button.setProperty("myCol", col)
                button.setIcon(QIcon("blank.png"))
                button.setIconSize(QSize(int(self.height/self.rows-2), int(self.width/self.cols-2)))
                self.buttonPress = button.clicked.connect(self.buttonClicked)
                self.buttons[row][col] = button
                grid.addWidget(self.buttons[row][col], row, col)
                grid.setColumnMinimumWidth(col, int(self.width/self.cols))
                grid.setColumnStretch(col, int(self.width/self.cols))
            grid.setRowMinimumHeight(row, int(self.height/self.rows))
            grid.setRowStretch(row, int(self.height/self.rows))
        # grid.maximumSize()
        vLayout.addLayout(grid)
        self.hLayout.addStretch(0)

        ### menuBar Actions ###
        menu = self.menuBar().addMenu("&Game")
        newAct = QAction("&New", self, shortcut=QKeySequence.New, triggered=self.newGame)
        menu.addAction(newAct)
        menu.addSeparator()
        quitAct = QAction("E&xit", self, shortcut=QKeySequence.Quit, triggered=self.close)
        menu.addAction(quitAct)
        self.setWindowTitle("MineSweeper")

    # resets everything
    def newGame(self):
        self.model.mineCount = self.mineCount
        self.model.newGame()
        self.clearBoard()
        self.mines.setText(f"Mines: {self.mineCount}")
        self.moves.setText(f"Moves: {self.model.moveCount}")
        self.flagMode = False
        self.flagModeButton.setEnabled(True)
        self.flagModeButton.setFlat(True)

    # controls button click events
    def buttonClicked(self):
        clicked = self.sender()
        # get coordinates of button pushed
        row = clicked.property("myRow")
        col = clicked.property("myCol")
        # controls button clicks while flag mode is enabled
        if(clicked == self.flagModeButton):
            if(self.flagMode == False):
                self.flagMode = True
                self.flagModeButton.setStyleSheet("background-color: blue")
                self.flagModeButton.setFlat(False)
            else:
                self.flagMode = False
                self.flagModeButton.setFlat(True)
            return

        if(self.flagMode == True):
            self.setFlag(clicked, row, col)
            return

        # if button has been clicked, ignore button press
        if(self.isRevealed(row,col)):
            return
        # get move count and increment move counter
        self.moves.setText(f"Moves: {str(self.model.getMoveCount())}")
        if(self.model.isAMine(row,col)):
            clicked.setIcon(self.mineIcon)
            clicked.setIconSize(QSize(int(self.height/self.rows-2), int(self.width/self.cols-2)))
            self.showBoard()

        self.revealTile(clicked, row, col)

        if(self.model.getGameState() == 1):
            self.showBoard()

    # resets all icons to blankIcon for starting new game
    def clearBoard(self):
        for row in range(self.rows):
            for col in range(self.cols):
                self.buttons[row][col].setIcon(self.blankIcon)
                self.buttons[row][col].setIconSize(QSize(int(self.height/self.rows-2), int(self.width/self.cols-2)))

    # reveals entire board
    def showBoard(self):
        for row in range(self.rows):
            for col in range(self.cols):
                clicked = self.buttons[row][col]
                # clicked.setEnabled(False)
                self.setRevealed(row,col)
                self.revealTile(clicked, row, col)
                self.flagModeButton.setEnabled(False)

    # method that checks whether a button has been revealed yet
    ### return true if it has and false if it hasn't
    def isRevealed(self, row, col):
        row = row + 1
        col = col + 1
        if(self.model.revealed[row][col] == True):
            return True
        else:
            return False

    # sets a tile to revealed. made into it's own method since revealed array
    # in model is 12x12 so rows and cols are +1
    ### returns nothing
    def setRevealed(self, row, col):
        row = row + 1
        col = col + 1
        if not (self.model.revealed[row][col]):
            self.model.revealed[row][col] = True
        else:
            return

    # checks for valid array indiciis
    ### return true if row and col are in bounds, False otherwise
    def isValid(self, row, col):
        if(row<self.rows-1):
            return True
        if(row>0):
            return True
        if(col>0):
            return True
        if(col<self.cols-1):
            return True
        return False

    # method to recursively reveal adjacent empty spaces when an empty space is clicked
    ### returns nothing
    def showZeros(self, row, col):
        if(row<0 or row>self.rows-1 or col<0 or col>self.cols-1):
            return
        if(self.model.countAdj(row,col) != 0):
            clicked = self.buttons[row][col]
            self.revealTile2(clicked, row, col)

        if(self.model.mines[row+1][col+1] == 0 and not self.isRevealed(row, col)):
            self.setRevealed(row, col)
            self.showZeros(row, col+1)
            self.showZeros(row+1, col+1)
            self.showZeros(row+1, col)
            self.showZeros(row+1, col-1)
            self.showZeros(row, col-1)
            self.showZeros(row-1, col-1)
            self.showZeros(row-1, col)
            self.showZeros(row-1, col+1)
        else:
            return
        if(self.model.isAMine(row,col) == False):
            tile = self.buttons[row][col]
            self.revealTile(tile, row, col)

    # used for general tile reveals
    def revealTile(self, clicked, row, col):
        adj = self.model.countAdj(row,col)
        if(self.model.isAMine(row,col)):
            clicked.setIcon(self.mineIcon)
        else:
            if(adj == 1):
                clicked.setIcon(self.icon1)
            elif(adj == 2):
                clicked.setIcon(self.icon2)
            elif(adj == 3):
                clicked.setIcon(self.icon3)
            elif(adj == 4):
                clicked.setIcon(self.icon4)
            else:
                clicked.setIcon(self.tileIcon)
                self.showZeros(row,col)
        self.setRevealed(row,col)
        clicked.setIconSize(QSize(int(self.height/self.rows-2), int(self.width/self.cols-2)))

    # same as revealTile but doesn't call showZeros internally
    def revealTile2(self, clicked, row, col):
        adj = self.model.countAdj(row,col)
        if(self.model.isAMine(row,col)):
            clicked.setIcon(self.mineIcon)
        else:
            if(adj == 1):
                clicked.setIcon(self.icon1)
            elif(adj == 2):
                clicked.setIcon(self.icon2)
            elif(adj == 3):
                clicked.setIcon(self.icon3)
            elif(adj == 4):
                clicked.setIcon(self.icon4)
            else:
                clicked.setIcon(self.tileIcon)
        self.setRevealed(row,col)
        clicked.setIconSize(QSize(int(self.height/self.rows-2), int(self.width/self.cols-2)))

    # used for dealing with revealing tiles while in flagMode
    ### returns nothing
    def setFlag(self, clicked, row, col):
        if(self.flagMode == True):
            if(self.isRevealed(row,col) == False):
                clicked.setIcon(self.flagIcon)
                clicked.setIconSize(QSize(int(self.height/self.rows-2), int(self.width/self.cols-2)))
                self.setRevealed(row,col)
                self.mines.setText(f"Mines: {self.model.getMineCount(True)}")
                self.moves.setText(f"Moves: {self.model.getMoveCount()}")
            elif(self.isRevealed(row,col) == True):
                clicked.setIcon(self.blankIcon)
                self.model.revealed[row+1][col+1] = False
                self.mines.setText(f"Mines: {self.model.getMineCount(False)}")
        else:
            return
