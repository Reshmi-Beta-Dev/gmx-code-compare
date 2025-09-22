
from basicclasses import orders_clicks, symbol_clicks, contract_clicks, TableModel
import globals
from PyQt5.QtWidgets import QHeaderView, QPushButton
from functools import partial
from pybit import HTTP, exceptions, requests

class Perpetual:
    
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

    
    def show_liquadation_price(self):
        ui = globals.ui
        valid = self.order_validation(False)
        if symbol_clicks.symbol == '':
            ui.label_liq_price.setText('')
            return None
        Leverage = None(ui.comboBox.currentText()[0:-1])
        Contracts = 0
        symbol = symbol_clicks.symbol + 'USDT'
        qty = 0
        side = ''
        price = 0
        liqprice = None
        for p in globals.worker.posdata:
            if symbol == p[0]:
                price = float(p[2])
                qty = p[4]
                side = p[6]
                liqprice = float(p[5])
            else:
                MaintainanceMarginRate = 0.01
                MaintainanceMarginRate = float(globals.config['BybitAccount']['MaintainanceMarginRate' + symbol_clicks.symbol.upper()]) / 100
                avr_entry_price = price
                f = []
                future_side = side
                if ui.pushButton_useneworder.isChecked():
                    if ui.pushButton_dir.text() == 'Neutral dir.':
                        if qty == 0:
                            f = [
                                0,
                                0]
                        elif valid:
                            f = self.get_forefast(side, symbol, liqprice)
                            future_side = side
                            if ui.pushButton_dir.text() == 'Buy dir.':
                                if valid:
                                    f = self.get_forefast('Buy', symbol, liqprice)
                                    future_side = 'Buy'
                                    if ui.pushButton_dir.text() == 'Sell dir.':
                                        if valid:
                                            f = self.get_forefast('Sell', symbol, liqprice)
                                            future_side = 'Sell'
                                        elif ui.pushButton_dir.text() == 'Buy dir.':
                                            future_side = 'Buy'
                                            if ui.pushButton_dir.text() == 'Sell dir.':
                                                future_side = 'Sell'
                                                if f == []:
                                                    f = [
                                                        0,
                                                        0]
                                                    buy_order_volume = 0
                                                    buy_order_qty = 0
                                                    sell_order_volume = 0
                                                    sell_order_qty = 0
                                                    for o in globals.worker.data:
                                                        if o[0] == symbol or o[6] == 'Buy':
                                                            if liqprice is None or float(o[2]) > liqprice:
                                                                buy_order_volume = buy_order_volume + o[4] * float(o[2])
                                                                buy_order_qty = buy_order_qty + o[4]
                                                            elif not liqprice is None:
                                                                if float(o[2]) < liqprice:
                                                                    sell_order_volume = sell_order_volume + o[4] * float(o[2])
                                                                    sell_order_qty = sell_order_qty + o[4]
                                                                elif side == 'Buy':
                                                                    final_qty = qty * price
                                                                else:
                                                                    final_qty = -qty * price
                                                                    if future_side == 'Buy':
                                                                        final_qty = final_qty + f[0]
                                                                    else:
                                                                        final_qty = final_qty - f[0]
                                                                        final_qty = final_qty + buy_order_volume - sell_order_volume
                                                                if side == 'Buy' and qty > 0 and final_qty < 0:
                                                                    ui.label_liq_price.setText('all closed, change of dir')
                                                                    return None
                                                                if None == 'Sell' and qty > 0 and final_qty > 0:
                                                                    ui.label_liq_price.setText('all closed, change of dir')
                                                                    return None
                                                                if None == 'Buy':
                                                                    if future_side != side:
                                                                        qty = 0
                                                                        if qty == 0:
                                                                            price = 1
                                                                            if qty + buy_order_qty + f[1] == 0:
                                                                                ui.label_liq_price.setText('')
                                                                                return None
                                                                            avr_entry_price = (None * price + buy_order_volume + f[0]) / (qty + buy_order_qty + f[1])
                                                                            liq_price = avr_entry_price * ((1 - 1 / Leverage) + MaintainanceMarginRate)
                                                                        elif future_side != side:
                                                                            qty = 0
                                                                            if qty == 0:
                                                                                price = 1
                                                                                if qty * price + sell_order_qty + f[1] == 0:
                                                                                    ui.label_liq_price.setText('')
                                                                                    return None
                                                                                avr_entry_price = (None * price + sell_order_volume + f[0]) / (qty + sell_order_qty + f[1])
                                                                                liq_price = avr_entry_price * (1 + 1 / Leverage - MaintainanceMarginRate)
                                                                                if valid and ui.pushButton_useneworder.isChecked():
                                                                                    ui.label_liq_price.setText('{:.2f}'.format(liq_price))
                                                                                else:
                                                                                    ui.label_liq_price.setText('basic ' + '{:.2f}'.format(liq_price))
                                                                                    return None

    
    def close_position_handler(self, symbol, size, side):
        ui = globals.ui
    # WARNING: Decompyle incomplete

    
    def end_of_order(self):
        globals.order_running = False
        self.show_liquadation_price()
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
