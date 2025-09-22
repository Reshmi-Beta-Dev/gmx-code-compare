
from PyQt5 import QtWidgets, QtCore, QtGui
import globals
from PyQt5.QtCore import Qt

def setCurrentOrder():
    ui = globals.ui
    ui.label_current.setText(symbol_clicks.symbol + ' ' + str(contract_clicks.no) + ' ' + ui.comboBox.currentText() + ' ' + ui.lineEdit.text() + ' ' + str(orders_clicks.orders))


class contract_clicks:
    no = ''
    
    def clicked(self, a):
        contract_clicks.no = a
        setCurrentOrder()



class symbol_clicks:
    symbol = ''
    
    def clicked(self, a):
        symbol_clicks.symbol = a
        setCurrentOrder()



class orders_clicks:
    orders = 1
    
    def clicked(self, a):
        orders_clicks.orders = a
        setCurrentOrder()



class TableModel(QtCore.QAbstractTableModel):
    
    def __init__(self = None, data = None, header = None, isbutton = None):
        super(TableModel, self).__init__()
        self._data = data
        self.header = header
        self.isbutton = isbutton
        self.closebuttons = []

    
    def headerData(self, p_int, Qt_Orientation, role = (None,)):
        if role == Qt.DisplayRole and Qt_Orientation == Qt.Horizontal:
            return self.header[p_int]
        return None.QAbstractTableModel.headerData(self, p_int, Qt_Orientation, role)

    
    def clicked(self, order_id):
        b = 1

    
    def data(self, index, role):
        if role == Qt.DisplayRole:
            return self._data[index.row()][index.column()]
        if None == Qt.TextAlignmentRole:
            return Qt.AlignRight | Qt.AlignVCenter

    
    def rowCount(self, index):
        return len(self._data)

    
    def columnCount(self, index):
        if len(self._data) == 0:
            return 0
        return None(self._data[0])

    __classcell__ = None

