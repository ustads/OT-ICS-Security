# HL7 MLLP sender example (very small)
# WARNING: Use only in an isolated lab. This sends a raw HL7 message over TCP.

import socket

MLLP_START = b"\x0b"
MLLP_END = b"\x1c\x0d"

HL7_MSG = (
    "MSH|^~\\&|LAB|HOSP|EHR|HOSP|20260710||ORU^R01|12345|P|2.3\r"
    "PID|1||123456^^^HOSP^MR||Doe^John||19800101|M||C|123 Main St^^Metropolis||555-0100|||S||123-45-6789\r"
    "OBR|1|1001||TEST^Test Result||20260710|||||||||Dr^Who\r"
    "OBX|1|ST|TEST^Test Result||Negative|||||F\r"
)

HOST = '10.10.20.30'
PORT = 2575  # example MLLP listen port

if __name__ == '__main__':
    with socket.create_connection((HOST, PORT), timeout=5) as s:
        payload = MLLP_START + HL7_MSG.encode('utf-8') + MLLP_END
        s.sendall(payload)
        # read ack (simple)
        resp = s.recv(4096)
        print('Received:', resp)
