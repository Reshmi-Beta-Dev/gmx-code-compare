
from PyQt5.QtWidgets import QPushButton, QHeaderView, QMessageBox
from ibapi.contract import Contract
from gui import Ui_MainWindow
from PyQt5 import QtWidgets, QtCore, QtGui
from functools import partial
from pybit import HTTP, exceptions, requests
from PyQt5.QtCore import Qt
import configparser
import re
import globals
from inverseperpetual import InversePerpetual
from perpetual import Perpetual
from basicclasses import orders_clicks, symbol_clicks, contract_clicks
import threading
from IB import IBWrapper
from ibcalc import Ibcalc
import time

def make_full_symbol(sym):
    if globals.broker == 'IB':
        return sym
    if None:
        return sym + 'USD'
    return None + 'USDT'

globals.set_statusbar = ''

class Worker(QtCore.QObject):
    finished = QtCore.pyqtSignal()
    
    def run(self):
        result_price = { }
        self.data = []
        self.posdata = []
        self.totalordersize_buy = 0
        self.totalordersize_sell = 0
    # WARNING: Decompyle incomplete


globals.order_running = False
globals.order_resize_happened = False
globals.position_resize_happened = False
globals.finished_error = False
globals.closing_order_id = 0
globals.worker = 0

def get_orders():
    global thread
    if globals.order_running:
        return None
    globals.order_running = None
    thread = QtCore.QThread()
    globals.worker = Worker()
    globals.worker.moveToThread(thread)
    thread.started.connect(globals.worker.run)
    globals.worker.finished.connect(thread.quit)
    globals.worker.finished.connect(globals.worker.deleteLater)
    thread.finished.connect(thread.deleteLater)
    thread.finished.connect(executor_class.end_of_order)
    thread.start()

globals.config = configparser.ConfigParser()
import os as _os
import sys as _sys
_exe_dir = _os.path.dirname(_sys.executable) if getattr(_sys, 'frozen', False) else _os.getcwd()
_meipass = getattr(_sys, '_MEIPASS', '')
_config_candidates = [
    _os.path.join(_os.getcwd(), 'Config.ini'),
    _os.path.join(_exe_dir, 'Config.ini'),
    _os.path.join(_meipass, 'Config.ini') if _meipass else ''
]
globals.config.read([p for p in _config_candidates if p])
if 'General' not in globals.config:
    _defaults = (
        '[General]\nBroker=Bybit\n\n'
        '[BybitAccount]\nApiKey=\nApiSecret=\nSymbols=BTC,ETH\nContracts=1,2,3\n'
        'NumberOfOrders=10,15,20,25\nLeverages=1,2,3,4,5,10,25,50,100\nInversePerpetual=0\n\n'
        '[IBAccount]\nPort=7497\n'
    )
    try:
        with open(_os.path.join(_exe_dir, 'Config.ini'), 'w', encoding='utf-8') as _f:
            _f.write(_defaults)
        globals.config.read(_os.path.join(_exe_dir, 'Config.ini'))
    except Exception:
        pass

def exit_app():
    ui.close()

