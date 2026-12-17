# Análise de Tráfego de Rede e Detecção de Anomalias com Wireshark

## 1. Objetivo
Simular e analisar comportamentos suspeitos em rede local — especificamente uma varredura de portas (Port Scan) e o tráfego de credenciais sem criptografia (HTTP) — aplicando filtros de inspeção de pacotes para identificação de indicadores de comprometimento (IoCs).

## 2. Ferramentas Utilizadas
* **Wireshark:** Captura e inspeção profunda de pacotes.
* **Python (`socket`):** Script autoral desenvolvido para simular a varredura de portas TCP (`port_scan.py`).
* **Protocolos analisados:** TCP, HTTP, DNS.

## 3. Cenário 1: Detecção de Port Scan (TCP SYN)
* **Filtro aplicado:** `tcp.flags.syn == 1 and tcp.flags.ack == 0`
* **O que foi observado:** Identificação de múltiplas requisições TCP SYN consecutivas partindo do mesmo endereço IP de origem para diversas portas de destino em um curto intervalo de tempo, caracterizando reconhecimento ativo.
* **Evidência:**
![Detecção de Port Scan](./evidencias/01-port-scan-wireshark.png)

## 4. Cenário 2: Exposição de Credenciais em Texto (HTTP)
* **Filtro aplicado:** `http.request.method == "POST"`
* **O que foi observado:** Ao reconstruir o fluxo HTTP (*Follow HTTP Stream*), foi possível visualizar os parâmetros de autenticação trafegando sem cifragem na rede.
* **Evidência:**
![Credenciais em HTTP](./evidencias/02-credencial-texto.png)

## 5. Mitigação e Recomendações de Segurança
* **Contra Port Scan:** Configuração de regras de firewall (ex: UFW/iptables) com limitação de taxa de conexões (*rate limiting*) e bloqueio automático de IPs com comportamento de varredura (Fail2Ban / IPS).
* **Contra interceptação de dados:** Substituição obrigatória de protocolos em texto claro (HTTP) por versões criptografadas (HTTPS/TLS).
