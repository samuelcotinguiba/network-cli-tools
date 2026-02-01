import subprocess
import platform
from utils.validators import is_valid_target
from utils.network import parse_traceroute_output
from ui.display import display_traceroute_results, display_error, show_spinner, display_info

def perform_traceroute(target, max_hops=30):
    """Executa comando traceroute"""
    if not is_valid_target(target):
        display_error("Endereço ou hostname inválido")
        return
    
    system = platform.system().lower()
    
    # Configura comando baseado no sistema operacional
    if 'windows' in system:
        cmd = ['tracert', '-h', str(max_hops), target]
    elif 'darwin' in system:  # macOS
        cmd = ['traceroute', '-m', str(max_hops), target]
    else:  # Linux
        cmd = ['traceroute', '-m', str(max_hops), target]
    
    display_info(f"Rastreando rota até {target} (máximo {max_hops} saltos)...")
    display_info("Isso pode levar alguns segundos...\n")
    
    try:
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=60
        )
        
        output = result.stdout
        hops = parse_traceroute_output(output)
        
        if hops:
            display_traceroute_results(hops)
        else:
            display_error("Não foi possível obter a rota. O host pode estar bloqueando traceroute.")
        
    except subprocess.TimeoutExpired:
        display_error("Timeout: O comando traceroute demorou muito para responder")
    except FileNotFoundError:
        display_error("Comando traceroute não encontrado. Pode precisar instalar traceroute.")
    except Exception as e:
        display_error(f"Erro ao executar traceroute: {str(e)}")