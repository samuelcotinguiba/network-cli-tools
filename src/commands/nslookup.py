import socket
from utils.validators import is_valid_target
from ui.display import display_nslookup_results, display_error, show_spinner

def perform_nslookup(hostname):
    """Executa consulta DNS completa"""
    if not is_valid_target(hostname):
        display_error("Hostname ou IP inválido")
        return
    
    results = {}
    
    with show_spinner(f"Consultando DNS para {hostname}..."):
        try:
            # Endereço IPv4
            ip_address = socket.gethostbyname(hostname)
            results['IPv4 Principal'] = ip_address
            
            # Obter todos os endereços IP
            try:
                addr_info = socket.getaddrinfo(hostname, None)
                ips = list(set([addr[4][0] for addr in addr_info if ':' not in addr[4][0]]))  # Apenas IPv4
                if len(ips) > 1:
                    results['Todos os IPv4'] = ips
            except:
                pass
            
            # Reverse DNS
            try:
                reverse = socket.gethostbyaddr(ip_address)
                results['Hostname Reverso'] = reverse[0]
                if len(reverse[1]) > 0:
                    results['Aliases'] = reverse[1]
            except:
                pass
            
            # Informações adicionais
            try:
                fqdn = socket.getfqdn(hostname)
                if fqdn != hostname:
                    results['FQDN'] = fqdn
            except:
                pass
            
            display_nslookup_results(hostname, results)
            
        except socket.gaierror:
            display_error(f"Não foi possível resolver o hostname: {hostname}")
        except Exception as e:
            display_error(f"Erro ao executar nslookup: {str(e)}")