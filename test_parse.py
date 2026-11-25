import sys
import os
sys.path.append(os.getcwd())
from services.log_normalizer import parse_generic
msg = "LOG001,2026-08-15 09:14:22,Critical,Authentication,192.168.1.105,10.0.0.1,TCP,Denied,FortiGate-FW-02,Multiple failed password attempts detected within 30 seconds."
print(parse_generic(msg))
