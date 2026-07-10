--8<--
Berikut contoh program ladder/ST sederhana untuk OpenPLC yang mensimulasikan kontrol tekanan ruang isolasi.

Catatan: ini contoh ringkas & hanya untuk tujuan lab. Sesuaikan dengan runtime OpenPLC.
--8<--

PROGRAM IsolationRoom
VAR
    pressure   : REAL;    // tekanan saat ini (simulated)
    setpoint   : REAL := 1.0; // target tekanan (kPa)
    pump_on    : BOOL;
END_VAR

// Simple proportional control (simulated)
pressure := pressure + (REAL_TO_DINT((TO_REAL(pump_on)*0.1) - 0.05));

IF pressure < setpoint THEN
    pump_on := TRUE;
ELSE
    pump_on := FALSE;
END_IF;

// Output mapping (platform-specific)
// %QX0.0 := pump_on;
--8<--
