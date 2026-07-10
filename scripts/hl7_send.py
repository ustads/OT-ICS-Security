# send_hl7.py — kirim pesan HL7 v2 via MLLP
import socket

HOST, PORT = "10.10.20.102", 6661
VT, FS, CR = b"\x0b", b"\x1c", b"\x0d"   # frame MLLP

hl7 = (
    "MSH|^~\\&|LAB|HOSPITAL|EHR|HOSPITAL|20260710120000||ORU^R01|MSG001|P|2.5\r"
    "PID|1||RS-12345||SANTOSO^BUDI||19800515|M\r"
    "OBR|1||LAB001|CBC^Complete Blood Count\r"
    "OBX|1|NM|K^Potassium||5.8|mmol/L|3.5-5.1|H\r"
)

msg = VT + hl7.encode() + FS + CR
with socket.create_connection((HOST, PORT), timeout=5) as s:
    s.sendall(msg)
    print("ACK:", s.recv(4096).decode(errors="replace"))
