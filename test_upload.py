import sys
import os
sys.path.append(os.getcwd())
import db
from services import log_collector, log_normalizer

content = "Sep 22 23:20:00 test-host sshd[123]: Failed password for invalid user admin from 192.168.1.100 port 22 ssh2\n"
ids = log_collector.collect_from_file(content, 1)
print(f"Collected raw logs: {ids}")
imported = log_normalizer.normalize_pending()
print(f"Normalized: {imported}")