if __name__ == '__main__':
    import sys
    app = QtWidgets.QApplication(sys.argv)
    MainWindow = QtWidgets.QMainWindow()
    globals.ui = ui = Ui_MainWindow()
    ui.setupUi(MainWindow)
    l = [
        10,
        15,
        20,
        25]
    contracts = range(1, 21)
    globals.symbols = [
        'BTC',
        'ETH']
    leverages = [
        1,
        2,
        3,
        4,
        5,
        10,
        25,
        50,
        100]
    broker = globals.config['General']['Broker']
    if broker == 'Bybit':
        api_key = globals.config['BybitAccount']['ApiKey']
        api_secret = globals.config['BybitAccount']['ApiSecret']
        section = broker + 'Account'
        globals.symbols = globals.config[section]['Symbols'].split(',')
        contracts = globals.config[section]['Contracts'].split(',')
        l = globals.config[section]['NumberOfOrders'].split(',')
        leverages = globals.config[section]['Leverages'].split(',')
        if broker == 'Bybit':
            inverse_perpetual = int(globals.config[section]['InversePerpetual'])
            if inverse_perpetual:
                executor_class = InversePerpetual()
                MainWindow.setWindowTitle(MainWindow.windowTitle() + ' Inverse Perpetual')
            else:
                executor_class = Perpetual()
                MainWindow.setWindowTitle(MainWindow.windowTitle() + ' Perpetual')
                _translate = QtCore.QCoreApplication.translate
                if broker == 'IB':
                    executor_class = Ibcalc()
                    MainWindow.setWindowTitle(MainWindow.windowTitle() + ' IB')
                    ui.label_4.setText(_translate('MainWindow', 'Contracts'))
                    extra_schemes = []
                    if 'DynamicContracts' in globals.config[section]:
                        extra_schemes = globals.config[section]['DynamicContracts'].split(',')
                        globals.contract_schemes = { }
                        for e in extra_schemes:
                            globals.contract_schemes[e] = globals.config[section]['DynamicContract' + e].split(',')
                            l.append(e)
                        for a in leverages:
                            ui.comboBox.addItem(str(a) + 'X', a)
                        group_symbols = QtWidgets.QButtonGroup(ui.gridLayoutWidget)
                        for i, a in enumerate(globals.symbols):
                            sym = a
                            if a.find(':') != -1:
                                h = a.rfind(':')
                                sym = a[h + 1:]
                                pushButton_ = QtWidgets.QPushButton(ui.gridLayoutWidget)
                                pushButton_.setObjectName('pushButton_symbols_' + str(a))
                                pushButton_.setText(_translate('MainWindow', str(sym)))
                                pushButton_.setCheckable(True)
                                ui.gridLayout.addWidget(pushButton_, i // 3, i % 3, QtCore.Qt.AlignTop)
                                sc = symbol_clicks()
                                group_symbols.addButton(pushButton_)
                                pushButton_.clicked.connect(partial(sc.clicked, a))
                            else:
                                group_orders = QtWidgets.QButtonGroup(ui.gridLayoutWidget)
                                for i, a in enumerate(l):
                                    pushButton_ = QtWidgets.QPushButton(ui.gridLayoutWidget)
                                    pushButton_.setObjectName('pushButton_orders_' + str(a))
                                    pushButton_.setText(_translate('MainWindow', str(a)))
                                    pushButton_.setCheckable(True)
                                    oc = orders_clicks()
                                    pushButton_.clicked.connect(partial(oc.clicked, a))
                                group_contracts = QtWidgets.QButtonGroup(ui.gridLayoutWidget)
                                for i, a in enumerate(contracts):
                                    pushButton_ = QtWidgets.QPushButton(ui.gridLayoutWidget)
                                    pushButton_.setObjectName('pushButton_contracts_' + str(a))
                                    pushButton_.setText(_translate('MainWindow', str(a)))
                                    pushButton_.setCheckable(True)
                                    ui.gridLayout_2.addWidget(pushButton_, i // 5, i % 5)
                                    group_contracts.addButton(pushButton_)
                                    cc = contract_clicks()
                                    cc.win = ui
                                    pushButton_.clicked.connect(partial(cc.clicked, a))
                                ui.pushButton_cancel_untilled.clicked.connect(executor_class.cancel_all_orders)
                                ui.pushButton_buy_long.clicked.connect(executor_class.buy_long)
                                ui.pushButton_buy_short.clicked.connect(executor_class.buy_short)
                                ui.pushButton_closelimits.clicked.connect(executor_class.close_positions)
                                ui.pushButton_dir.clicked.connect(executor_class.change_intended_dir)
                                ui.menubar.hide()
                                ui.timer = QtCore.QTimer()
                                ui.timer.timeout.connect(get_orders)
                                ui.timer.start(1000)
                                # Ensure UI is shown and event loop starts for non-IB broker
                                MainWindow.show()
                                sys.exit(app.exec_())
                                b = 1
                                if broker == 'Bybit':
                                    globals.session = HTTP('https://api.bybit.com', api_key, api_secret, **('api_key', 'api_secret'))
                                    globals.broker = broker
                                    if broker == 'IB':
                                        globals.ib = IBWrapper()
                                        port = int(globals.config[section]['Port'])
                                        globals.ib.connect('127.0.0.1', port, 0)
                                        time.sleep(1)
                                        globals.ib.reqPositions()
                                        for i, a in enumerate(globals.symbols):
                                            fields = a.split(':')
                                            contract = Contract()
                                            contract.symbol = fields[2]
                                            contract.secType = fields[0]
                                            contract.exchange = fields[1]
                                            contract.currency = 'USD'
                                            globals.ib.reqContractDetails(19000 + i, contract)
                                            globals.ib.symboltocontract[fields[2]] = contract
                                            globals.ib.reqidtosymbol[19000 + i] = a
                                            globals.ib.reqTickByTickData(19000 + i, contract, 'Last', 0, True)
                                            globals.ib.reqTickByTickData(20000 + i, contract, 'BidAsk', 0, True)
                                        t = threading.Thread(globals.ib.run, **('target',))
                                        t.start()
                                        MainWindow.show()
                                        code = app.exec_()
                                        for i, a in enumerate(globals.symbols):
                                            globals.ib.cancelTickByTickData(19000 + i)
                                            globals.ib.cancelTickByTickData(20000 + i)
                                        globals.ib.cancelPositions()
                                        globals.ib.disconnect()
                                        globals.ib.__del__()
                                        sys.exit(code)

    # Fallback: ensure UI shows and event loop starts for non-IB paths
    MainWindow.show()
    sys.exit(app.exec_())
