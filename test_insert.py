import sys
sys.path.append('.')
from utils.database import execute_insert
from utils.auth import hash_password
hashed_pw = hash_password('password123')
res = execute_insert("""
    INSERT INTO users (username, email, password_hash, role_id, status) 
    VALUES (?, ?, ?, ?, 'Active')
""", ('test_debug2', 'debug2@test.com', hashed_pw, 3))
print('Insert result:', res)
