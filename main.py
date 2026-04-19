from PySide6.QtWidgets import QApplication
from PySide6.QtGui import QIcon
from newpaths import WINDOW_ICON_PATH
from display import Display
from info import Info
import sys
from window import MainWindow
from style import setupTheme
from buttons import Button, ButtonsGrid

# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    app = QApplication(sys.argv)
    setupTheme(app)
    window = MainWindow()
   
    # defini o icone de programa
    icon = QIcon(str(WINDOW_ICON_PATH))
    window.setWindowIcon(icon)
    app.setWindowIcon(icon)
    
    # info
    info = Info("25.53 ^10.0")
    window.addWidgetToVLayout(info)
    
    # Display 
    display = Display()
    window.addWidgetToVLayout(display)
    
    # Grid
    buttonsGrid = ButtonsGrid()
    buttonsGrid._gridMask()
    window.v_layout.addLayout(buttonsGrid)
    
    # Button
    button = Button("0")
    buttonsGrid.addWidget(Button('0'), 0, 0)
    buttonsGrid.addWidget(Button('1'), 0, 1)
    buttonsGrid.addWidget(Button('2'), 0, 2) 
    
    buttonsGrid.addWidget(Button('3'), 1, 0)
    buttonsGrid.addWidget(Button('4'), 1, 1)
    buttonsGrid.addWidget(Button('5'), 1, 2)
    
    buttonsGrid.addWidget(Button('6'), 2, 0)
    buttonsGrid.addWidget(Button('7'), 2, 1)
    buttonsGrid.addWidget(Button('8'), 2, 2)
    
    
    
    window.adjust_fixed_size()
    window.show()
    app.exec()

