# API de Produtos FastAPI

## Subir banco de testes

docker-compose up -d db_test

## Executar testes

pytest -v

## Cobertura

pytest --cov=main --cov-report=term-missing

## Isolamento

A fixture client cria as tabelas antes dos testes
e remove todas após cada execução usando:

Base.metadata.create_all()
Base.metadata.drop_all()

Isso garante que nenhum teste dependa do estado
de outro teste.