# Plano de Estudos — Application Security (AppSec)

<<<<<<< HEAD
<!-- PROGRESS_BAR_START -->
## 📊 Progresso Geral

**Concluído:** `0/0` aulas — `[░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░] 0.0%`

| Fase | Progresso | Concluídas |
| :--- | :--- | :---: |
<!-- PROGRESS_BAR_END -->

=======
![Foco](https://shields.io)
![Status](https://shields.io)
![Início](https://shields.io)
![Término](https://shields.io)
![Gitleaks](https://shields.io)

<!-- PROGRESS_START -->

### Acompanhamento de Progresso

![Progresso Geral](https://shields.io)
![Base](https://shields.io)
![Nível 1](https://shields.io)
![Nível 2](https://shields.io)
![Nível 3](https://shields.io)

<!-- PROGRESS_END -->
>>>>>>> 17bc6ca (feat: update progress tracking and badges in README)

- **Início:** 28/11/2026
- **Término estimado:** 05/03/2027 (14 semanas / 98 dias)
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
│   ├── scripts/
│   │   └── update_progress.py
│   └── workflows/
│       └── update-progress.yml
├── docs/
│   └── TEMPLATE_AULA.md
├── 00-base/
├── 01-nivel-1/
├── 02-nivel-2/
├── 03-nivel-3/
├── labs/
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
| Dia 49 | 15/01/2027 | NÍVEL 1 • Gestão de Segredos   | Fundamentos de gestão de segredos; Boas e más práticas para lidar com segredos; Introdução ao HashiCorp Vault                                         | 77 min |      108 min      |

### Semana 08 (16/01/2027 a 22/01/2027)

| Dia    | Data       | Fase / Módulo                  | Aula                                                                                  | Vídeo  | Tempo Real (+40%) |
| :----- | :--------- | :----------------------------- | :------------------------------------------------------------------------------------ | :----: | :---------------: |
| Dia 50 | 16/01/2027 | NÍVEL 1 • Gestão de Segredos   | Controle de acesso ao Vault                                                           | 49 min |      69 min       |
| Dia 51 | 17/01/2027 | NÍVEL 1 • Gestão de Segredos   | Rotação, revogação e segredos dinâmicos; Detecção de segredos em código-fonte         | 44 min |      62 min       |
| Dia 52 | 18/01/2027 | NÍVEL 1 • Modelagem de Ameaças | Introdução à modelagem de ameaças; Passo 1 - Decompondo a aplicação (1/2)             | 48 min |      67 min       |
| Dia 53 | 19/01/2027 | NÍVEL 1 • Modelagem de Ameaças | Passo 1 - Decompondo a aplicação (2/2); Passo 2 - Determinar e categorizar as ameaças | 52 min |      73 min       |
| Dia 54 | 20/01/2027 | NÍVEL 1 • Modelagem de Ameaças | Mitigando riscos #1; Mitigando riscos #2                                              | 70 min |      98 min       |
| Dia 55 | 21/01/2027 | NÍVEL 2 • SAST                 | Fundamentos da análise estática; Ferramentas SAST                                     | 73 min |      102 min      |
| Dia 56 | 22/01/2027 | NÍVEL 2 • SAST                 | Gestão de resultados; Customização de regras e políticas                              | 57 min |      80 min       |

### Semana 09 (23/01/2027 a 29/01/2027)

| Dia    | Data       | Fase / Módulo        | Aula                                                                                  | Vídeo  | Tempo Real (+40%) |
| :----- | :--------- | :------------------- | :------------------------------------------------------------------------------------ | :----: | :---------------: |
| Dia 57 | 23/01/2027 | NÍVEL 2 • SAST / SCA | SAST integrado ao pipeline; Fundamentos da composição de software; Ferramentas de SCA | 76 min |      106 min      |