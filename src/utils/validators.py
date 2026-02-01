import re
import socket

def is_valid_hostname(hostname):
    """Valida se o hostname é válido"""
    if not hostname or len(hostname) > 255:
        return False
    
    # Remove ponto final se existir
    if hostname[-1] == ".":
        hostname = hostname[:-1]
    
    # Pattern para validar hostname
    allowed = re.compile(r"^(?!-)[A-Z\d-]{1,63}(?<!-)$", re.IGNORECASE)
    return all(allowed.match(x) for x in hostname.split("."))

def is_valid_ip(ip):
    """Valida se o IP é válido (IPv4 ou IPv6)"""
    # Validação IPv4 simples
    parts = ip.split('.')
    if len(parts) == 4:
        try:
            return all(0 <= int(part) <= 255 for part in parts if part.isdigit())
        except ValueError:
            pass
    
    # Tentar validação com socket para IPv4 e IPv6
    try:
        socket.inet_pton(socket.AF_INET, ip)
        return True
    except socket.error:
        try:
            socket.inet_pton(socket.AF_INET6, ip)
            return True
        except socket.error:
            return False

def is_valid_target(target):
    """Valida se o alvo é um hostname ou IP válido"""
    return is_valid_hostname(target) or is_valid_ip(target)

def validate_input(address):
    """Função legada - mantida para compatibilidade"""
    if is_valid_ip(address):
        return True, "Valid IP address."
    elif is_valid_hostname(address):
        return True, "Valid hostname."
    else:
        return False, "Invalid input: must be a valid IP address or hostname."