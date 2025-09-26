import streamlit as st
import pandas as pd
from db_sqlite import inserir_cidade, listar_cidades, buscar_cidade_por_nome
from db_mongo import inserir_local, listar_locais_por_cidade, listar_todos_locais
from geoprocessamento import calcular_distancia, locais_proximos
import folium
from streamlit_folium import folium_static

st.set_page_config(page_title="Persistência Poliglota com Geo-Processamento", layout="wide")

st.title("Aplicação de Persistência Poliglota e Geo-Processamento")

# Sidebar para navegação
page = st.sidebar.selectbox("Escolha uma funcionalidade:", [
    "1. Cadastro de Cidades (SQLite)",
    "2. Cadastro de Locais (MongoDB)",
    "3. Consulta Integrada (SQLite + MongoDB)",
    "4. Proximidade Geográfica",
    "5. Visualização no Mapa"
])

if page == "1. Cadastro de Cidades (SQLite)":
    st.header("Cadastro de Cidades/Estados (SQLite)")
    with st.form("cadastro_cidade"):
        nome_cidade = st.text_input("Nome da Cidade:")
        estado = st.text_input("Estado:")
        pais = st.text_input("País:", value="Brasil")
        submitted = st.form_submit_button("Inserir Cidade")
        if submitted:
            if nome_cidade and estado:
                resultado = inserir_cidade(nome_cidade, estado, pais)
                st.success(resultado)
            else:
                st.error("Preencha nome da cidade e estado!")
    
    st.subheader("Lista de Cidades Cadastradas")
    df_cidades = listar_cidades()
    st.dataframe(df_cidades)

elif page == "2. Cadastro de Locais (MongoDB)":
    st.header("Cadastro de Locais Geográficos (MongoDB)")
    with st.form("cadastro_local"):
        nome_local = st.text_input("Nome do Local:")
        cidade = st.text_input("Cidade:")
        latitude = st.number_input("Latitude:", format="%.6f", value=-7.11532)
        longitude = st.number_input("Longitude:", format="%.6f", value=-34.861)
        descricao = st.text_area("Descrição:")
        submitted = st.form_submit_button("Inserir Local")
        if submitted:
            if all([nome_local, cidade, descricao]):
                resultado = inserir_local(nome_local, cidade, latitude, longitude, descricao)
                st.success(resultado)
            else:
                st.error("Preencha todos os campos obrigatórios!")

    st.subheader("Todos os Locais Cadastrados")
    locais = listar_todos_locais()
    st.json(locais)

elif page == "3. Consulta Integrada (SQLite + MongoDB)":
    st.header("Consulta Integrada: Locais por Cidade")
    
    cidades = listar_cidades()
    cidade_selecionada = st.selectbox(
        "Selecione uma cidade:", 
        options=cidades['nome_cidade'].tolist()
    )
    
    if cidade_selecionada and st.button("Consultar"):
        # Busca no SQLite
        df_cidade = buscar_cidade_por_nome(cidade_selecionada)
        st.subheader(f"Informações da Cidade (SQLite):")
        st.dataframe(df_cidade)
        
        # Busca no MongoDB
        locais = listar_locais_por_cidade(cidade_selecionada)
        st.subheader(f"Locais em {cidade_selecionada} (MongoDB):")
        if locais:
            for local in locais:
                st.write(f"**{local['nome_local']}**: {local['descricao']}")
                st.write(f"Coordenadas: {local['coordenadas']['latitude']}, {local['coordenadas']['longitude']}")
                st.write("---")
        else:
            st.info(f"Nenhum local encontrado em {cidade_selecionada}.")

elif page == "4. Proximidade Geográfica":
    st.header("Locais Próximos a uma Coordenada")
    
    col1, col2 = st.columns(2)
    with col1:
        lat_central = st.number_input("Latitude Central:", format="%.6f", value=-7.11532)
    with col2:
        lon_central = st.number_input("Longitude Central:", format="%.6f", value=-34.861)
    
    raio_km = st.slider("Raio em km:", min_value=1.0, max_value=100.0, value=10.0)
    
    if st.button("Buscar Locais Próximos"):
        todos_locais = listar_todos_locais()
        proximos = locais_proximos(todos_locais, lat_central, lon_central, raio_km)
        
        st.subheader(f"Locais em até {raio_km} km:")
        if proximos:
            for local in proximos:
                dist = local.get('distancia_km', 'N/A')
                st.write(f"**{local['nome_local']}** ({local['cidade']}): {dist} km")
                st.write(f"Descrição: {local['descricao']}")
                st.write("---")
            
            # ---- NOVO: mapa interativo com raio ----
            import folium
            from streamlit_folium import folium_static

            # Cria o mapa centralizado na coordenada escolhida
            m = folium.Map(location=[lat_central, lon_central], zoom_start=12)

            # Adiciona marcador da coordenada central
            folium.Marker(
                [lat_central, lon_central],
                popup="Centro da Busca",
                icon=folium.Icon(color="red", icon="star")
            ).add_to(m)

            # Desenha círculo representando o raio
            folium.Circle(
                radius=raio_km * 1000,  # km → metros
                location=[lat_central, lon_central],
                color="blue",
                fill=True,
                fill_opacity=0.1,
                popup=f"Raio de {raio_km} km"
            ).add_to(m)

            # Adiciona marcadores dos locais encontrados
            for local in proximos:
                lat = local['coordenadas']['latitude']
                lon = local['coordenadas']['longitude']
                folium.Marker(
                    [lat, lon],
                    popup=f"<b>{local['nome_local']}</b><br>{local['cidade']}<br>{local['descricao']}<br>Distância: {local['distancia_km']} km",
                    tooltip=local['nome_local'],
                    icon=folium.Icon(color="green", icon="info-sign")
                ).add_to(m)

            # Renderiza o mapa no Streamlit
            folium_static(m, width=1000, height=600)
        else:
            st.info("Nenhum local encontrado no raio especificado.")


elif page == "5. Visualização no Mapa":
    st.header("Mapa de Todos os Locais")
    todos_locais = listar_todos_locais()
    
    # Cria mapa centralizado no Nordeste do Brasil
    m = folium.Map(location=[-7.5, -35.0], zoom_start=7)
    
    for local in todos_locais:
        lat = local['coordenadas']['latitude']
        lon = local['coordenadas']['longitude']
        folium.Marker(
            [lat, lon],
            popup=f"<b>{local['nome_local']}</b><br>{local['cidade']}<br>{local['descricao']}",
            tooltip=local['nome_local'],
            icon=folium.Icon(color='blue', icon='info-sign')
        ).add_to(m)
    
    folium_static(m, width=1000, height=600)