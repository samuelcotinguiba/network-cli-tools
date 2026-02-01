# 🌐 Network CLI Tools

Ferramenta de linha de comando interativa para executar comandos de rede comuns: **nslookup**, **ping** e **traceroute**.

Interface colorida e intuitiva, **sem dependências externas** - usa apenas bibliotecas padrão do Python!

**Criado por Samuel Cotinguiba**

![Python](https://img.shields.io/badge/python-3.6+-blue.svg)
![Dependencies](https://img.shields.io/badge/dependencies-zero-green.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

## ✨ Características

- 🎨 **Interface Colorida**: Cores ANSI e formatação visual
- 🚀 **Zero Dependências**: Apenas bibliotecas padrão do Python
- 🔍 **NSLookup**: Consultas DNS completas com IPv4 e reverse DNS
- 📡 **Ping**: Estatísticas detalhadas de latência e perda de pacotes
- 🗺️ **Traceroute**: Visualização da rota completa até o destino
- 🔄 **Teste Completo**: Executa todos os comandos em sequência
- ✅ **Validação**: Validação automática de hostnames e IPs
- 🎯 **Multiplataforma**: Windows, macOS e Linux

## 📋 Requisitos

- **Python 3.6+** - Apenas isso! 🎉

## 🚀 Como Usar

```bash
cd network-cli-tools
python3 src/main.py
```

## 🎮 Menu Principal

```
╔════════════════════════════════════════════════════╗
║                  MENU PRINCIPAL                    ║
╠════════════════════════════════════════════════════╣
║  [1]  NSLookup       - Consulta DNS                ║
║  [2]  Ping           - Testa conectividade         ║
║  [3]  Traceroute     - Rastreia rota               ║
║  [4]  Teste Completo - Executa todos os comandos   ║
║  [5]  Sair           - Encerra o programa          ║
╚════════════════════════════════════════════════════╝
```

## 📖 Comandos

### 1️⃣ NSLookup
Consulta DNS para obter:
- Endereço IPv4
- Reverse DNS (hostname)
- Validação de domínio

**Exemplo:**
```bash
Digite o hostname: google.com
```

### 2️⃣ Ping
Testa conectividade com:
- Pacotes enviados/recebidos
- Perda de pacotes (%)
- Latência mín/média/máx

**Exemplo:**
```bash
Digite o endereço: 8.8.8.8
Quantidade de pacotes [4]: 10
```

### 3️⃣ Traceroute
Rastreia a rota até o destino:
- Cada hop da rota
- Endereço IP de cada salto
- Tempo de resposta por hop

**Exemplo:**
```bash
Digite o endereço: google.com
Máximo de saltos [30]: 30
```

### 4️⃣ Teste Completo
Executa **todos os comandos em sequência**:
1. NSLookup
2. Ping (10 pacotes padrão)
3. Traceroute (30 saltos padrão)

## 📦 Dependências

**Nenhuma! 🎉**

Usa apenas bibliotecas padrão do Python:
- `socket` - Consultas DNS
- `subprocess` - Comandos ping/traceroute
- `platform` - Detecção de SO
- `re` - Parsing de saídas
- `sys`, `os` - Utilidades

## 🏗️ Estrutura

```
network-cli-tools/
├── src/
│   ├── main.py              # Aplicação principal
│   ├── commands/            # Comandos de rede
│   │   ├── nslookup.py
│   │   ├── ping.py
│   │   └── traceroute.py
│   ├── ui/                  # Interface
│   │   ├── menu.py
│   │   └── display.py
│   └── utils/               # Utilitários
│       ├── validators.py
│       └── network.py
└── README.md
```

## 📝 Notas

**Linux/Ubuntu**: Pode precisar instalar `traceroute`
```bash
sudo apt-get install traceroute
```

**Windows**: Todos os comandos já vêm instalados

**macOS**: Todos os comandos já vêm instalados

## 📄 Licença

MIT License - use livremente!

## 👨‍💻 Autor

**Samuel Cotinguiba**

Ferramenta desenvolvida com Python puro para análise de redes.

---

**Aproveite sua análise de rede! 🚀**

- **Firewall**: Alguns hosts podem bloquear ICMP (ping) ou traceroute

## 📄 Licença

Este projeto está licenciado sob a Licença MIT - veja o arquivo LICENSE para detalhes.

## 🤝 Contribuindo

Contribuições são bem-vindas! Sinta-se à vontade para abrir issues ou pull requests.

## 👨‍💻 Autor

Desenvolvido com ❤️ usando Python e Rich

---

**Divirta-se explorando sua rede! 🚀**