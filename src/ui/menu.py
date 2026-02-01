# Cores ANSI
class Colors:
    RESET = '\033[0m'
    BOLD = '\033[1m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    MAGENTA = '\033[95m'
    WHITE = '\033[97m'
    RED = '\033[91m'

def display_banner():
    """Exibe o banner principal da aplicação"""
    banner = f"""{Colors.CYAN}{Colors.BOLD}
╔═══════════════════════════════════════════════════════════╗
║                                                           ║
║   ███╗   ██╗███████╗████████╗    ████████╗ ██████╗  ██████╗ ██╗     ███████╗
║   ████╗  ██║██╔════╝╚══██╔══╝    ╚══██╔══╝██╔═══██╗██╔═══██╗██║     ██╔════╝
║   ██╔██╗ ██║█████╗     ██║          ██║   ██║   ██║██║   ██║██║     ███████╗
║   ██║╚██╗██║██╔══╝     ██║          ██║   ██║   ██║██║   ██║██║     ╚════██║
║   ██║ ╚████║███████╗   ██║          ██║   ╚██████╔╝╚██████╔╝███████╗███████║
║   ╚═╝  ╚═══╝╚══════╝   ╚═╝          ╚═╝    ╚═════╝  ╚═════╝ ╚══════╝╚══════╝
║                                                           ║
║           {Colors.YELLOW} Ferramentas de Rede Interativas {Colors.CYAN}               ║
║              {Colors.WHITE}Criado por Samuel Cotinguiba{Colors.CYAN}                 ║
║                                                           ║
╚═══════════════════════════════════════════════════════════╝{Colors.RESET}
"""
    print(banner)

def display_menu():
    """Exibe o menu principal e retorna a escolha do usuário"""
    print(f"\n{Colors.BLUE}{Colors.BOLD}╔════════════════════════════════════════════════════════════════════╗{Colors.RESET}")
    print(f"{Colors.BLUE}{Colors.BOLD}║                        MENU PRINCIPAL                              ║{Colors.RESET}")
    print(f"{Colors.BLUE}{Colors.BOLD}╠════════════════════════════════════════════════════════════════════╣{Colors.RESET}")
    print(f"{Colors.BLUE}║{Colors.RESET}  {Colors.CYAN}{Colors.BOLD}[1]{Colors.RESET}  {Colors.GREEN}NSLookup      {Colors.RESET} - Consulta DNS para obter endereço IP       {Colors.BLUE} ║{Colors.RESET}")
    print(f"{Colors.BLUE}║{Colors.RESET}  {Colors.CYAN}{Colors.BOLD}[2]{Colors.RESET}  {Colors.GREEN}Ping          {Colors.RESET} - Testa conectividade e latência            {Colors.BLUE} ║{Colors.RESET}")
    print(f"{Colors.BLUE}║{Colors.RESET}  {Colors.CYAN}{Colors.BOLD}[3]{Colors.RESET}  {Colors.GREEN}Traceroute    {Colors.RESET} - Rastreia rota até o destino               {Colors.BLUE} ║{Colors.RESET}")
    print(f"{Colors.BLUE}║{Colors.RESET}  {Colors.CYAN}{Colors.BOLD}[4]{Colors.RESET}  {Colors.YELLOW}Teste Completo{Colors.RESET} - Executa todos os comandos                 {Colors.BLUE} ║{Colors.RESET}")
    print(f"{Colors.BLUE}║{Colors.RESET}  {Colors.CYAN}{Colors.BOLD}[5]{Colors.RESET}  {Colors.RED}Sair          {Colors.RESET} - Encerra o programa                        {Colors.BLUE} ║{Colors.RESET}")
    print(f"{Colors.BLUE}{Colors.BOLD}╚════════════════════════════════════════════════════════════════════╝{Colors.RESET}")
    
    while True:
        choice = input(f"\n{Colors.CYAN}{Colors.BOLD}→ Selecione uma opção [1-5]: {Colors.RESET}").strip()
        if choice in ['1', '2', '3', '4', '5']:
            return choice
        print(f"{Colors.YELLOW}⚠️  Opção inválida! Escolha entre 1 e 4.{Colors.RESET}")