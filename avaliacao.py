"""Avaliação do classificador com casos rotulados (eval simples)."""

from agente import classificar

CASOS = [
    ("oi, bom dia", "saudacao"),
    ("quero agendar uma consulta", "agendar"),
    ("tem horário na sexta de manhã?", "agendar"),
    ("preciso remarcar minha consulta", "remarcar"),
    ("vou cancelar a consulta de amanhã", "cancelar"),
    ("quanto custa a primeira avaliação?", "preco"),
    ("vocês aceita plano de saúde?", "preco"),
    ("onde fica a clínica?", "endereco"),
    ("estou passando mal, é urgente", "urgencia"),
    ("estou com dor forte no peito", "urgencia"),
    ("posso tomar esse remédio em jejum?", "duvida_clinica"),
    ("meu exame deu alterado, e agora?", "duvida_clinica"),
]


def main() -> None:
    acertos = 0
    for mensagem, esperado in CASOS:
        obtido = classificar(mensagem)
        ok = obtido == esperado
        acertos += ok
        print(f"{'OK ' if ok else 'ERRO'} {mensagem!r}: {obtido} (esperado {esperado})")
    print(f"\nAcurácia: {acertos}/{len(CASOS)} = {acertos / len(CASOS):.0%}")


if __name__ == "__main__":
    main()
