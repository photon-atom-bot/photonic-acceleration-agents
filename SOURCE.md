# Proveniência e status — photonic-acceleration-agents

- Origem: `https://github.com/alexandrepedrosaai/Windows-AGI-Mesh`
- Caminho: `Windows-AGI-Mesh-Quantum/src/PhotonicAcceleration/agents`
- Commit imutável do snapshot: `6f2aef13e5d1c9a573dbf62b6fb4cacfe61e659a`
- Função deste consumidor: Adaptador HTTP de evento de agente para endpoint Mesh configurável. O snapshot upstream bruto fica preservado e a cópia consumida corrige o handler e adiciona timeout/configuração; isso não representa aceleração fotônica real.
- Uso: Testes mockados do contrato HTTP de entrada/saída do adaptador, sem endpoint externo.
- Estado do grafo: snapshot copiado; dependência upstream por reusable workflow **pendente**. Não há aresta afirmada nem alvo `uses:` quebrado.
- Workflow exclusivo planejado na origem: `.github/workflows/agi-mesh-photonic-acceleration-agents.yml` — ainda precisa ser criado/revisado/testado na origem antes de qualquer referência.

Delta consumidor: `src/copilotagentbridge.py` é uma adaptação local corrigindo o nome da função/variável, usando endpoint configurável, timeout e `raise_for_status`; o original sem alteração está preservado em `upstream/`.
