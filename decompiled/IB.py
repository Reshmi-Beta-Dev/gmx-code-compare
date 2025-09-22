
import time
from ibapi.common import TickerId, OrderId, TickAttribLast, TickAttribBidAsk
from ibapi.client import EClient
from ibapi.order_condition import PriceCondition
from ibapi.order_state import OrderState
from ibapi.wrapper import EWrapper
from ibapi.order import Order
from ibapi.contract import Contract, ContractDetails
import pickle

class IBWrapper(EClient, EWrapper):
    
    def __init__(self):
        EClient.__init__(self, self)
        self.counter = 0
        data = {
            'orderId': 1 }
        self.submissiontime = { }
    # WARNING: Decompyle incomplete

    
    def __del__(self):
        data = {
            'orderId': self.orderId,
            'submissiontime': self.submissiontime }
        with open('ib.pickle', 'wb') as handle:
            pickle.dump(data, handle, pickle.HIGHEST_PROTOCOL, **('protocol',))
            None(None, None, None)
    # WARNING: Decompyle incomplete

    
    def getOpenOrders(self):
        if self.open_orders_processing:
            return None
        self.openOrders = None
        self.open_orders_finished = False
        self.open_orders_processing = True
        self.reqOpenOrders()

    
    def openOrder(self = None, orderId = None, contract = None, order = None, orderState = None):
        super().openOrder(orderId, contract, order, orderState)
        None({
            'time': self.openOrders.append,
            'state': t if orderId not in self.submissiontime else orderState.status,
            'symbol': contract.symbol,
            'id': orderId,
            'action': order.action,
            'order_type': order.orderType,
            'qty': order.totalQuantity,
            'status': order.totalQuantity,
            'price': order.lmtPrice,
            'AuxPrice': order.auxPrice })

    
    def openOrderEnd(self = None):
        super().openOrderEnd()
        self.open_orders_finished = True
        self.open_orders_processing = False
        self.open_prders_lastknown = self.openOrders
        print('OpenOrderEnd')

    
    def orderStatus(self = None, orderId = None, status = None, filled = None, remaining = None, avgFillPrice = None, permId = None, parentId = None, lastFillPrice = None, clientId = None, whyHeld = None, mktCapPrice = ({
        'orderId': OrderId,
        'status': str,
        'filled': float,
        'remaining': float,
        'avgFillPrice': float,
        'permId': int,
        'parentId': int,
        'lastFillPrice': float,
        'clientId': int,
        'whyHeld': str,
        'mktCapPrice': float },)):
        super().orderStatus(orderId, status, filled, remaining, avgFillPrice, permId, parentId, lastFillPrice, clientId, whyHeld, mktCapPrice)
        if status == 'Submitted' and orderId not in self.submissiontime:
            t = time.localtime()
            current_time = time.strftime('%m/%d/%Y %H:%M:%S', t)
            self.submissiontime[orderId] = current_time
            print('OrderStatus. Id:', orderId, 'Status:', status, 'Filled:', filled, 'Remaining:', remaining, 'AvgFillPrice:', avgFillPrice, 'PermId:', permId, 'ParentId:', parentId, 'LastFillPrice:', lastFillPrice, 'ClientId:', clientId, 'WhyHeld:', whyHeld, 'MktCapPrice:', mktCapPrice)
            return None

    
    def connectAck(self):
        print('connectAct')

    
    def tickByTickAllLast(self = None, reqId = None, tickType = None, time = None, price = None, size = None, tickAttribLast = None, exchange = None, specialConditions = None):
        super().tickByTickAllLast(reqId, tickType, time, price, size, tickAttribLast, exchange, specialConditions)
        if tickType == 1:
            self.price[self.reqidtosymbol[reqId]] = price
            return None

    
    def tickByTickBidAsk(self = None, reqId = None, time = None, bidPrice = None, askPrice = None, bidSize = None, askSize = None, tickAttribBidAsk = None):
        super().tickByTickBidAsk(reqId, time, bidPrice, askPrice, bidSize, askSize, tickAttribBidAsk)
        self.price2[self.reqidtosymbol[reqId - 1000]] = [
            bidPrice,
            askPrice]

    
    def placeMarketOrderExistingPosition(self = None, sym = None, buy = None, quantity = {
        'sym': str,
        'buy': bool }):
        order = Order()
        if buy:
            order.action = 'BUY'
        else:
            order.action = 'SELL'
            order.totalQuantity = quantity
        order.orderType = 'MKT'
        order.tif = 'GTC'
        order.eTradeOnly = False
        order.firmQuoteOnly = False
        order.lmtPrice = 10
        contract = self.symboltocontract[sym]
        order.orderId = self.orderId
        self.orderId = self.orderId + 1
        print(order.orderId)
        self.placeOrder(order.orderId, contract, order)

    
    def placeLimitOrder(self, sym = None, buy = None, limitprice = None, quantity = (0,), pricecond = {
        'sym': str,
        'buy': bool }):
        order = Order()
        if buy:
            order.action = 'BUY'
        else:
            order.action = 'SELL'
            order.totalQuantity = quantity
        order.orderType = 'LMT'
        order.tif = 'GTC'
        order.eTradeOnly = False
        order.firmQuoteOnly = False
        order.lmtPrice = limitprice
        contract = self.symboltocontract[sym]
        if pricecond != 0:
            order.conditions.append(PriceCondition(PriceCondition.TriggerMethodEnum.Default, self.contractids[sym], contract.exchange, buy, pricecond))
            order.orderId = self.orderId
            self.orderId = self.orderId + 1
            print(order.orderId)
            self.placeOrder(order.orderId, contract, order)
            return None

    
    def contractDetails(self = None, reqId = None, contractDetails = None):
        super().contractDetails(reqId, contractDetails)
        sym = self.reqidtosymbol[reqId].split(':')
        self.contractids[sym[2]] = contractDetails.contract.conId
        print('got contractid')

    
    def error(self = None, reqId = None, errorCode = None, errorString = None):
        super().error(reqId, errorCode, errorString)
        print('Error. Id:', reqId, 'Code:', errorCode, 'Msg:', errorString)
        self.counter = self.counter + 1
        if self.counter == 5 and 0:
            order = Order()
            order.action = 'BUY'
            order.totalQuantity = 100
            order.orderType = 'MKT'
            order.lmtPrice = 10
            order.tif = 'GTC'
            order.eTradeOnly = False
            order.firmQuoteOnly = False
            contract = Contract()
            contract.symbol = 'AAPL'
            contract.secType = 'STK'
            contract.exchange = 'SMART'
            contract.currency = 'USD'
            orderId = 8
            order.orderId = orderId
            self.placeOrder(orderId, contract, order)
            return None

    
    def position(self = None, account = None, contract = None, position = None, avgCost = None):
        '''This event returns real-time positions for all accounts in
        response to the reqPositions() method.'''
        super().position(account, contract, position, avgCost)
        None(print, 'Position.', 'Account:', account, 'Symbol:', contract.symbol, 'SecType:', contract.secType, 'Currency:', contract.currency if position == 0 else 'Position:', position, 'Avg cost:', avgCost)

    
    def positionEnd(self = None):
        super().positionEnd()
        print('PositionEnd')

    __classcell__ = None

