#!/usr/bin/env python3
"""
Script de inicialização da estrutura do repositório de estudos em AppSec.
Cria todas as pastas dos módulos, arquivos README.md iniciais, .gitignore e move o TEMPLATE_AULA.md.
"""

import os
import shutil

ESTRUTURA = {
    "00-base": {
        "titulo": "Fase 00 - Base de Segurança",
        "modulos": [
            ("01-fundamentos-seguranca", "Fundamentos de Segurança"),
            ("02-linux-hardening", "Linux e Hardening"),
            ("03-redes-seguranca", "Redes e Análise de Tráfego"),
            ("04-criptografia", "Criptografia e PKI"),
        ],
    },
    "01-nivel-1": {
        "titulo": "Fase 01 - Nível 1 (Fundamentos de AppSec)",
        "modulos": [
            ("01-appsec-ssdlc", "Introdução ao AppSec e SSDLC"),
            ("02-owasp-top-10", "OWASP Top 10 & Codificação Segura"),
            ("03-seguranca-web", "Segurança em Aplicações Web"),
            ("04-seguranca-apis", "Segurança em APIs & GraphQL"),
            ("05-gestao-segredos", "Gestão de Segredos & Vault"),
            ("06-modelagem-ameacas", "Modelagem de Ameaças"),
        ],
    },
    "02-nivel-2": {
        "titulo": "Fase 02 - Nível 2 (Automação, CI/CD e Mobile)",
        "modulos": [
            ("01-sast", "SAST - Análise Estática"),
            ("02-sca", "SCA - Composição de Software e SBOM"),
            ("03-dast", "DAST - Análise Dinâmica"),
            ("04-seguranca-cicd", "Segurança em Pipelines CI/CD"),
            ("05-seguranca-mobile", "Segurança Mobile (MASA/MADA)"),
        ],
    },
    "03-nivel-3": {
        "titulo": "Fase 03 - Nível 3 (Governança, ASVS e SAMM)",
        "modulos": [
            ("01-observabilidade-incidentes", "Logging, Monitoramento e Resposta a Incidentes"),
            ("02-requisitos-seguranca", "Requisitos de Segurança e Conformidade"),
            ("03-owasp-asvs", "OWASP ASVS"),
            ("04-gestao-vulnerabilidades", "Gestão de Vulnerabilidades e Bug Bounty"),
            ("05-programas-appsec", "Programas de AppSec e Security Champions"),
            ("06-owasp-samm", "OWASP SAMM"),
        ],
    },
}

GITIGNORE_CONTENT = """# Variáveis de ambiente e segredos locais
.env
.env.*
*.pem
*.key
*.crt
*.p12
*.pfx
*secret*
*credentials*

# Python
__pycache__/
*.py[cod]
venv/
.venv/

# Ferramentas de análise / relatórios temporários
*.pcap
*.pcapng
*.sarif
zap_report*
semgrep_results*

# Sistemas Operacionais e IDEs
.DS_Store
Thumbs.db
.vscode/
.idea/
"""


def criar_estrutura():
    print("🚀 Iniciando criação da estrutura do repositório de AppSec...")

    for fase_dir, dados in ESTRUTURA.items():
        os.makedirs(fase_dir, exist_ok=True)
        fase_readme = os.path.join(fase_dir, "README.md")
        if not os.path.exists(fase_readme):
            with open(fase_readme, "w", encoding="utf-8") as f:
                f.write(f"# {dados['titulo']}\n\nAnotações e laboratórios desta fase.\n")

        for mod_dir, mod_nome in dados["modulos"]:
            caminho_mod = os.path.join(fase_dir, mod_dir)
            os.makedirs(caminho_mod, exist_ok=True)
            mod_readme = os.path.join(caminho_mod, "README.md")
            if not os.path.exists(mod_readme):
                with open(mod_readme, "w", encoding="utf-8") as f:
                    f.write(f"# {mod_nome}\n\n## Resumo do Módulo\n\n- [ ] Aulas concluídas\n- [ ] Laboratórios práticos realizados\n")

    os.makedirs("labs", exist_ok=True)
    labs_readme = os.path.join("labs", "README.md")
    if not os.path.exists(labs_readme):
        with open(labs_readme, "w", encoding="utf-8") as f:
            f.write("# Laboratórios Práticos e Write-ups\n\nRepositório de desafios, ambientes vulneráveis e provas de conceito.\n")

    os.makedirs("docs", exist_ok=True)
    if os.path.exists("TEMPLATE_AULA.md"):
        destino_template = os.path.join("docs", "TEMPLATE_AULA.md")
        shutil.move("TEMPLATE_AULA.md", destino_template)
        print(f"📄 TEMPLATE_AULA.md movido para {destino_template}")

    if not os.path.exists(".gitignore"):
        with open(".gitignore", "w", encoding="utf-8") as f:
            f.write(GITIGNORE_CONTENT)
        print("🛡️  Arquivo .gitignore criado com regras de segurança.")

    print("✅ Estrutura criada com sucesso!")
    print('💡 Próximo passo: execute git init && git add . && git commit -m "chore: estrutura inicial do plano de estudos"')


if __name__ == "__main__":
    criar_estrutura()
