cat > ~/isolation_room.st << 'EOF'
PROGRAM main
  VAR
    pressure_sensor AT %QW100 : INT;
    exhaust_fan AT %QX0.0 : BOOL;
    alarm AT %QX0.1 : BOOL;
  END_VAR
  IF pressure_sensor > 0 THEN
    exhaust_fan := TRUE;
    alarm := TRUE;
  ELSE
    exhaust_fan := FALSE;
    alarm := FALSE;
  END_IF;
END_PROGRAM

CONFIGURATION Config0
  RESOURCE Res0 ON PLC
    TASK task0(INTERVAL := T#100ms, PRIORITY := 0);
    PROGRAM instance0 WITH task0 : main;
  END_RESOURCE
END_CONFIGURATION
EOF
