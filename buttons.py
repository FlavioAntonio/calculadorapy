from PySide6.QtWidgets import QGridLayout, QPushButton
from newpaths import MENIUM_FONT_SIZE

class Button(QPushButton):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.configStyle()

    def configStyle(self):
        font = self.font()
        font.setPixelSize(MENIUM_FONT_SIZE)
        self.setFont(font)
        self.setMinimumSize(30,30)
        self.setProperty('cssClass', 'specialButton')
        
        
class ButtonsGrid(QGridLayout):
    def __init__(self, *args, **kwargs) -> None:
        super().__init__(*args, **kwargs)
        
        self._gridMask = [
            ['C', '⬅️', '^', '/'],
            ['7', '8', '9', '*'],
            ['4', '5', '6', '/'],
            ['1', '2', '3', '+'],
            ['', '0', '.', '='] 
            
        ]
        
        self._makeGrid()
        
        
    def _makeGrid(self):
        for row in enumerate(self._gridMask):
            for button_text in row:
                print(button_text)