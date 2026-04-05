from PySide6.QtWidgets import QApplication
from PySide6.QtGui import QIcon
from newpaths import WINDOW_ICON_PATH
from display import Display
from info import Info
import sys
from window import MainWindow
from style import setupTheme
# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    app = QApplication(sys.argv)
    setupTheme(app)
    window = MainWindow()
   
    # defini o icone de programa
    icon = QIcon(str(WINDOW_ICON_PATH))
    window.setWindowIcon(icon)
    app.setWindowIcon(icon)
    
    info = Info("25.53 ^10.0")
    window.addToVLayout(info)
    
    display = Display()
    window.addToVLayout(display)
    
    
    
    window.adjust_fixed_size()
    window.show()
    app.exec()

