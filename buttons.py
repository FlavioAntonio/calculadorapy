from PySide6.QtWidgets import QGridLayout, QPushButton
from PySide6.QtCore import Slot
from newpaths import MENIUM_FONT_SIZE
import style
from utils import isNumOrDot, isEmpty, isValidNumber
from display import Display
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from display import Display
    from info import Info

class Button(QPushButton):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.configStyle()

    def configStyle(self):
        font = self.font()
        font.setPixelSize(MENIUM_FONT_SIZE)
        self.setFont(font)
        self.setMinimumSize(30,30)
           
        
class ButtonsGrid(QGridLayout):
    def __init__(self, display: 'Display', info: 'Info', *args, **kwargs) -> None:
        super().__init__(*args, **kwargs)
        
        self._gridMask = [
            ['C', '⬅', '^', '/'],
            ['7', '8', '9', '*'],
            ['4', '5', '6', '/'],
            ['1', '2', '3', '+'],
            ['', '0', '.', '='] 
            
        ]
        self.display = display
        self._makeGrid()
        self.info = info
        self.info.setText('Mudei')
        self._makeGrid()
        
        @property
        def equation(self, value):
            return self._equation
        
        @equation.setter
        def equation(self, value):
            self._equation = value
            self.info.setText()
        
        
    def _makeGrid(self):
        for i, row in enumerate(self._gridMask):
            for j, buttonText in enumerate(row):
                button = Button(buttonText)
                if not isNumOrDot(buttonText) and not isEmpty(buttonText):
                    button.setProperty('cssClass', 'specialButton')
                self.addWidget(button,  i, j)
                buttonSlot = self._makeButtonDisplaySlot(
                    self._insertButtonTextTodisplay,
                    button
                )
                button.clicked.connect(buttonSlot)
                
    
    def _makeButtonDisplaySlot(self, func, *args, **kwargs):
        @Slot(bool)
        def realSlot():
            func(*args, **kwargs)
        return realSlot
    
    def _insertButtonTextTodisplay(self, button):
        button_text = button.text()
        newDisplayValue = self.display.text() + button_text
        
        if not isValidNumber(newDisplayValue):
            return
        
        self.display.insert(button_text)
        