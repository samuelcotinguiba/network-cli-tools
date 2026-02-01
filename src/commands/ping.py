import subprocess
import platform
from utils.validators import is_valid_target
from utils.network import parse_ping_output
from ui.display import display_ping_results, display_error, show_spinner

def perform_ping(target, count=4):
    """Executa comando ping"""
    if not is_valid_target(target):
        display_error("Endereço ou hostname inválido")
        return
    
    system = platform.system().lower()
    
    # Configura comando baseado no sistema operacional
    if 'windows' in system:
        cmd = ['ping', '-n', str(count), target]
    else:  # Linux, macOS
        cmd = ['ping', '-c', str(count), target]
    
    with show_spinner(f"Executando ping para {target}..."):
        try:
            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                timeout=30
            )
            
            output = result.stdout
            parsed_results = parse_ping_output(output)
            
            if parsed_results['packets_received'] == 0:
                display_error(f"Host {target} não está respondendo")
            else:
                display_ping_results(parsed_results)
            
        except subprocess.TimeoutExpired:
            display_error("Timeout: O comando ping demorou muito para responder")
        except Exception as e:
            display_error(f"Erro ao executar ping: {str(e)}")