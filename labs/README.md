# Guia de Laboratórios Práticos — AppSec

Este guia reúne plataformas e ferramentas gratuitas para praticar cada módulo do plano de estudos. Crie uma subpasta aqui em `labs/` para registrar seus _write-ups_, comandos e evidências.

---

## 00. BASE

- **Linux para Segurança:**
  - [OverTheWire: Bandit](https://overthewire.org) — Prática de terminal, permissões, processos, manipulação de arquivos e shell.
- **Redes para Segurança:**
  - [Wireshark Sample Captures](https://wireshark.org) — Arquivos `.pcap` prontos para análise de tráfego HTTP, DNS, TLS e TCP.
- **Criptografia:**
  - [CyberChef](https://github.io) — Testes práticos com encoding, hashes, criptografia simétrica/assimétrica e certificados.
  - [CryptoHack](https://cryptohack.org) — Desafios interativos de criptografia moderna.

---

## 01. NÍVEL 1

- **OWASP Top 10 & Segurança Web:**
  - [PortSwigger Web Security Academy](https://portswigger.net) — Laboratórios gratuitos de SQLi, XSS, CSRF, SSRF, CORS, Authentication, Access Control e File Upload.
  - [OWASP Juice Shop](https://owasp.org) — Aplicação web moderna intencionalmente vulnerável para rodar localmente via Docker.
- **Segurança em APIs:**
  - [OWASP crAPI (completely ridiculous API)](https://github.com) — Ambiente prático cobrindo o OWASP API Security Top 10 (BOLA, BOPLA, Broken Auth, SSRF, etc.).
- **Gestão de Segredos:**
  - [HashiCorp Vault Tutorials](https://hashicorp.com) — Subir o Vault em modo `dev` no Docker e testar políticas, tokens e segredos dinâmicos.
  - [TruffleHog](https://github.com) ou [Gitleaks](https://github.com) — Varredura de histórico Git para detectar credenciais expostas.
- **Modelagem de Ameaças:**
  - [OWASP Threat Dragon](https://owasp.org) — Ferramenta open-source para desenhar Diagramas de Fluxo de Dados (DFD) e aplicar STRIDE.

---

## 02. NÍVEL 2

- **SAST (Análise Estática):**
  - [Semgrep](https://semgrep.dev) — Rodar regras prontas e criar regras customizadas em YAML contra o código do OWASP Juice Shop.
- **SCA (Composição de Software & SBOM):**
  - [Trivy](https://github.com) ou [OWASP Dependency-Check](https://owasp.org) — Identificar CVEs em dependências e gerar arquivos SBOM (CycloneDX/SPDX).
- **DAST (Análise Dinâmica):**
  - [OWASP ZAP (Zed Attack Proxy)](https://zaproxy.org) — Executar scans passivos, ativos, autenticados e de APIs (via OpenAPI/Swagger).
- **Segurança em CI/CD:**
  - Criar um repositório de testes no GitHub integrando **Semgrep + Trivy + OWASP ZAP** no GitHub Actions com _Security Gates_ que quebram o build em falhas críticas.
- **Segurança Mobile:**
  - [MobSF (Mobile Security Framework)](https://github.com) — Análise estática e dinâmica de APKs/IPAs vulneráveis (como [DIVA Android](https://github.com) ou [InsecureShop](https://github.com)).

---

## 03. NÍVEL 3

- **Logging e Monitoramento:**
  - Estruturar logs de segurança em formato JSON (eventos de login falho, alteração de privilégio, bloqueios de input) seguindo o [OWASP Logging Cheat Sheet](https://owasp.org).
- **OWASP ASVS:**
  - Baixar o checklist oficial do [OWASP ASVS](https://owasp.org) (CSV/JSON) e simular uma auditoria Nível 1 ou Nível 2 em uma aplicação de exemplo.
- **Gestão de Vulnerabilidades:**
  - [DefectDojo](https://github.com) — Subir via Docker para importar relatórios do Semgrep, Trivy e ZAP, deduplicar achados e definir SLAs.
- **OWASP SAMM:**
  - Utilizar a planilha/toolbox oficial do [OWASP SAMM](https://owaspsamm.org) para simular a avaliação de maturidade de uma empresa fictícia e montar um roadmap trimestral.
