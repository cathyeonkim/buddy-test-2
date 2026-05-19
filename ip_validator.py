def is_valid_ipv4(ip):
    parts = ip.split('.')
    if len(parts) != 4:
        return False
    
    for part in parts:
        if not part.isdigit():
            return False
        num = int(part)
        if num < 0 or num > 255:
            return False
            
    return True

if __name__ == "__main__":
    print(is_valid_ipv4("192.168.0.1"))   # True
    print(is_valid_ipv4("999.1.1.1"))     # False