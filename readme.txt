# Projeto de Persistência Poliglota com MongoDB + SQLite e Geo-Processamento

## Descrição
Este projeto implementa uma aplicação de persistência poliglota utilizando SQLite (para dados estruturados) e MongoDB (para dados semi-estruturados em JSON). A aplicação inclui funcionalidades de geoprocessamento para cálculo de distâncias e visualização de dados geoespaciais, com uma interface interativa construída com Streamlit.

## Funcionalidades
1. **Cadastro de cidades** em banco SQLite
2. **Cadastro de locais com coordenadas geográficas** em MongoDB
3. **Consulta integrada** entre SQLite e MongoDB
4. **Cálculo de proximidade geográfica** com base em coordenadas
5. **Visualização interativa** em mapa de todos os locais cadastrados

## Tecnologias Utilizadas
- Python 3.10+
- Streamlit (interface web)
- SQLite3 (banco relacional)
- PyMongo (driver MongoDB)
- Geopy (cálculos geográficos)
- Folium (visualização de mapas)

## Instalação e Execução

### Pré-requisitos
- Python 3.10 ou superior
- MongoDB instalado e executando localmente (padrão: mongodb://localhost:27017/)

### Passos para executar

1. Clone ou baixe os arquivos do projeto
2. Instale as dependências: