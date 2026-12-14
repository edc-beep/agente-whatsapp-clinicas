from agente import classificar, responder


def test_agendar():
    assert classificar("Quero marcar uma consulta pra amanhã") == "agendar"


def test_urgencia_vence_agendamento():
    # Segurança primeiro: mesmo pedindo consulta, urgência escala.
    r = responder("Preciso de consulta urgente, estou passando mal")
    assert r.intencao == "urgencia"
    assert r.escalar_humano


def test_duvida_clinica_nunca_diagnostica():
    r = responder("Estou com febre, posso tomar dipirona?")
    assert r.intencao == "duvida_clinica"
    assert r.escalar_humano


def test_preco_e_endereco():
    assert classificar("Quanto custa?") == "preco"
    assert classificar("Onde fica a clínica?") == "endereco"


def test_desconhecido_escala():
    r = responder("Vocês fazem parceria com empresas?")
    assert r.intencao == "outro"
    assert r.escalar_humano
