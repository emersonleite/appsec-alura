# Plano de Estudos — Application Security (AppSec)

[![Gitleaks](https://github.com/emersonleite/appsec-alura/actions/workflows/gitleaks.yml/badge.svg)](https://github.com/emersonleite/appsec-alura/actions/workflows/gitleaks.yml)
[![Update Study Progress](https://github.com/emersonleite/appsec-alura/actions/workflows/update-progress.yml/badge.svg)](https://github.com/emersonleite/appsec-alura/actions/workflows/update-progress.yml)
[![Progresso do plano](https://img.shields.io/badge/Progresso-3.3%25-blue)](#acompanhamento-de-progresso)

<!-- PROGRESS_START -->

### Acompanhamento de Progresso

| Fase      | Progresso                                            | Aulas concluídas | Minutos concluídos |    %     |
| :-------- | :--------------------------------------------------- | :--------------: | :----------------: | :------: |
| **Geral** | `██░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░` |    **2/142**     | **186/5.676 min**  | **3.3%** |
| Base      | `██████░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░` |       2/26       |   186/1.591 min    |  11.7%   |
| Nível 1   | `░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░` |       0/49       |    0/1.477 min     |   0.0%   |
| Nível 2   | `░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░` |       0/27       |    0/1.094 min     |   0.0%   |
| Nível 3   | `░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░` |       0/40       |    0/1.514 min     |   0.0%   |

<!-- PROGRESS_END -->

- **Início:** 28/11/2026
- **Término originalmente planejado:** 05/03/2027
- **Término estimado atualizado:** 03/03/2027
- **Ritmo:** Moderado (7 dias/semana • Velocidade 1.0x • Margem de +40% para prática e resumos)
- **Carga horária:** 5.676 min de vídeo (94h 36m) • ~132h 30m estimadas no total

## Resumo por Fase

| Fase        | Módulos                                                      | Minutos de Vídeo | Horas de Vídeo | Horas Reais (+40%) |
| :---------- | :----------------------------------------------------------- | :--------------: | :------------: | :----------------: |
| **Base**    | Fundamentos, Linux, Redes e Criptografia                     |    1.591 min     |    26h 31m     |      ~37h 07m      |
| **Nível 1** | SSDLC, OWASP Top 10, Web, APIs, Segredos e Threat Modeling   |    1.477 min     |    24h 37m     |      ~34h 28m      |
| **Nível 2** | SAST, SCA, DAST, CI/CD e Mobile                              |    1.094 min     |    18h 14m     |      ~25h 32m      |
| **Nível 3** | Logging, Requisitos, ASVS, Gestão de Vulns, Programas e SAMM |    1.514 min     |    25h 14m     |      ~35h 20m      |
| **Total**   | **21 módulos**                                               |  **5.676 min**   |  **94h 36m**   |   **~132h 27m**    |

## Estrutura do Repositório

```text
appsec-study-plan/
├── .github/
│   ├── dependabot.yml
│   ├── scripts/
│   │   └── update_progress.py
│   └── workflows/
│       ├── gitleaks.yml
│       └── update-progress.yml
├── docs/
│   └── TEMPLATE_AULA.md
├── 00-base/
├── 01-nivel-1/
├── 02-nivel-2/
├── 03-nivel-3/
├── labs/
│   └── README.md
├── .gitignore
├── README.md
└── setup_repo.py
```

## Cronograma Diário (28/11/2026 a 05/03/2027)

### Semana 01 (28/11/2026 a 04/12/2026)

| Dia    | Data       | Fase / Módulo                   | Aula                                              | Vídeo  | Tempo Real (+40%) |
| :----- | :--------- | :------------------------------ | :------------------------------------------------ | :----: | :---------------: |
| Dia 01 | 28/11/2026 | BASE • Fundamentos de Segurança | Ativos e a tríade CIA (Parte 1/2)                 | 49 min |      69 min       |
| Dia 02 | 29/11/2026 | BASE • Fundamentos de Segurança | Ativos e a tríade CIA (Parte 2/2)                 | 49 min |      69 min       |
| Dia 03 | 30/11/2026 | BASE • Fundamentos de Segurança | Quem ataca, por quê e com quais armas (Parte 1/2) | 44 min |      62 min       |
| Dia 04 | 01/12/2026 | BASE • Fundamentos de Segurança | Quem ataca, por quê e com quais armas (Parte 2/2) | 44 min |      62 min       |
| Dia 05 | 02/12/2026 | BASE • Fundamentos de Segurança | Anatomia de um ataque (Parte 1/2)                 | 40 min |      56 min       |
| Dia 06 | 03/12/2026 | BASE • Fundamentos de Segurança | Anatomia de um ataque (Parte 2/2)                 | 41 min |      57 min       |
| Dia 07 | 04/12/2026 | BASE • Fundamentos de Segurança | Identidade e design seguro (Parte 1/2)            | 54 min |      76 min       |

### Semana 02 (05/12/2026 a 11/12/2026)

| Dia    | Data       | Fase / Módulo                   | Aula                                                  | Vídeo  | Tempo Real (+40%) |
| :----- | :--------- | :------------------------------ | :---------------------------------------------------- | :----: | :---------------: |
| Dia 08 | 05/12/2026 | BASE • Fundamentos de Segurança | Identidade e design seguro (Parte 2/2)                | 54 min |      76 min       |
| Dia 09 | 06/12/2026 | BASE • Fundamentos de Segurança | A vida de uma vulnerabilidade (Parte 1/2)             | 48 min |      67 min       |
| Dia 10 | 07/12/2026 | BASE • Fundamentos de Segurança | A vida de uma vulnerabilidade (Parte 2/2)             | 49 min |      69 min       |
| Dia 11 | 08/12/2026 | BASE • Fundamentos de Segurança | Risco, frameworks e o seu lugar na área               | 72 min |      101 min      |
| Dia 12 | 09/12/2026 | BASE • Linux para Segurança     | Terminal e sistema de arquivos com olhar de segurança | 74 min |      104 min      |
| Dia 13 | 10/12/2026 | BASE • Linux para Segurança     | Usuários, grupos e permissões (Parte 1/2)             | 45 min |      63 min       |
| Dia 14 | 11/12/2026 | BASE • Linux para Segurança     | Usuários, grupos e permissões (Parte 2/2)             | 46 min |      64 min       |

### Semana 03 (12/12/2026 a 18/12/2026)

| Dia    | Data       | Fase / Módulo               | Aula                                                                  | Vídeo  | Tempo Real (+40%) |
| :----- | :--------- | :-------------------------- | :-------------------------------------------------------------------- | :----: | :---------------: |
| Dia 15 | 12/12/2026 | BASE • Linux para Segurança | Processos, serviços e portas                                          | 53 min |      74 min       |
| Dia 16 | 13/12/2026 | BASE • Linux para Segurança | O shell como ferramenta                                               | 69 min |      97 min       |
| Dia 17 | 14/12/2026 | BASE • Linux para Segurança | Logs e auditoria                                                      | 38 min |      53 min       |
| Dia 18 | 15/12/2026 | BASE • Linux para Segurança | Investigação e Hardening de um servidor comprometido                  | 50 min |      70 min       |
| Dia 19 | 16/12/2026 | BASE • Redes para Segurança | Fundamentos de redes; Camada de rede                                  | 55 min |      77 min       |
| Dia 20 | 17/12/2026 | BASE • Redes para Segurança | Camada de transporte; Camada de aplicação                             | 75 min |      105 min      |
| Dia 21 | 18/12/2026 | BASE • Redes para Segurança | Dispositivos de segurança de redes; Proxy, VPN e segmentação de redes | 63 min |      88 min       |

### Semana 04 (19/12/2026 a 25/12/2026)

| Dia    | Data       | Fase / Módulo               | Aula                                       | Vídeo  | Tempo Real (+40%) |
| :----- | :--------- | :-------------------------- | :----------------------------------------- | :----: | :---------------: |
| Dia 22 | 19/12/2026 | BASE • Redes para Segurança | Análise de tráfego de redes                | 63 min |      88 min       |
| Dia 23 | 20/12/2026 | BASE • Criptografia         | Introdução à criptografia                  | 40 min |      56 min       |
| Dia 24 | 21/12/2026 | BASE • Criptografia         | Criptografia simétrica                     | 79 min |      111 min      |
| Dia 25 | 22/12/2026 | BASE • Criptografia         | Criptografia assimétrica                   | 75 min |      105 min      |
| Dia 26 | 23/12/2026 | BASE • Criptografia         | Funções de hash                            | 50 min |      70 min       |
| Dia 27 | 24/12/2026 | BASE • Criptografia         | Assinaturas digitais, certificados e PKI   | 55 min |      77 min       |
| Dia 28 | 25/12/2026 | BASE • Criptografia         | Utilização da criptografia e boas práticas | 58 min |      81 min       |

### Semana 05 (26/12/2026 a 01/01/2027)

| Dia    | Data       | Fase / Módulo            | Aula                                                                                                                                           | Vídeo  | Tempo Real (+40%) |
| :----- | :--------- | :----------------------- | :--------------------------------------------------------------------------------------------------------------------------------------------- | :----: | :---------------: |
| Dia 29 | 26/12/2026 | BASE • Criptografia      | O futuro da criptografia                                                                                                                       | 59 min |      83 min       |
| Dia 30 | 27/12/2026 | NÍVEL 1 • SSDLC e AppSec | Introdução ao AppSec e ao SSDLC; Requisitos e design seguro                                                                                    | 63 min |      88 min       |
| Dia 31 | 28/12/2026 | NÍVEL 1 • SSDLC e AppSec | Desenvolvimento seguro; Testes de segurança                                                                                                    | 66 min |      92 min       |
| Dia 32 | 29/12/2026 | NÍVEL 1 • SSDLC e AppSec | Segurança na implantação, operação e manutenção; Frameworks de maturidade e cultura em AppSec; OWASP Top 10: Fundamentos de codificação segura | 63 min |      88 min       |
| Dia 33 | 30/12/2026 | NÍVEL 1 • OWASP Top 10   | A01: Broken Access Control; A02: Cryptographic Failures                                                                                        | 57 min |      80 min       |
| Dia 34 | 31/12/2026 | NÍVEL 1 • OWASP Top 10   | A03: Injection; A04: Insecure Design; A05: Security Misconfiguration                                                                           | 59 min |      83 min       |
| Dia 35 | 01/01/2027 | NÍVEL 1 • OWASP Top 10   | A06: Vulnerable and Outdated Components; A07: Identification and Authentication Failures; A08: Software and Data Integrity Failures            | 51 min |      71 min       |

### Semana 06 (02/01/2027 a 08/01/2027)

| Dia    | Data       | Fase / Módulo           | Aula                                                                            | Vídeo  | Tempo Real (+40%) |
| :----- | :--------- | :---------------------- | :------------------------------------------------------------------------------ | :----: | :---------------: |
| Dia 36 | 02/01/2027 | NÍVEL 1 • OWASP Top 10  | A09: Security Logging and Monitoring Failures; A10: Server-Side Request Forgery | 32 min |      45 min       |
| Dia 37 | 03/01/2027 | NÍVEL 1 • Segurança Web | Arquitetura da segurança Web                                                    | 74 min |      104 min      |
| Dia 38 | 04/01/2027 | NÍVEL 1 • Segurança Web | Prevenindo ataques de injection                                                 | 53 min |      74 min       |
| Dia 39 | 05/01/2027 | NÍVEL 1 • Segurança Web | Combatendo XSS                                                                  | 46 min |      64 min       |
| Dia 40 | 06/01/2027 | NÍVEL 1 • Segurança Web | Autenticação em aplicações Web                                                  | 59 min |      83 min       |
| Dia 41 | 07/01/2027 | NÍVEL 1 • Segurança Web | Autorização em aplicações Web; Segurança no client-side                         | 61 min |      85 min       |
| Dia 42 | 08/01/2027 | NÍVEL 1 • Segurança Web | Segurança em upload de arquivos; Combatendo CSRF e SSRF                         | 74 min |      104 min      |

### Semana 07 (09/01/2027 a 15/01/2027)

| Dia    | Data       | Fase / Módulo                  | Aula                                                                                                                                                  | Vídeo  | Tempo Real (+40%) |
| :----- | :--------- | :----------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------- | :----: | :---------------: |
| Dia 43 | 09/01/2027 | NÍVEL 1 • Segurança Web / APIs | CORS e Open Redirect; Fundamentos de segurança em APIs                                                                                                | 72 min |      101 min      |
| Dia 44 | 10/01/2027 | NÍVEL 1 • Segurança de APIs    | API1:2023 – Broken Object Level Authorization; API2:2023 – Broken Authentication (1/2)                                                                | 59 min |      83 min       |
| Dia 45 | 11/01/2027 | NÍVEL 1 • Segurança de APIs    | API2:2023 – Broken Authentication (2/2); API3:2023 – Broken Object Property Level Authorization; API4:2023 – Unrestricted Resource Consumption        | 65 min |      91 min       |
| Dia 46 | 12/01/2027 | NÍVEL 1 • Segurança de APIs    | API5:2023 – Broken Function Level Authorization; API6:2023 – Unrestricted Access to Sensitive Business Flows; API7:2023 – Server Side Request Forgery | 69 min |      97 min       |
| Dia 47 | 13/01/2027 | NÍVEL 1 • Segurança de APIs    | API8:2023 – Security Misconfiguration; API9:2023 – Improper Inventory Management                                                                      | 59 min |      83 min       |
| Dia 48 | 14/01/2027 | NÍVEL 1 • Segurança de APIs    | API10:2023 – Unsafe Consumption of APIs; Segurança em GraphQL                                                                                         | 55 min |      77 min       |
| Dia 49 | 15/01/2027 | NÍVEL 1 • Gestão de Segredos   | Fundamentos de gestão de segredos; Boas e más práticas para lidar com segredos                                                                        | 50 min |      70 min       |

### Semana 08 (16/01/2027 a 22/01/2027)

| Dia    | Data       | Fase / Módulo                  | Aula                                                                                                                         | Vídeo  | Tempo Real (+40%) |
| :----- | :--------- | :----------------------------- | :--------------------------------------------------------------------------------------------------------------------------- | :----: | :---------------: |
| Dia 50 | 16/01/2027 | NÍVEL 1 • Gestão de Segredos   | Introdução ao HashiCorp Vault; Controle de acesso ao Vault (Parte 1/2)                                                       | 59 min |      83 min       |
| Dia 51 | 17/01/2027 | NÍVEL 1 • Gestão de Segredos   | Controle de acesso ao Vault (Parte 2/2); Rotação, revogação e segredos dinâmicos; Detecção de segredos                       | 61 min |      85 min       |
| Dia 52 | 18/01/2027 | NÍVEL 1 • Modelagem de Ameaças | Introdução à modelagem de ameaças; Passo 1 - Decompondo a aplicação (Parte 1/2)                                              | 59 min |      83 min       |
| Dia 53 | 19/01/2027 | NÍVEL 1 • Modelagem de Ameaças | Passo 1 - Decompondo a aplicação (Parte 2/2); Passo 2 - Determinar e categorizar as ameaças; Mitigando riscos #1 (Parte 1/2) | 59 min |      83 min       |
| Dia 54 | 20/01/2027 | NÍVEL 1 • Modelagem de Ameaças | Mitigando riscos #1 (Parte 2/2); Mitigando riscos #2                                                                         | 52 min |      73 min       |
| Dia 55 | 21/01/2027 | NÍVEL 2 • SAST                 | Fundamentos da análise estática; Ferramentas SAST (Parte 1/2)                                                                | 59 min |      83 min       |
| Dia 56 | 22/01/2027 | NÍVEL 2 • SAST                 | Ferramentas SAST (Parte 2/2); Gestão de resultados; Customização de regras e políticas (Parte 1/2)                           | 59 min |      83 min       |

### Semana 09 (23/01/2027 a 29/01/2027)

| Dia    | Data       | Fase / Módulo                | Aula                                                                                              | Vídeo  | Tempo Real (+40%) |
| :----- | :--------- | :--------------------------- | :------------------------------------------------------------------------------------------------ | :----: | :---------------: |
| Dia 57 | 23/01/2027 | NÍVEL 2 • SAST               | Customização de regras e políticas (Parte 2/2); SAST integrado ao pipeline                        | 46 min |      64 min       |
| Dia 58 | 24/01/2027 | NÍVEL 2 • SCA                | Fundamentos da composição de software; Ferramentas de SCA; Gerenciamento de licenças e riscos     | 56 min |      78 min       |
| Dia 59 | 25/01/2027 | NÍVEL 2 • SCA                | Estratégias de remediação e gerenciamento; Automação e SBOM                                       | 43 min |      60 min       |
| Dia 60 | 26/01/2027 | NÍVEL 2 • DAST               | Fundamentos do DAST; DAST em aplicações com autenticação (Parte 1/2)                              | 59 min |      83 min       |
| Dia 61 | 27/01/2027 | NÍVEL 2 • DAST               | DAST em aplicações com autenticação (Parte 2/2); DAST para APIs; Gestão de resultados (Parte 1/2) | 59 min |      83 min       |
| Dia 62 | 28/01/2027 | NÍVEL 2 • DAST               | Gestão de resultados e achados (Parte 2/2); Automação de DAST em CI/CD                            | 57 min |      80 min       |
| Dia 63 | 29/01/2027 | NÍVEL 2 • Segurança em CI/CD | Introdução à segurança em CI/CD; Protegendo o ambiente de CI/CD (Parte 1/2)                       | 64 min |      90 min       |

### Semana 10 (30/01/2027 a 05/02/2027)

| Dia    | Data       | Fase / Módulo                | Aula                                                                                                     | Vídeo  | Tempo Real (+40%) |
| :----- | :--------- | :--------------------------- | :------------------------------------------------------------------------------------------------------- | :----: | :---------------: |
| Dia 64 | 30/01/2027 | NÍVEL 2 • Segurança em CI/CD | Protegendo o ambiente de CI/CD (Parte 2/2); Gestão de segredos em CI/CD (Parte 1/2)                      | 64 min |      90 min       |
| Dia 65 | 31/01/2027 | NÍVEL 2 • Segurança em CI/CD | Gestão de segredos em CI/CD (Parte 2/2); SAST e SCA em pipelines; DAST e testes em pipelines (Parte 1/2) | 64 min |      90 min       |
| Dia 66 | 01/02/2027 | NÍVEL 2 • Segurança em CI/CD | DAST e testes de segurança em pipelines (Parte 2/2); Security Gates e gestão de resultados               | 64 min |      90 min       |
| Dia 67 | 02/02/2027 | NÍVEL 2 • Segurança Mobile   | Introdução à segurança Mobile; OWASP Mobile Top 10 (Parte 1/2)                                           | 59 min |      83 min       |
| Dia 68 | 03/02/2027 | NÍVEL 2 • Segurança Mobile   | OWASP Mobile Top 10 (Parte 2/2); MASA - Análise estática de segurança Mobile (Parte 1/2)                 | 59 min |      83 min       |
| Dia 69 | 04/02/2027 | NÍVEL 2 • Segurança Mobile   | MASA - Análise estática de segurança Mobile (Parte 2/2)                                                  | 64 min |      90 min       |
| Dia 70 | 05/02/2027 | NÍVEL 2 • Segurança Mobile   | MADA - Análise dinâmica de segurança mobile (Parte 1/2)                                                  | 59 min |      83 min       |

### Semana 11 (06/02/2027 a 12/02/2027)

| Dia    | Data       | Fase / Módulo                       | Aula                                                                                                        | Vídeo  | Tempo Real (+40%) |
| :----- | :--------- | :---------------------------------- | :---------------------------------------------------------------------------------------------------------- | :----: | :---------------: |
| Dia 71 | 06/02/2027 | NÍVEL 2 • Segurança Mobile          | MADA - Análise dinâmica de segurança mobile (Parte 2/2); Proteção de dados e comunicação segura (Parte 1/2) | 59 min |      83 min       |
| Dia 72 | 07/02/2027 | NÍVEL 2 • Segurança Mobile          | Proteção de dados e comunicação segura (Parte 2/2); Hardening, prevenção de tampering e RASP (Parte 1/2)    | 59 min |      83 min       |
| Dia 73 | 08/02/2027 | NÍVEL 2 • Segurança Mobile          | Hardening, prevenção de tampering e RASP (Parte 2/2)                                                        | 41 min |      57 min       |
| Dia 74 | 09/02/2027 | NÍVEL 3 • Logging e Observabilidade | Fundamentos de logging para AppSec; Monitoramento de segurança de aplicações (Parte 1/2)                    | 58 min |      81 min       |
| Dia 75 | 10/02/2027 | NÍVEL 3 • Logging e Observabilidade | Monitoramento de segurança de aplicações (Parte 2/2); Métricas e KPIs em AppSec                             | 54 min |      76 min       |
| Dia 76 | 11/02/2027 | NÍVEL 3 • Logging e Observabilidade | Dashboards e relatórios de AppSec; Comunicação estratégica em AppSec                                        | 60 min |      84 min       |
| Dia 77 | 12/02/2027 | NÍVEL 3 • Logging e Observabilidade | Playbooks de respostas a incidentes em AppSec                                                               | 36 min |      50 min       |

### Semana 12 (13/02/2027 a 19/02/2027)

| Dia    | Data       | Fase / Módulo                        | Aula                                                                                                                                                     | Vídeo  | Tempo Real (+40%) |
| :----- | :--------- | :----------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------- | :----: | :---------------: |
| Dia 78 | 13/02/2027 | NÍVEL 3 • Requisitos de Segurança    | Fundamentos dos requisitos de segurança; Integração dos requisitos ao SDLC; Requisitos regulatórios                                                      | 49 min |      69 min       |
| Dia 79 | 14/02/2027 | NÍVEL 3 • Requisitos de Segurança    | Definição de requisitos técnicos; Secure Defaults; Documentação, comunicação e manutenção                                                                | 48 min |      67 min       |
| Dia 80 | 15/02/2027 | NÍVEL 3 • OWASP ASVS                 | Introdução ao OWASP ASVS; Níveis de Verificação do ASVS (Parte 1/2)                                                                                      | 64 min |      90 min       |
| Dia 81 | 16/02/2027 | NÍVEL 3 • OWASP ASVS                 | Níveis de Verificação do ASVS (Parte 2/2); Estrutura, organização e uso do ASVS; Controles iniciais (Parte 1/2)                                          | 64 min |      90 min       |
| Dia 82 | 17/02/2027 | NÍVEL 3 • OWASP ASVS                 | Fundamentos e controles iniciais do ASVS (Parte 2/2); Controles de identidade, criptografia e comunicação segura; Governança e monitoramento (Parte 1/2) | 64 min |      90 min       |
| Dia 83 | 18/02/2027 | NÍVEL 3 • OWASP ASVS                 | Governança e monitoramento (Parte 2/2); Aplicações práticas do ASVS                                                                                      | 66 min |      92 min       |
| Dia 84 | 19/02/2027 | NÍVEL 3 • Gestão de Vulnerabilidades | Fundamentos da gestão de vulnerabilidades; Classificação e priorização (Parte 1/2)                                                                       | 65 min |      91 min       |

### Semana 13 (20/02/2027 a 26/02/2027)

| Dia    | Data       | Fase / Módulo                        | Aula                                                                                           | Vídeo  | Tempo Real (+40%) |
| :----- | :--------- | :----------------------------------- | :--------------------------------------------------------------------------------------------- | :----: | :---------------: |
| Dia 85 | 20/02/2027 | NÍVEL 3 • Gestão de Vulnerabilidades | Classificação e priorização (Parte 2/2); SLAs e governança; Frameworks de gestão (Parte 1/2)   | 65 min |      91 min       |
| Dia 86 | 21/02/2027 | NÍVEL 3 • Gestão de Vulnerabilidades | Frameworks de gestão de vulnerabilidades (Parte 2/2); Bug Bounty e VDP; Métricas e comunicação | 65 min |      91 min       |
| Dia 87 | 22/02/2027 | NÍVEL 3 • Programas de AppSec        | Fundamentos e objetivos de programas de AppSec; Estratégia, risco e alinhamento ao negócio     | 50 min |      70 min       |
| Dia 88 | 23/02/2027 | NÍVEL 3 • Programas de AppSec        | Modelos de maturidade em AppSec; Políticas, padrões e diretrizes de AppSec                     | 45 min |      63 min       |
| Dia 89 | 24/02/2027 | NÍVEL 3 • Programas de AppSec        | Security Champions; Integração de AppSec e construção de cultura; Métricas e melhoria contínua | 58 min |      81 min       |
| Dia 90 | 25/02/2027 | NÍVEL 3 • OWASP SAMM                 | Fundamentos do OWASP SAMM; Preparação para adoção do SAMM (Parte 1/2)                          | 67 min |      94 min       |
| Dia 91 | 26/02/2027 | NÍVEL 3 • OWASP SAMM                 | Preparação para adoção do SAMM (Parte 2/2); Função de negócios: Governança (Parte 1/2)         | 67 min |      94 min       |

### Semana 14 (27/02/2027 a 05/03/2027)

| Dia    | Data       | Fase / Módulo        | Aula                                                                                          | Vídeo  | Tempo Real (+40%) |
| :----- | :--------- | :------------------- | :-------------------------------------------------------------------------------------------- | :----: | :---------------: |
| Dia 92 | 27/02/2027 | NÍVEL 3 • OWASP SAMM | Função de negócios: Governança (Parte 2/2); Função de negócios: Design (Parte 1/2)            | 67 min |      94 min       |
| Dia 93 | 28/02/2027 | NÍVEL 3 • OWASP SAMM | Função de negócios: Design (Parte 2/2); Função de negócios: Implementação (Parte 1/2)         | 67 min |      94 min       |
| Dia 94 | 01/03/2027 | NÍVEL 3 • OWASP SAMM | Função de negócios: Implementação (Parte 2/2)                                                 | 67 min |      94 min       |
| Dia 95 | 02/03/2027 | NÍVEL 3 • OWASP SAMM | Função de negócios: Verificação (Parte 1/2)                                                   | 67 min |      94 min       |
| Dia 96 | 03/03/2027 | NÍVEL 3 • OWASP SAMM | Função de negócios: Verificação (Parte 2/2); Função de negócios: Operações (Parte 1/2)        | 67 min |      94 min       |
| Dia 97 | 04/03/2027 | NÍVEL 3 • OWASP SAMM | Função de negócios: Operações (Parte 2/2); Construindo o Roadmap de evolução SAMM (Parte 1/2) | 67 min |      94 min       |
| Dia 98 | 05/03/2027 | NÍVEL 3 • OWASP SAMM | Construindo o Roadmap de evolução SAMM (Parte 2/2)                                            | 67 min |      94 min       |

## Checklist de Progresso

Marque cada aula concluída trocando `[ ]` por `[x]`. O percentual de progresso é calculado pelos minutos de vídeo concluídos, não pela quantidade de aulas; o quadro também mostra os minutos realizados e o total por fase. O resumo e a data estimada para término são atualizados automaticamente quando você envia essa alteração para `main`. A previsão compara os dias do cronograma cobertos pelo conteúdo concluído com os dias corridos desde o início: cada dia adiantado antecipa o término em um dia, e cada dia de atraso o posterga. As datas do cronograma diário permanecem como planejadas. Para atualizar localmente, execute `python .github/scripts/update_progress.py`.

### BASE

#### Fundamentos de Segurança

**Ativos e a tríade CIA** — 98 min

- [x] Concluída

**Quem ataca, por quê e com quais armas** — 88 min

- [x] Concluída

**Anatomia de um ataque** — 81 min

- [x] Concluída

**Identidade e design seguro** — 108 min

- [ ] Concluída

**A vida de uma vulnerabilidade** — 97 min

- [ ] Concluída

**Risco, frameworks e o seu lugar na área** — 72 min

- [ ] Concluída

#### Linux para Segurança

**Terminal e sistema de arquivos com olhar de segurança** — 74 min

- [ ] Concluída

**Usuários, grupos e permissões** — 91 min

- [ ] Concluída

**Processos, serviços e portas** — 53 min

- [ ] Concluída

**O shell como ferramenta** — 69 min

- [ ] Concluída

**Logs e auditoria** — 38 min

- [ ] Concluída

**Investigação e Hardening de um servidor comprometido** — 50 min

- [ ] Concluída

#### Redes para Segurança

**Fundamentos de redes** — 25 min

- [ ] Concluída

**Camada de rede** — 30 min

- [ ] Concluída

**Camada de transporte** — 32 min

- [ ] Concluída

**Camada de aplicação** — 43 min

- [ ] Concluída

**Dispositivos de segurança de redes** — 39 min

- [ ] Concluída

**Proxy, VPN e segmentação de redes** — 24 min

- [ ] Concluída

**Análise de tráfego de redes** — 63 min

- [ ] Concluída

#### Criptografia

**Introdução à criptografia** — 40 min

- [ ] Concluída

**Criptografia simétrica** — 79 min

- [ ] Concluída

**Criptografia assimétrica** — 75 min

- [ ] Concluída

**Funções de hash** — 50 min

- [ ] Concluída

**Assinaturas digitais, certificados e PKI** — 55 min

- [ ] Concluída

**Utilização da criptografia e boas práticas** — 58 min

- [ ] Concluída

**O futuro da criptografia** — 59 min

- [ ] Concluída

### NÍVEL 1

#### SSDLC e AppSec

**Introdução ao AppSec e ao SSDLC** — 32 min

- [ ] Concluída

**Requisitos e design seguro** — 31 min

- [ ] Concluída

**Desenvolvimento seguro** — 24 min

- [ ] Concluída

**Testes de segurança** — 42 min

- [ ] Concluída

**Segurança na implantação, operação e manutenção** — 12 min

- [ ] Concluída

**Frameworks de maturidade e cultura em AppSec** — 23 min

- [ ] Concluída

#### OWASP Top 10

**Fundamentos de codificação segura** — 28 min

- [ ] Concluída

**A01: Broken Access Control** — 39 min

- [ ] Concluída

**A02: Cryptographic Failures** — 18 min

- [ ] Concluída

**A03: Injection** — 19 min

- [ ] Concluída

**A04: Insecure Design** — 16 min

- [ ] Concluída

**A05: Security Misconfiguration** — 24 min

- [ ] Concluída

**A06: Vulnerable and Outdated Components** — 21 min

- [ ] Concluída

**A07: Identification and Authentication Failures** — 16 min

- [ ] Concluída

**A08: Software and Data Integrity Failures** — 14 min

- [ ] Concluída

**A09: Security Logging and Monitoring Failures** — 17 min

- [ ] Concluída

**A10: Server-Side Request Forgery** — 15 min

- [ ] Concluída

#### Segurança Web

**Arquitetura da segurança Web** — 74 min

- [ ] Concluída

**Prevenindo ataques de injection** — 53 min

- [ ] Concluída

**Combatendo XSS** — 46 min

- [ ] Concluída

**Autenticação em aplicações Web** — 59 min

- [ ] Concluída

**Autorização em aplicações Web** — 29 min

- [ ] Concluída

**Segurança no client-side** — 32 min

- [ ] Concluída

**Segurança em upload de arquivos** — 42 min

- [ ] Concluída

**Combatendo CSRF e SSRF** — 32 min

- [ ] Concluída

**CORS e Open Redirect** — 34 min

- [ ] Concluída

#### Segurança de APIs

**Fundamentos de segurança em APIs** — 38 min

- [ ] Concluída

**API1:2023 – Broken Object Level Authorization** — 30 min

- [ ] Concluída

**API2:2023 – Broken Authentication** — 59 min

- [ ] Concluída

**API3:2023 – Broken Object Property Level Authorization** — 15 min

- [ ] Concluída

**API4:2023 – Unrestricted Resource Consumption** — 20 min

- [ ] Concluída

**API5:2023 – Broken Function Level Authorization** — 27 min

- [ ] Concluída

**API6:2023 – Unrestricted Access to Sensitive Business Flows** — 23 min

- [ ] Concluída

**API7:2023 – Server Side Request Forgery** — 19 min

- [ ] Concluída

**API8:2023 – Security Misconfiguration** — 36 min

- [ ] Concluída

**API9:2023 – Improper Inventory Management** — 23 min

- [ ] Concluída

**API10:2023 – Unsafe Consumption of APIs** — 33 min

- [ ] Concluída

**Segurança em GraphQL** — 22 min

- [ ] Concluída

#### Gestão de Segredos

**Fundamentos de gestão de segredos** — 30 min

- [ ] Concluída

**Boas e más práticas para lidar com segredos** — 20 min

- [ ] Concluída

**Introdução ao HashiCorp Vault** — 27 min

- [ ] Concluída

**Controle de acesso ao Vault** — 49 min

- [ ] Concluída

**Rotação, revogação e segredos dinâmicos** — 28 min

- [ ] Concluída

**Detecção de segredos em código-fonte** — 16 min

- [ ] Concluída

#### Modelagem de Ameaças

**Introdução à modelagem de ameaças** — 24 min

- [ ] Concluída

**Passo 1 - Decompondo a aplicação** — 48 min

- [ ] Concluída

**Passo 2 - Determinar e categorizar as ameaças** — 28 min

- [ ] Concluída

**Mitigando riscos #1** — 36 min

- [ ] Concluída

**Mitigando riscos #2** — 34 min

- [ ] Concluída

### NÍVEL 2

#### SAST

**Fundamentos da análise estática** — 39 min

- [ ] Concluída

**Ferramentas SAST** — 34 min

- [ ] Concluída

**Gestão de resultados** — 34 min

- [ ] Concluída

**Customização de regras e políticas** — 23 min

- [ ] Concluída

**SAST integrado ao pipeline** — 34 min

- [ ] Concluída

#### SCA

**Fundamentos da composição de software** — 16 min

- [ ] Concluída

**Ferramentas de SCA** — 26 min

- [ ] Concluída

**Gerenciamento de licenças e riscos de conformidade** — 14 min

- [ ] Concluída

**Estratégias de remediação e gerenciamento** — 25 min

- [ ] Concluída

**Automação e SBOM** — 18 min

- [ ] Concluída

#### DAST

**Fundamentos do DAST** — 48 min

- [ ] Concluída

**DAST em aplicações com autenticação** — 18 min

- [ ] Concluída

**DAST para API's** — 22 min

- [ ] Concluída

**Gestão de resultados e achados** — 40 min

- [ ] Concluída

**Automação de DAST em CI/CD** — 47 min

- [ ] Concluída

#### Segurança em CI/CD

**Introdução à segurança em CI/CD** — 50 min

- [ ] Concluída

**Protegendo o ambiente de CI/CD** — 53 min

- [ ] Concluída

**Gestão de segredos em CI/CD** — 39 min

- [ ] Concluída

**SAST e SCA em pipelines** — 43 min

- [ ] Concluída

**DAST e testes de segurança em pipelines** — 37 min

- [ ] Concluída

**Security Gates e gestão de resultados** — 34 min

- [ ] Concluída

#### Segurança Mobile

**Introdução à segurança Mobile** — 44 min

- [ ] Concluída

**OWASP Mobile Top 10** — 32 min

- [ ] Concluída

**MASA - Análise estática de segurança Mobile** — 106 min

- [ ] Concluída

**MADA - Análise dinâmica de segurança mobile** — 115 min

- [ ] Concluída

**Proteção de dados e comunicação segura** — 54 min

- [ ] Concluída

**Hardening, prevenção de tampering e RASP** — 49 min

- [ ] Concluída

### NÍVEL 3

#### Logging e Observabilidade

**Fundamentos de logging para AppSec** — 44 min

- [ ] Concluída

**Monitoramento de segurança de aplicações** — 38 min

- [ ] Concluída

**Métricas e KPIs em AppSec** — 30 min

- [ ] Concluída

**Dashboards e relatórios de AppSec** — 31 min

- [ ] Concluída

**Comunicação estratégica em AppSec** — 29 min

- [ ] Concluída

**Playbooks de respostas a incidentes em AppSec** — 36 min

- [ ] Concluída

#### Requisitos de Segurança

**Fundamentos dos requisitos de segurança** — 13 min

- [ ] Concluída

**Integração dos requisitos ao SDLC** — 14 min

- [ ] Concluída

**Requisitos regulatórios e de conformidade** — 22 min

- [ ] Concluída

**Definição de requisitos técnicos de segurança** — 22 min

- [ ] Concluída

**Secure Defaults** — 12 min

- [ ] Concluída

**Documentação, comunicação e manutenção** — 14 min

- [ ] Concluída

#### OWASP ASVS

**Introdução ao OWASP ASVS** — 36 min

- [ ] Concluída

**Níveis de Verificação do ASVS** — 44 min

- [ ] Concluída

**Estrutura, organização e uso do ASVS** — 30 min

- [ ] Concluída

**Fundamentos e controles iniciais do ASVS** — 42 min

- [ ] Concluída

**Controles de identidade, criptografia e comunicação segura** — 38 min

- [ ] Concluída

**Governança e monitoramento** — 29 min

- [ ] Concluída

**Aplicações práticas do ASVS** — 39 min

- [ ] Concluída

#### Gestão de Vulnerabilidades

**Fundamentos da gestão de vulnerabilidades** — 32 min

- [ ] Concluída

**Classificação e priorização** — 36 min

- [ ] Concluída

**SLAs e governança de remediação** — 53 min

- [ ] Concluída

**Frameworks de gestão de vulnerabilidades** — 23 min

- [ ] Concluída

**Bug Bounty e VDP** — 24 min

- [ ] Concluída

**Métricas e comunicação** — 27 min

- [ ] Concluída

#### Programas de AppSec

**Fundamentos e objetivos de programas de AppSec** — 24 min

- [ ] Concluída

**Estratégia, risco e alinhamento ao negócio** — 26 min

- [ ] Concluída

**Modelos de maturidade em AppSec** — 18 min

- [ ] Concluída

**Políticas, padrões e diretrizes de AppSec** — 27 min

- [ ] Concluída

**Security Champions** — 26 min

- [ ] Concluída

**Integração de AppSec e construção de cultura** — 15 min

- [ ] Concluída

**Métricas e melhoria contínua** — 17 min

- [ ] Concluída

#### OWASP SAMM

**Fundamentos do OWASP SAMM** — 33 min

- [ ] Concluída

**Preparação para adoção do SAMM** — 43 min

- [ ] Concluída

**Função de negócios: Governança** — 102 min

- [ ] Concluída

**Função de negócios: Design** — 88 min

- [ ] Concluída

**Função de negócios: Implementação** — 69 min

- [ ] Concluída

**Função de negócios: Verificação** — 84 min

- [ ] Concluída

**Função de negócios: Operações** — 80 min

- [ ] Concluída

**Construindo o Roadmap de evolução SAMM** — 104 min

- [ ] Concluída
