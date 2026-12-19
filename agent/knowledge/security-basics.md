# Base de Conhecimento — Fundamentos de Segurança

Referência defensiva utilizada pelo **CyberGuard Agent Lab** durante revisões de código, triagens de infraestrutura e comparações de risco.

## Conceitos fundamentais

- **Vulnerabilidade:** fraqueza em código, configuração ou processo que pode ser explorada. *(Ex.: concatenar entrada de usuário direto em comando SQL.)*
- **Ameaça:** agente, evento ou técnica capaz de explorar uma vulnerabilidade. *(Ex.: automações tentando burlar formulários de login ou portas expostas.)*
- **Risco:** combinação prática entre a chance de exploração e o dano potencial.
  - Fórmula de apoio: `Risco = Probabilidade × Impacto`

## Tríade CID

| Pilar | Objetivo | Exemplo de impacto |
|-------|----------|--------------------|
| **Confidencialidade** | Restringir acesso a quem tem permissão | Exposição de credenciais ou dados pessoais |
| **Integridade** | Preservar autenticidade e exatidão dos dados | Alteração ou exclusão indevida de registros |
| **Disponibilidade** | Manter serviços operacionais quando exigido | Indisponibilidade de autenticação ou queda do serviço |

## Escala de severidade

- **Probabilidade:** Baixa / Média / Alta (considera exposição, autenticação e simplicidade de acionamento).
- **Impacto:** Baixo / Médio / Alto / Crítico (considera dados sensíveis, controle de acesso e continuidade).
- **Severidade Final:** Baixa / Média / Alta / Crítico (síntese para priorizar correções).

## Referências MITRE ATT&CK (estudo defensivo)

- **T1190 — Exploit Public-Facing Application:** falha em aplicação acessível pela rede.
- **T1078 — Valid Accounts:** uso indevido de credenciais válidas, fracas ou contornadas.
- **T1021 — Remote Services:** serviços remotos mal segmentados ou expostos.

## Práticas defensivas essenciais

- Consultas parametrizadas (`Prepared Statements`) e validação estrita de entrada.
- Mensagens de erro genéricas (sem vazar estrutura de banco ou stack trace).
- Princípio do menor privilégio em contas, serviços e bancos.
- Segmentação de rede, firewall, atualização de pacotes, logs e backups testados.
