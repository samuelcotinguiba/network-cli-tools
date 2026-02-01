import sys
import time
import threading

# Cores ANSI
class Colors:
    RESET = '\033[0m'
    BOLD = '\033[1m'
    RED = '\033[91m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    WHITE = '\033[97m'

class Spinner:
    """Spinner simples para operações demoradas"""
    def __init__(self, message="Processando..."):
        self.message = message
        self.running = False
        self.thread = None
    
    def __enter__(self):
        self.running = True
        self.thread = threading.Thread(target=self._spin)
        self.thread.start()
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        self.running = False
        if self.thread:
            self.thread.join()
        sys.stdout.write('\r' + ' ' * (len(self.message) + 10) + '\r')
        sys.stdout.flush()
    
    def _spin(self):
        chars = ['⠋', '⠙', '⠹', '⠸', '⠼', '⠴', '⠦', '⠧', '⠇', '⠏']
        idx = 0
        while self.running:
            sys.stdout.write(f'\r{Colors.CYAN}{chars[idx % len(chars)]} {self.message}{Colors.RESET}')
            sys.stdout.flush()
            idx += 1
            time.sleep(0.1)

def display_result(title, data, style="green"):
    """Exibe resultado em um painel formatado"""
    color = Colors.GREEN if style == "green" else Colors.BLUE
    print(f"\n{color}{Colors.BOLD}╔══════════════════════════════════════════════════════════╗{Colors.RESET}")
    print(f"{color}{Colors.BOLD}║ {title:^56} ║{Colors.RESET}")
    print(f"{color}{Colors.BOLD}╚══════════════════════════════════════════════════════════╝{Colors.RESET}")
    print(data)

def display_error(message):
    """Exibe mensagem de erro"""
    print(f"\n{Colors.RED}{Colors.BOLD}❌ Erro:{Colors.RESET} {message}")

def display_success(message):
    """Exibe mensagem de sucesso"""
    print(f"\n{Colors.GREEN}{Colors.BOLD}✅ {message}{Colors.RESET}")

def display_info(message):
    """Exibe mensagem informativa"""
    print(f"{Colors.BLUE}{Colors.BOLD}ℹ️  {message}{Colors.RESET}")

def display_ping_results(results):
    """Exibe resultados do ping em formato de tabela"""
    print(f"\n{Colors.GREEN}{Colors.BOLD}╔══════════════════════════════════════════════════════════╗{Colors.RESET}")
    print(f"{Colors.GREEN}{Colors.BOLD}║              📊 Resultados do Ping                       ║{Colors.RESET}")
    print(f"{Colors.GREEN}{Colors.BOLD}╠══════════════════════════════════════════════════════════╣{Colors.RESET}")
    
    labels = {
        'packets_sent': 'Pacotes Enviados',
        'packets_received': 'Pacotes Recebidos',
        'packet_loss': 'Perda de Pacotes',
        'min_time': 'Tempo Mínimo',
        'avg_time': 'Tempo Médio',
        'max_time': 'Tempo Máximo'
    }
    
    for key, value in results.items():
        label = labels.get(key, key)
        print(f"{Colors.GREEN}║{Colors.RESET}  {Colors.CYAN}{label:.<25}{Colors.RESET} {Colors.WHITE}{str(value):>28}{Colors.RESET} {Colors.GREEN}║{Colors.RESET}")
    
    print(f"{Colors.GREEN}{Colors.BOLD}╚══════════════════════════════════════════════════════════╝{Colors.RESET}")

def display_traceroute_results(hops):
    """Exibe resultados do traceroute"""
    print(f"\n{Colors.CYAN}{Colors.BOLD}╔══════════════════════════════════════════════════════════════════════════════╗{Colors.RESET}")
    print(f"{Colors.CYAN}{Colors.BOLD}║                       🗺️  Rota até o Destino                                ║{Colors.RESET}")
    print(f"{Colors.CYAN}{Colors.BOLD}╠═══════╦══════════════════════════════════════════════╦═══════════════════════╣{Colors.RESET}")
    print(f"{Colors.CYAN}{Colors.BOLD}║  Hop  ║  IP/Host                                     ║  Tempo (ms)           ║{Colors.RESET}")
    print(f"{Colors.CYAN}{Colors.BOLD}╠═══════╬══════════════════════════════════════════════╬═══════════════════════╣{Colors.RESET}")
    
    for hop in hops:
        hop_num = str(hop['hop']).center(5)
        host = hop['host'][:44].ljust(44)
        time = hop['time'].rjust(21)
        print(f"{Colors.CYAN}║{Colors.RESET} {Colors.WHITE}{hop_num}{Colors.RESET} {Colors.CYAN}║{Colors.RESET} {Colors.GREEN}{host}{Colors.RESET} {Colors.CYAN}║{Colors.RESET} {Colors.YELLOW}{time}{Colors.RESET} {Colors.CYAN}║{Colors.RESET}")
    
    print(f"{Colors.CYAN}{Colors.BOLD}╚═══════╩══════════════════════════════════════════════╩═══════════════════════╝{Colors.RESET}")

def display_nslookup_results(hostname, results):
    """Exibe resultados do nslookup"""
    print(f"\n{Colors.CYAN}{Colors.BOLD}╔══════════════════════════════════════════════════════════════════════════════╗{Colors.RESET}")
    print(f"{Colors.CYAN}{Colors.BOLD}║              🔍 Consulta DNS: {hostname:^44}║{Colors.RESET}")
    print(f"{Colors.CYAN}{Colors.BOLD}╠════════════════════════════╦═════════════════════════════════════════════════╣{Colors.RESET}")
    
    for key, value in results.items():
        if isinstance(value, list):
            value = ", ".join(value[:3])  # Mostra no máximo 3 itens
            if len(results[key]) > 3:
                value += f" (e mais {len(results[key]) - 3})..."
        
        # Quebra linhas muito longas
        value_str = str(value)
        if len(value_str) > 43:
            value_str = value_str[:40] + "..."
        
        print(f"{Colors.CYAN}║{Colors.RESET} {Colors.YELLOW}{key:.<26}{Colors.RESET} {Colors.CYAN}║{Colors.RESET} {Colors.GREEN}{value_str:<47}{Colors.RESET} {Colors.CYAN}║{Colors.RESET}")
    
    print(f"{Colors.CYAN}{Colors.BOLD}╚════════════════════════════╩═════════════════════════════════════════════════╝{Colors.RESET}")

def show_spinner(message="Processando..."):
    """Retorna um contexto de spinner para operações demoradas"""
    return Spinner(message)

def show_results(command_name, results):
    """Função legada - mantida para compatibilidade"""
    print(f"Results for {command_name}:")
    for result in results:
        print(result)

def show_error(message):
    print(f"Error: {message}")