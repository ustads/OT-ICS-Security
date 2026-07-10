"""Simple BACnet simulator placeholder for HVAC (operating room).
This script is an illustrative placeholder — for real BACnet simulation use a proper BAC stack (e.g., bacpypes).
"""

import time
import logging

logging.basicConfig(level=logging.INFO)

class HVACSimulator:
    def __init__(self, device_id=1001):
        self.device_id = device_id
        self.temperature = 21.0
        self.mode = 'AUTO'

    def step(self):
        # Simulate small fluctuations
        self.temperature += 0.1 if self.mode == 'HEAT' else -0.05
        logging.info("HVAC[%s] temperature=%.2f mode=%s", self.device_id, self.temperature, self.mode)

    def set_mode(self, mode):
        self.mode = mode
        logging.info("HVAC[%s] set mode=%s", self.device_id, self.mode)

if __name__ == '__main__':
    sim = HVACSimulator()
    for _ in range(10):
        sim.step()
        time.sleep(1)
