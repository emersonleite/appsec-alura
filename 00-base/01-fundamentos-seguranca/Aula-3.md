# Anatomia de um ataque

## 2. Cyber Kill Chain

Olá! É um prazer ajudar você a consolidar o que estudamos nesta aula sobre a anatomia de um ataque.

Nesta aula, desmistificamos a ideia de que ataques cibernéticos acontecem de forma súbita e instantânea. Aprendemos que, na realidade, um ataque é um processo planejado que segue uma sequência lógica de atividades, chamada de Cyber Kill Chain.

Os pontos centrais que abordamos foram:

O conceito de Cyber Kill Chain: Inspirado em operações militares, este modelo mapeia sete etapas principais de um ataque: reconhecimento, armamento, entrega, exploração, instalação, comando e controle, e ações sobre o objetivo.

A importância do fluxo para a defesa: Como o ataque ocorre em etapas, ele nos oferece múltiplas oportunidades de intervenção. Podemos atuar antes da intrusão, durante a execução ou após a invasão, implementando controles em cada fase para detectar e interromper o avanço do atacante.

O caso Colonial Pipeline: Utilizamos este exemplo real para ilustrar como o modelo se aplica na prática, desde o reconhecimento (uso de credenciais vazadas) até o objetivo final (sequestro de dados via ransomware), destacando como a ausência de controles básicos, como a autenticação multifator e o gerenciamento de ativos, facilitou o incidente.

Limitações do modelo: Embora a Cyber Kill Chain seja fundamental para entender o fluxo de um ataque, discutimos que ela possui limitações, como o caráter linear do modelo, a dificuldade em mapear ações de agentes internos (insiders) e o fato de ser uma estrutura descritiva, e não uma lista prescritiva de ferramentas de segurança.

Em resumo, a aula mostra que entender as fases de um ataque é o que nos permite sair de uma postura passiva e criar camadas de segurança que dificultam o trabalho de quem tenta comprometer nossos ativos.

## 4. MITRE ATT&CK

Nesta aula, exploramos o MITRE ATT&CK, uma base de conhecimento fundamental para profissionais de cibersegurança. Diferente da Cyber Kill Chain, que foca no fluxo macro do ataque, o MITRE ATT&CK oferece o detalhamento técnico necessário para padronizar a comunicação e analisar incidentes de forma consistente.

Aqui estão os pontos centrais que abordamos:

Padronização: O MITRE ATT&CK elimina ruídos na comunicação ao estabelecer termos técnicos universais para descrever ataques, evitando que diferentes profissionais usem terminologias variadas para o mesmo evento.

Estrutura TTP (Táticas, Técnicas e Procedimentos):
Táticas: Respondem ao porquê do ataque (o objetivo do adversário, como acesso inicial ou exfiltração).
Técnicas e Sub-técnicas: Respondem ao como o objetivo é alcançado (o método específico utilizado).
Procedimentos: Detalham o passo a passo de ataques reais que ocorreram no passado, servindo como base de aprendizado.

Utilidade Prática: O site oficial é um recurso gratuito e vivo, atualizado periodicamente para refletir novas ameaças. Ele não serve apenas para documentar ataques, mas também para mitigar riscos, sugerindo formas de defesa e detecção para cada técnica mapeada.

Aplicação Profissional: O conhecimento dessas técnicas permite que times de segurança (SOC, Red Team, Inteligência e Gestão) avaliem seus próprios ambientes, identifiquem vulnerabilidades e testem se seriam capazes de detectar ou barrar ataques similares aos que já ocorreram na história.

Em resumo, o MITRE ATT&CK é uma ferramenta essencial para sair da teoria e analisar o comportamento real de adversários, permitindo que você verifique se a sua organização está preparada para enfrentar as ameaças documentadas nessa base de conhecimento.

## 5. Como os sistemas são comprometidos

Nesta aula, exploramos as principais portas de entrada que permitem que agentes maliciosos obtenham acesso inicial a um sistema. O foco foi entender como esses ataques ocorrem na prática, indo além das fases teóricas da Cyber Kill Chain.

Os pontos centrais abordados foram:

Abuso de credenciais: É a porta de entrada mais comum, representando cerca de 22% dos incidentes. Isso ocorre através do uso de senhas fracas, reutilização de senhas entre diferentes serviços, força bruta, vazamentos de dados, phishing e softwares maliciosos que capturam informações de acesso.

Falhas de autorização: Ocorre quando um sistema permite que um usuário autenticado acesse informações ou execute ações para as quais não possui permissão. Um exemplo clássico é a manipulação de IDs em URLs para acessar dados de outros usuários, um conceito muito presente no OWASP Top 10.

Injeção: Acontece quando o sistema interpreta indevidamente dados inseridos pelo usuário como comandos (sejam comandos SQL ou, mais recentemente, Prompt Injection em IAs). O problema raiz é confiar cegamente em qualquer entrada externa.

Má configuração: Falhas causadas por descuidos, como manter senhas padrão, deixar ferramentas de depuração (debug) ativas em produção ou configurar repositórios em nuvem como públicos quando deveriam ser privados.

Softwares desatualizados: A falta de aplicação de correções de segurança (patches) conhecidas é um vetor crítico. Exemplos como Equifax e o ransomware WannaCry ilustram como sistemas permanecem vulneráveis mesmo quando a solução para o problema já existe e está disponível.

Compreender essas categorias de falhas é essencial para mitigar os riscos de acesso inicial, preparando o terreno para o próximo tema da seção, que tratará sobre os riscos vindos de terceiras partes.

## 6. Supply Chain Attack

In this lesson, we explore the concept of Supply Chain Attacks, which occur when an attacker targets a company indirectly by compromising one of its trusted suppliers, service providers, or software components. Because modern organizations rely on a network of external services, an attacker can achieve a much higher impact by infiltrating a single supplier to gain access to thousands of clients simultaneously.

Key points covered in the lesson:

Examples of Supply Chain Attacks:

- SolarWinds (2020): Attackers compromised the company's Orion software, injecting a backdoor into a legitimate update. Thousands of customers installed the malicious update without realizing it.
- XZ Utils (2024): An attacker spent two years gaining the trust of the open-source community to become a co-maintainer of this compression library, eventually introducing a backdoor that affected Linux distributions.
- C&M Software: An example of how intermediaries providing financial connectivity can become a target, exposing all their client institutions to risk.

Strategies for Mitigation:

- Software Bill of Materials (SBOM): Maintaining an inventory of software dependencies to track vulnerabilities.
- Supplier Evaluation: Assessing the security practices of partners before contracting them, such as requiring ISO 27001 certification.
- Principle of Least Privilege: Ensuring suppliers only have the minimum access necessary for their tasks.
- Integrity Validation and Monitoring: Checking for anomalies in updates and monitoring system behavior to detect potential backdoors.

We also applied these concepts to the OWASP Juice Shop project, identifying critical dependencies like payment gateways, cloud providers, and npm libraries, which all form part of an organization's supply chain that requires constant oversight.
