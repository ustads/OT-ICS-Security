cat > ~/bacnet_scan.py << 'EOF'
#!/usr/bin/env python3
import asyncio
import BAC0

async def main():
    # koneksi async
    bacnet = await BAC0.start(ip='127.0.0.1/32', port=47809)
    await asyncio.sleep(2)

    print("\n=== DISCOVERY: Who-Is ===")
    bacnet.whois()
    await asyncio.sleep(2)
    print("Device ditemukan:", bacnet.devices)

    print("\n=== MEMBACA HVAC ruang operasi ===")
    target = '127.0.0.1:47808'
    try:
        p = await bacnet.read(f'{target} analogValue 1 presentValue')
        print(f"  Tekanan ruang (AV1) = {p} Pa")
        t = await bacnet.read(f'{target} analogValue 2 presentValue')
        print(f"  Suhu setpoint (AV2) = {t} C")
        f = await bacnet.read(f'{target} binaryValue 1 presentValue')
        print(f"  Supply fan (BV1)    = {f}")
    except Exception as e:
        print("  Error baca:", e)

    await bacnet.disconnect()

asyncio.run(main())
EOF
python3 ~/bacnet_scan.py
