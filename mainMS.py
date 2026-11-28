#!/usr/bin/env python3

from PyQt5.QtWidgets import QApplication
from MineSweeperWindow import *

app = QApplication([])
window = MineSweeperWindow(10, 10, 580, 500, 10)
# window = MineSweeperWindow(15,15, 700, 630, 20) # Medium Difficulty
# window = MineSweeperWindow(16,25, 500, 700, 50) # Hard Difficulty
window.show()
app.exec_()
