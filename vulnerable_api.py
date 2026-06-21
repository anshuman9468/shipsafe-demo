import sqlite3

def authenticate_user(username, password):
    # DANGEROUS: SQL Injection vulnerability
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    query = f"SELECT * FROM users WHERE username = '{username}' AND password = '{password}'"
    cursor.execute(query)
    user = cursor.fetchone()
    conn.close()
    return user

def process_data(data):
    # DANGEROUS: Command Injection vulnerability
    import os
    os.system(f"echo {data} >> log.txt")

# DANGEROUS: Hardcoded secrets
AWS_ACCESS_KEY_ID = "AKIAIOSFODNN7EXAMPLE"
AWS_SECRET_ACCESS_KEY = "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY"

def main():
    print(authenticate_user("admin", "' OR '1'='1"))
    process_data("hello; ls -la")

if __name__ == "__main__":
    main()
