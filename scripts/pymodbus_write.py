# Safe example: pymodbus script to write a single register
# WARNING: Run only in an isolated lab environment with permission.

from pymodbus.client.sync import ModbusTcpClient

HOST = '10.10.20.10'
PORT = 502
UNIT = 1
ADDRESS = 40001  # Modbus address (example)
VALUE = 1

if __name__ == '__main__':
    client = ModbusTcpClient(HOST, port=PORT)
    if client.connect():
        print(f'Connected to {HOST}:{PORT}')
        # Write single holding register (function 6)
        result = client.write_register(ADDRESS, VALUE, unit=UNIT)
        print('Result:', result)
        client.close()
    else:
        print('Failed to connect — ensure this is run in the isolated lab')
