from cantina import calcular_total, validar_pedido

def test_calcular_total_padrao():
    assert calcular_total(2, 5.0) == 10.0

def test_validar_pedido_sucesso():
    assert validar_pedido("Salgado", 1, 6.0) == "Pedido válido"

def test_validar_pedido_item_vazio():
    assert validar_pedido("", 1, 5.0) == "Pedido inválido"

def test_validar_pedido_quantidade_zero():
    assert validar_pedido("Suco", 0, 4.0) == "Pedido inválido"

def test_falha_proposital():
    assert calcular_total(3, 10.0) == 50.0