#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sys
import os
from ui.menu import display_menu, display_banner, Colors
from commands.nslookup import perform_nslookup
from commands.traceroute import perform_traceroute
from commands.ping import perform_ping

def clear_screen():
    """Limpa a tela do terminal"""
    os.system('cls' if os.name == 'nt' else 'clear')

def get_int_input(prompt, default=4):
    """Obtém entrada numérica do usuário"""
    while True:
        try:
            value = input(f"{Colors.CYAN}{prompt} [{default}]: {Colors.RESET}").strip()
            return int(value) if value else default
        except ValueError:
            print(f"{Colors.YELLOW}⚠️  Por favor, digite um número válido.{Colors.RESET}")

def run_full_test(target, ping_count=10, max_hops=30):
    """Executa todos os comandos em sequência para um alvo"""
    print(f"\n{Colors.YELLOW}{Colors.BOLD}🔄 Executando teste completo para: {target}{Colors.RESET}")
    print(f"{Colors.WHITE}   Ping: {ping_count} pacotes | Traceroute: {max_hops} saltos{Colors.RESET}\n")
    
    # NSLookup
    print(f"{Colors.CYAN}{Colors.BOLD}📍 1/3 - NSLookup{Colors.RESET}")
    perform_nslookup(target)
    print()
    
    # Ping
    print(f"{Colors.CYAN}{Colors.BOLD}📍 2/3 - Ping{Colors.RESET}")
    perform_ping(target, count=ping_count)
    print()
    
    # Traceroute
    print(f"{Colors.CYAN}{Colors.BOLD}📍 3/3 - Traceroute{Colors.RESET}")
    perform_traceroute(target, max_hops=max_hops)
    print()
    
    print(f"{Colors.GREEN}{Colors.BOLD}✅ Teste completo finalizado!{Colors.RESET}")

def main():
    """Função principal da aplicação"""
    try:
        clear_screen()
        display_banner()
        
        while True:
            choice = display_menu()
            print()
            
            if choice == '1':
                # NSLookup
                hostname = input(f"{Colors.CYAN}{Colors.BOLD}Digite o hostname ou IP: {Colors.RESET}").strip()
                print()
                perform_nslookup(hostname)
                
            elif choice == '2':
                # Ping
                target = input(f"{Colors.CYAN}{Colors.BOLD}Digite o endereço para ping: {Colors.RESET}").strip()
                count = get_int_input("Quantidade de pacotes", default=10)
                print()
                perform_ping(target, count)
                
            elif choice == '3':
                # Traceroute
                target = input(f"{Colors.CYAN}{Colors.BOLD}Digite o endereço para traceroute: {Colors.RESET}").strip()
                max_hops = get_int_input("Máximo de saltos", default=30)
                print()
                perform_traceroute(target, max_hops)
                
            elif choice == '4':
                # Teste Completo
                print(f"{Colors.YELLOW}{Colors.BOLD}🔄 Configuração do Teste Completo{Colors.RESET}\n")
                target = input(f"{Colors.CYAN}{Colors.BOLD}Digite o endereço para teste [google.com]: {Colors.RESET}").strip()
                if not target:
                    target = "google.com"
                ping_count = get_int_input("Quantidade de pacotes para ping", default=10)
                max_hops = get_int_input("Máximo de saltos para traceroute", default=30)
                print()
                run_full_test(target, ping_count, max_hops)
                
            elif choice == '5':
                # Sair
                print(f"\n{Colors.GREEN}{Colors.BOLD}👋 Até logo!{Colors.RESET}")
                sys.exit(0)
            
            # Aguarda input do usuário antes de continuar
            print()
            input(f"{Colors.WHITE}Pressione Enter para continuar...{Colors.RESET}")
            clear_screen()
            display_banner()
    
    except KeyboardInterrupt:
        print(f"\n{Colors.YELLOW}{Colors.BOLD}⚠️  Programa interrompido pelo usuário{Colors.RESET}")
        sys.exit(0)
    except Exception as e:
        print(f"{Colors.RED}{Colors.BOLD}❌ Erro inesperado: {str(e)}{Colors.RESET}")
        sys.exit(1)

if __name__ == "__main__":
    main()
