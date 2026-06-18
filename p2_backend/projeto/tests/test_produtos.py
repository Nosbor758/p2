import pytest


def test_listar_vazio(client):
    response = client.get("/produtos")

    assert response.status_code == 200
    assert response.json() == []


def test_criar_produto(client):
    response = client.post(
        "/produtos",
        json={
            "nome": "Mouse",
            "preco": 50,
            "estoque": 5,
            "ativo": True
        }
    )

    assert response.status_code == 201
    assert response.json()["id"] > 0


def test_criar_aparece_na_lista(client):

    client.post(
        "/produtos",
        json={
            "nome": "Teclado",
            "preco": 100
        }
    )

    response = client.get("/produtos")

    assert len(response.json()) == 1


def test_buscar_por_id(client,
                       produto_existente):

    produto_id = produto_existente["id"]

    response = client.get(
        f"/produtos/{produto_id}"
    )

    assert response.status_code == 200


def test_buscar_inexistente(client):

    response = client.get("/produtos/999")

    assert response.status_code == 404


def test_deletar_produto(client,
                         produto_existente):

    produto_id = produto_existente["id"]

    response = client.delete(
        f"/produtos/{produto_id}"
    )

    assert response.status_code == 204


def test_deletar_e_confirmar(client,
                             produto_existente):

    produto_id = produto_existente["id"]

    client.delete(
        f"/produtos/{produto_id}"
    )

    response = client.get(
        f"/produtos/{produto_id}"
    )

    assert response.status_code == 404


def test_deletar_inexistente(client):

    response = client.delete(
        "/produtos/999"
    )

    assert response.status_code == 404


@pytest.mark.parametrize(
    "payload",
    [
        {"nome": "", "preco": 10},
        {"nome": "Mouse", "preco": 0},
        {"nome": "Mouse", "preco": -1},
    ]
)
def test_payload_invalido(
        client,
        payload):

    response = client.post(
        "/produtos",
        json=payload
    )

    assert response.status_code == 422


def test_isolamento_banco(client):

    response = client.get("/produtos")

    assert response.json() == []