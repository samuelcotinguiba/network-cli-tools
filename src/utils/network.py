import socket
import platform
import subprocess
import re

def resolve_hostname(hostname):
    """Resolve hostname para endereço IP"""
    try:
        return socket.gethostbyname(hostname)
    except socket.gaierror:
        return None

def get_hostname_from_ip(ip):
    """Obtém hostname a partir de um IP"""
    try:
        return socket.gethostbyaddr(ip)[0]
    except (socket.herror, socket.gaierror):
        return ip

def get_system():
    """Retorna o sistema operacional"""
    return platform.system().lower()

def check_connectivity(hostname):
    """Função legada - mantida para compatibilidade"""
    try:
        socket.gethostbyname(hostname)
        return True
    except socket.error:
        return False

def parse_ping_output(output):
    """Parseia a saída do comando ping"""
    result = {
        'packets_sent': 0,
        'packets_received': 0,
        'packet_loss': '0%',
        'min_time': 'N/A',
        'avg_time': 'N/A',
        'max_time': 'N/A'
    }
    
    system = get_system()
    
    try:
        if 'darwin' in system or 'linux' in system:
            # Parse para macOS/Linux
            packets_match = re.search(r'(\d+) packets transmitted, (\d+).*received', output)
            if packets_match:
                result['packets_sent'] = packets_match.group(1)
                result['packets_received'] = packets_match.group(2)
            
            loss_match = re.search(r'([\d.]+)% packet loss', output)
            if loss_match:
                result['packet_loss'] = f"{loss_match.group(1)}%"
            
            time_match = re.search(r'min/avg/max[^=]*= ([\d.]+)/([\d.]+)/([\d.]+)', output)
            if time_match:
                result['min_time'] = f"{time_match.group(1)} ms"
                result['avg_time'] = f"{time_match.group(2)} ms"
                result['max_time'] = f"{time_match.group(3)} ms"
        
        elif 'windows' in system:
            # Parse para Windows
            packets_match = re.search(r'Packets: Sent = (\d+), Received = (\d+)', output)
            if packets_match:
                result['packets_sent'] = packets_match.group(1)
                result['packets_received'] = packets_match.group(2)
            
            loss_match = re.search(r'\((\d+)% loss\)', output)
            if loss_match:
                result['packet_loss'] = f"{loss_match.group(1)}%"
            
            time_match = re.search(r'Minimum = (\d+)ms, Maximum = (\d+)ms, Average = (\d+)ms', output)
            if time_match:
                result['min_time'] = f"{time_match.group(1)} ms"
                result['max_time'] = f"{time_match.group(2)} ms"
                result['avg_time'] = f"{time_match.group(3)} ms"
    
    except Exception:
        pass
    
    return result

def parse_traceroute_output(output):
    """Parseia a saída do comando traceroute"""
    hops = []
    lines = output.split('\n')
    
    for line in lines:
        # Match para formato: "1  router.local (192.168.1.1)  1.234 ms"
        match = re.search(r'^\s*(\d+)\s+([^(]+?)\s*(?:\(([^)]+)\))?\s+([\d.]+)\s*ms', line)
        if match:
            hop_num = match.group(1)
            hostname = match.group(2).strip()
            ip = match.group(3) if match.group(3) else hostname
            time = match.group(4)
            
            hops.append({
                'hop': hop_num,
                'host': f"{hostname} ({ip})" if ip != hostname else hostname,
                'time': f"{time} ms"
            })
    
    return hops