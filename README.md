# 🛡️ CyberGuard Agent Lab

Evolução autoral do repositório base [digitalinnovationone/dio-agent](https://github.com/digitalinnovationone/dio-agent) para o Bootcamp da **DIO**, transformando o agente em um mentor de **defesa cibernética (AppSec, análise de vulnerabilidades e endurecimento de laboratórios)**.

## Por que esta especialização foi criada

Em vez de responder direto com comandos prontos, o agente aprende por arquivos Markdown a:
- Coletar contexto antes de sugerir qualquer ação;
- Avaliar falhas com **Ficha de Risco Padronizada** (Impacto, Probabilidade, Severidade e tríade CID);
- Guiar a correção e pedir nova varredura para confirmar a mitigação.

## Arquivos criados e alterados

- `AGENTS.md` e `CLAUDE.md`: regras centrais, limites defensivos e tabela de skills.
- `agent/persona.md`: tom e postura de mentor de AppSec/Blue Team.
- `agent/knowledge/security-basics.md` (e bases da DIO): fundamentos, CID, escala de risco, MITRE ATT&CK e boas práticas.
- `skills/vulnerability-analysis/`: skill principal (`SKILL.md` com `name` e `description` + `README.md`).
- `skills/lab-hardening/` e `skills/secops-study-path/`: melhorias autorais para hardening gradual e trilhas de estudo.
- `lab/auth_inseguro.py` e `lab/auth_seguro.py`: cenário de teste antes/depois de SQL Injection em laboratório.

## Como rodar no Hermes (Windows 11 + VS Code)

1. Extraia o ZIP e abra a pasta `cyberguard-agent-lab` no **VS Code** (**Arquivo → Abrir Pasta**).
2. Abra o terminal integrado na raiz do projeto (onde está `AGENTS.md`).
3. Inicie o `hermes` (conforme https://hermes-agent.nousresearch.com/docs) e execute os testes de análise, revalidação e triagem de contexto.

## Evidências e prints

Prints dos Prompts para a IA Hermes:

- Análise de `lab/auth_inseguro.py` com Ficha de Risco  
  ![Análise de lab/auth_inseguro.py](images/01-analise-inicial.png)

- Nova varredura em `lab/auth_seguro.py`  
  ![Nova varredura em lab/auth_seguro.py](images/03-nova-varredura.png)

- Triagem de contexto em servidor de laboratório  
  ![Triagem de contexto em servidor Ubuntu](images/05-triagem-servidor-ubuntu.png)

- Revisão da skill e perguntas por etapa  
  ![Revisão da skill vulnerability-analysis](images/08-perguntas-por-etapa.png)

## Aviso ético

Conteúdo restrito a estudo defensivo em códigos e ambientes de laboratório próprios e autorizados.
