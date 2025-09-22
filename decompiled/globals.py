# uncompyle6 version 3.9.2
# Python bytecode version base 3.9.0 (3425)
# Decompiled from: Python 3.9.13 (tags/v3.9.13:6de2ca5, May 17 2022, 16:36:42) [MSC v.1929 64 bit (AMD64)]
# Embedded file name: globals.py

import configparser

# Minimal globals expected by compiled entrypoint
config = configparser.ConfigParser()
config.read('Config.ini')

ui = None
broker = None
session = None
ib = None

symbols = []
contract_schemes = {}

set_statusbar = ''

order_running = False
order_resize_happened = False
position_resize_happened = False
finished_error = False
closing_order_id = 0
worker = None