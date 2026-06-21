import hashlib
import random

def create_user_password_hash(password):
    # DANGEROUS: Using MD5 for password hashing is highly insecure
    m = hashlib.md5()
    m.update(password.encode('utf-8'))
    return m.hexdigest()

def generate_session_token():
    # DANGEROUS: random module is not cryptographically secure
    return str(random.randint(100000, 999999))

def process_xml_data(xml_string):
    # DANGEROUS: XXE (XML External Entity) vulnerability (simulated)
    import xml.etree.ElementTree as ET
    from io import StringIO
    # In real scenarios parsing untrusted XML can lead to XXE attacks
    tree = ET.parse(StringIO(xml_string))
    return tree.getroot().tag

def main():
    print(f"Password hash: {create_user_password_hash('my_secret_password')}")
    print(f"Session token: {generate_session_token()}")

if __name__ == "__main__":
    main()
