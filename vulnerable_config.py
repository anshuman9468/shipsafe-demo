import yaml
import jwt
import os

def parse_config(yaml_string):
    # DANGEROUS: Unsafe YAML deserialization
    # Using yaml.load instead of yaml.safe_load can execute arbitrary Python code
    return yaml.load(yaml_string, Loader=yaml.Loader)

def create_auth_token(user_id):
    # DANGEROUS: Weak JWT Secret
    # Using a weak, easily guessable secret for JWT signing
    secret = "secret123"
    encoded = jwt.encode({"user_id": user_id}, secret, algorithm="HS256")
    return encoded

def write_sensitive_log(message):
    # DANGEROUS: Insecure File Permissions
    # Creates a file with world-writable and world-readable permissions (0o777)
    # allowing anyone on the system to read or modify the logs
    log_file = "/tmp/app_security.log"
    with open(log_file, "a") as f:
        f.write(message + "\n")
    os.chmod(log_file, 0o777)

def main():
    malicious_yaml = "!!python/object/apply:os.system ['echo \"Pwned\"']"
    print("Parsing YAML...")
    try:
        parse_config(malicious_yaml)
    except Exception as e:
        print(f"Error parsing YAML: {e}")
        
    token = create_auth_token("admin")
    print(f"Generated insecure token: {token}")
    
    write_sensitive_log("Admin logged in successfully.")
    print("Sensitive log written with 0o777 permissions.")

if __name__ == "__main__":
    main()
