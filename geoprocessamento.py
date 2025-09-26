from geopy.distance import geodesic

def calcular_distancia(lat1, lon1, lat2, lon2):
    """Calcula a distância em km entre dois pontos geográficos usando Geopy."""
    ponto1 = (lat1, lon1)
    ponto2 = (lat2, lon2)
    return geodesic(ponto1, ponto2).kilometers

def locais_proximos(locais_json, lat_central, lon_central, raio_km=10):
    """
    Lista locais em um raio de distância a partir de uma coordenada central.
    locais_json: Lista de documentos JSON do MongoDB.
    """
    proximos = []
    for local in locais_json:
        lat_local = local['coordenadas']['latitude']
        lon_local = local['coordenadas']['longitude']
        dist = calcular_distancia(lat_central, lon_central, lat_local, lon_local)
        if dist <= raio_km:
            local['distancia_km'] = round(dist, 2)
            proximos.append(local)
    return proximos