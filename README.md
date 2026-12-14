# Agente de WhatsApp para clínicas

Projeto demonstrável de agente de atendimento para clínicas: simula
respostas rápidas, fluxo de agendamento e escalação para humano quando
precisa. Ainda não é integração real com o WhatsApp nem sistema em uso
por cliente — é a lógica do agente, testável localmente, pronta para ser
conectada a um canal de verdade.

## O problema

Clínica perde paciente porque o WhatsApp demora a responder — e um agente
sem trava é perigoso: pode "diagnosticar" sintoma ou prometer horário que
não existe.

## A solução

- **Classificação de intenção determinística** (agendar, remarcar, preço,
  endereço...) — a decisão de segurança não fica a cargo do LLM.
- **Guardrails primeiro:** urgência e dúvida clínica vencem qualquer outra
  intenção e escalam para humano. O agente nunca diagnostica nem indica
  medicação.
- **Avaliação medida:** `avaliacao.py` roda casos rotulados e reporta a
  acurácia, para a qualidade ser número, não impressão.

A camada de linguagem natural (LLM) entra na redação das respostas depois
da classificação, mantendo o fluxo sob controle.

## Como rodar

```bash
python agente.py      # exemplos de conversa
python avaliacao.py   # eval do classificador
pytest                # testes, incluindo os de segurança
```

Somente biblioteca padrão do Python.
