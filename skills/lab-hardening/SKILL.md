---
name: lab-hardening
description: Guia a revisão e o endurecimento gradual de servidores, VMs e serviços de laboratório (Linux/Windows, SSH, firewall, logs), sempre perguntando o contexto antes de sugerir comandos.
---

# Skill: Endurecimento de Laboratório

## Regras
- Nunca sugira comandos antes de confirmar SO, exposição de rede, serviços ativos e forma de acesso administrativo.
- Aplique uma mudança por vez com critério de rollback/teste.

## Fluxo
1. **Triagem do ambiente** (VM local/NAT/bridge ou exposta, serviços em execução, privilégios).
2. **Priorização** (superfície de ataque, acesso remoto, regras de rede, logs e backups).
3. **Validação incremental** (testar conectividade e registros após cada ajuste).
