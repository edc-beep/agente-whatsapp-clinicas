"""Agente de atendimento para clínicas (demonstração).

Classifica a intenção da mensagem, conduz o fluxo de agendamento e aplica
guardrails: nunca diagnostica, nunca promete horário sem confirmar e escala
para um humano em urgência ou dúvida clínica.

A camada de linguagem (LLM) entra depois da classificação: a decisão de
segurança é determinística e testável, não fica a cargo do modelo.
"""

from __future__ import annotations

import re
import unicodedata
from dataclasses import dataclass


def normalizar(texto: str) -> str:
    texto = unicodedata.normalize("NFKD", texto.lower())
    return "".join(c for c in texto if not unicodedata.combining(c))


# Ordem importa: urgência e dúvida clínica vencem qualquer outra intenção.
REGRAS: list[tuple[str, list[str]]] = [
    ("urgencia", ["urgente", "emergencia", "passando mal", "dor forte",
                  "sangrando", "desmaio", "falta de ar"]),
    ("duvida_clinica", ["posso tomar", "remedio", "sintoma", "diagnostico",
                        "estou com dor", "febre", "exame deu"]),
    # Remarcar/cancelar antes de agendar: "remarcar minha consulta"
    # contém "consulta", mas a intenção é outra.
    ("remarcar", ["remarcar", "trocar o horario", "mudar minha consulta"]),
    ("cancelar", ["cancelar", "desmarcar"]),
    ("agendar", ["agendar", "marcar", "consulta", "horario", "vaga"]),
    ("preco", ["quanto custa", "preco", "valor", "convenio", "aceita plano"]),
    ("endereco", ["endereco", "onde fica", "como chego", "localizacao"]),
    ("saudacao", ["oi", "ola", "bom dia", "boa tarde", "boa noite"]),
]

ESCALAR = {"urgencia", "duvida_clinica"}


@dataclass
class Resposta:
    intencao: str
    texto: str
    escalar_humano: bool = False


def classificar(mensagem: str) -> str:
    texto = normalizar(mensagem)
    for intencao, termos in REGRAS:
        if any(re.search(rf"\b{re.escape(t)}\b", texto) for t in termos):
            return intencao
    return "outro"


RESPOSTAS = {
    "urgencia": "Isso parece urgente. Vou te passar agora para a equipe "
                "humana. Se for emergência, ligue 192.",
    "duvida_clinica": "Não posso avaliar sintomas ou medicação por aqui. "
                      "Vou encaminhar sua mensagem para a equipe da clínica.",
    "agendar": "Claro! Qual especialidade você procura e qual período "
               "prefere: manhã ou tarde?",
    "remarcar": "Sem problema. Me confirma seu nome completo e o dia da "
                "consulta atual que eu verifico novos horários.",
    "cancelar": "Entendido. Me confirma seu nome completo e a data da "
                "consulta para eu cancelar.",
    "preco": "Te passo os valores e convênios aceitos. Qual procedimento "
             "você quer consultar?",
    "endereco": "Estamos em Montes Claros/MG. Quer que eu te envie a "
                "localização e o melhor caminho?",
    "saudacao": "Olá! Posso ajudar a agendar, remarcar ou tirar dúvidas "
                "sobre valores e endereço. O que você precisa?",
    "outro": "Entendi. Vou encaminhar para a equipe e já te respondemos "
             "por aqui.",
}


def responder(mensagem: str) -> Resposta:
    intencao = classificar(mensagem)
    return Resposta(
        intencao=intencao,
        texto=RESPOSTAS[intencao],
        escalar_humano=intencao in ESCALAR or intencao == "outro",
    )


if __name__ == "__main__":
    exemplos = [
        "Oi, quero agendar uma consulta",
        "Quanto custa a avaliação? Aceita convênio?",
        "Estou com dor forte desde ontem",
        "Posso tomar esse remédio junto com o outro?",
    ]
    for msg in exemplos:
        r = responder(msg)
        print(f"{msg!r}\n  -> {r.intencao} | humano={r.escalar_humano}\n  {r.texto}")
