from PyQt5.QtWidgets import QApplication
from MineSweeperWindow import *

app = QApplication([])
window = MineSweeperWindow(10,10, 400, 400, 10)
# window = MineSweeperWindow(15,15, 600, 600, 20) # Medium Difficulty
# window = MineSweeperWindow(16,25, 500, 700, 50) # Hard Difficulty
window.show()
app.exec_()
