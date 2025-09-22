
from ibapi.contract import Contract
from ibapi.order import Order
from basicclasses import orders_clicks, symbol_clicks, contract_clicks, TableModel
import globals
from PyQt5.QtWidgets import QHeaderView, QPushButton
from functools import partial
from pybit import HTTP, exceptions, requests

class Ibcalc:
    
    def get_forefast(self, dir, symbol, liqprice):
        volume = 0
        total_qty = 0
        ui = globals.ui
        scheme = False
        start_distance = float(ui.lineEdit.text())
        price = 0
        for p in globals.worker.symbol_info:
            if p['symbol'] == symbol:
                price = p['last_price']
            elif price == 0:
                return []
                if ui.lineEdit_startdistance.text() != '':
                    start_distance = float(ui.lineEdit_startdistance.text())
                    for i in None if orders_clicks.orders in globals.contract_schemes else range(0, no_orders):
                        if scheme:
                            qty = float(globals.contract_schemes[orders_clicks.orders][i])
                        else:
                            qty = float(contract_clicks.no)
                            if dir == 'Buy':
                                price = -start_distance + float(price) - float(ui.lineEdit.text()) * i
                                if liqprice is None or price > liqprice:
                                    volume = volume + price * qty
                                    total_qty = total_qty + qty
                                elif not liqprice is None:
                                    if price < liqprice:
                                        volume = volume + price * qty
                                        total_qty = total_qty + qty
                                    else:
                                        return [
                                            volume,
                                            total_qty]

    
    def show_average_price(self):
        ui = globals.ui
        if symbol_clicks.symbol == '':
            ui.label_liq_price.setText('')
            return None
        total_value_buy = None
        total_qty_buy = 0
        total_value_sell = 0
        total_qty_sell = 0
        symbol = symbol_clicks.symbol + 'USDT'
        for p in globals.worker.posdata:
            if symbol == p[0]:
                price = float(p[2])
                qty = p[4]
                side = p[6]
                if side == 'Buy':
                    total_value_buy = total_value_buy + qty * price
                    total_qty_buy = total_qty_buy + qty
                    continue
                    total_value_sell = total_value_sell + qty * price
                    total_qty_sell = total_qty_sell + qty
                    continue
                    for o in globals.worker.data:
                        if o[0] == symbol or o[6] == 'Buy':
                            total_value_buy = total_value_buy + o[4] * float(o[2])
                            total_qty_buy = total_qty_buy + o[4]
                        else:
                            total_value_sell = total_value_sell + o[4] * float(o[2])
                            total_qty_sell = total_qty_sell + o[4]
                    if total_value_buy == 0 or total_value_sell == 0 or total_qty_buy == total_qty_sell:
                        ui.label_avg_price.setText('None')
                    elif total_qty_buy > total_qty_sell:
                        avg_price = total_value_buy / total_qty_buy
                    else:
                        avg_price = total_value_sell / total_qty_sell
        ui.label_avg_price.setText('{:.2f}'.format(avg_price))

    
    def close_position_handler(self, symbol, size, side):
        ui = globals.ui
        result = { }
    # WARNING: Decompyle incomplete

    
    def end_of_order(self):
        globals.order_running = False
        self.show_average_price()
        ui = globals.ui
        if globals.set_statusbar != '':
            ui.statusbar.showMessage(globals.set_statusbar)
            globals.set_statusbar = ''
            return None
        if None.finished_error:
            globals.order_running = True
            msg = QMessageBox()
            msg.setIcon(QMessageBox.Critical)
            msg.setText('Too many errors, probably clock is not synchronized, press ok when you have done that!')
            msg.setWindowTitle('Error')
            msg.exec()
            globals.order_running = True
            return None
        model = None(globals.worker.data, [
            'Symbol',
            'Time',
            'Price',
            'Current Price',
            'Orig Qty',
            'Executed Qty',
            'Side',
            'Type',
            'Trigger'], False)
        ui = globals.ui
        ui.tableView.setModel(model)
        verticalHeader = ui.tableView.verticalHeader()
        verticalHeader.setSectionResizeMode(QHeaderView.Fixed)
        verticalHeader.setDefaultSectionSize(15)
        if globals.order_resize_happened and len(model._data) > 0:
            ui.tableView.resizeColumnsToContents()
            globals.order_resize_happened = True
            ui.label_total_buys.setText(str(globals.worker.totalordersize_buy))
            ui.label_total_sells.setText(str(globals.worker.totalordersize_sell))
            model = TableModel(globals.worker.posdata, [
                'Symbol',
                'Time',
                'Price',
                'Current Price',
                'Qty',
                'Liq. Price',
                'Type',
                'Leverage',
                'Button'], True)
            ui.tableView_positions.setModel(model)
            verticalHeader = ui.tableView_positions.verticalHeader()
            verticalHeader.setSectionResizeMode(QHeaderView.Fixed)
            verticalHeader.setDefaultSectionSize(15)
            if globals.position_resize_happened and len(model._data) > 0:
                ui.tableView_positions.resizeColumnsToContents()
                globals.position_resize_happened = True
                for r in range(len(model._data)):
                    close = QPushButton('Close')
                    ui.tableView_positions.setIndexWidget(model.index(r, 8), close)
                    close.clicked.connect(partial(self.close_position_handler, model._data[r][0], model._data[r][4], model._data[r][6]))
                return None

    
    def order_validation(self, showmessage):
        ui = globals.ui
        if symbol_clicks.symbol == '':
            if showmessage:
                ui.statusbar.showMessage('You did not specify symbol')
                return False
            if None.lineEdit.text() == '':
                if showmessage:
                    ui.statusbar.showMessage('You did not specify interval')
                    return False
                if None.no == '':
                    if showmessage:
                        ui.statusbar.showMessage('You did not specify the number of contracts')
                        return False
                    return None

    
    def buy_long(self):
        ui = globals.ui
        ui.statusbar.showMessage('trying to open longs')
        if not self.order_validation(True):
            return None
        start_distance = None(ui.lineEdit.text())
        if ui.lineEdit_startdistance.text() != '':
            start_distance = float(ui.lineEdit_startdistance.text())
            sym = symbol_clicks.symbol.split(':')
            if symbol_clicks.symbol in globals.ib.price:
                price = globals.ib.price[symbol_clicks.symbol]
            else:
                price = 0
                price = 159
            if price == 0:
                ui.statusbar.showMessage('could not open long, could not get last traded price')
                return None
            good = None
            error = ''
            scheme = False
    # WARNING: Decompyle incomplete

    
    def buy_short(self):
        ui = globals.ui
        ui.statusbar.showMessage('trying to open shorts')
        if not self.order_validation(True):
            return None
        start_distance = None(ui.lineEdit.text())
        if ui.lineEdit_startdistance.text() != '':
            start_distance = float(ui.lineEdit_startdistance.text())
            sym = symbol_clicks.symbol.split(':')
            if symbol_clicks.symbol in globals.ib.price:
                price = globals.ib.price[symbol_clicks.symbol]
            else:
                price = 0
                price = 159
            if price == 0:
                ui.statusbar.showMessage('could not open short, could not get last traded price')
                return None
            good = None
            error = ''
            scheme = False
    # WARNING: Decompyle incomplete

    
    def cancel_all_orders(self):
        ui = globals.ui
        if symbol_clicks.symbol == '':
            ui.statusbar.showMessage('You did not specify symbol')
            return None
        s = None.symbol.split(':')
        r = { }
    # WARNING: Decompyle incomplete

    
    def close_positions(self):
        ui = globals.ui
        if symbol_clicks.symbol == '':
            ui.statusbar.showMessage('You did not specify symbol')
            return None
        if None.lineEdit_distance.text() == '':
            ui.statusbar.showMessage('You did not specify interval')
            return None
        symbol = None.symbol
        if symbol in globals.ib.price2:
            (ask_price, bid_price) = globals.ib.price2[symbol]
    # WARNING: Decompyle incomplete

    
    def change_intended_dir(self):
        ui = globals.ui
        if ui.pushButton_dir.text() == 'Neutral dir.':
            ui.pushButton_dir.setText('Buy dir.')
        elif ui.pushButton_dir.text() == 'Buy dir.':
            ui.pushButton_dir.setText('Sell dir.')
        elif ui.pushButton_dir.text() == 'Sell dir.':
            ui.pushButton_dir.setText('Neutral dir.')
            return None


