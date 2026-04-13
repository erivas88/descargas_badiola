import requests

# 1. Definimos la URL del capítulo
url = "https://lms.santanderopenacademy.com/courses/374/pages/chapter-26-gonzalo-garrido"

# 2. Configuramos los Headers (Cabeceras)
# Esto hace que Python "parezca" un navegador real (Chrome 146 en Windows)
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/146.0.0.0 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7",
    "Accept-Language": "en-US,en;q=0.9,es-US;q=0.8,es;q=0.7",
    "Referer": "https://lms.santanderopenacademy.com/courses/374/pages/chapter-25-the-journalist",
    "Sec-Fetch-Dest": "document",
    "Sec-Fetch-Mode": "navigate",
    "Sec-Fetch-Site": "same-origin",
    "Upgrade-Insecure-Requests": "1"
}

# 3. Diccionario de Cookies (Las que pegaste arriba)
# Nota: Estas cookies expiran. Si el script falla, cópialas de nuevo de tu navegador.
cookies = {
    "_legacy_normandy_session": "pQ1x1422UAOxo779XMmcbQ+UirRJVgmns1lH4BzwdlMr9Ntu5ZZX9YkbIT_5eLcUfzDtFpZCzgJQ0pfubEjZkrRxOkt9tLaznjt4Fnf0gQkEw-VJseL8M7jIzfno23K-VLCW2HICpPwpWa9S5TJBGaQrYrNPS87GIIGTsOUR2M1FZH74u--gpxWio7EGDB51bxvM3X2ZrOYhyuAFUagoRqE2sAs-Va1xGnzDW_DA2A-YDuQNT6Dtg9GuCA4SjKNtNNloNhmhG7mJaD-R9hwbhLT8tqh6dYktQRarMUwWuS_U8MI2zJj0oBnR43NhdX-L_toZ5PboIm4SLfc9bvyX2ATnMLO6BEzzTOi0g0ZuJY-12XN7-3kTSm8DcESsX1Gjyz3nHcr9IZIo3cRXh5cmug4l39Zx8DV-bE6jBU0UXZ-eVQ95RB3CElxV_o9lRlTNd2ZyGquBhO5BKXItkpPkBvGzWjJUkZ_iGbwn4nRQZuNM7DfW3ukZPQ9cr_hJKoQeNZGKtN13qszmVNnQ47zOh1TIZ4UHiY5uF6vffTaewvkXsyQE-B8xg8AHOtEa7GH6Bi2nCdO1K4f-IQc1MF2XyRV25Euy0BP-J62LyDvpbsCaKvRttRx11E-jNdGUXp5QQqvXZQje5iLqwB7-oYH4hUHcLPVTTyx2PziEEGaXVdSKwRc4riRvnC55puT9RTLF3w.rywMYG5GiYBQ6fJmK2qesHiZlTc.adht0A",
    "_csrf_token": "ju+MYk6dnkfuEqCf1CGBAOHTIEhKlAiGRhlYs7A085DWwMQUKMXTdahQ5P77S7B0g7B5Oielf8MPXGzG1X+eqQ==",
    "log_session_id": "ff5397f1d7875d04bb4df9d421dfa7b6",
    "AWSALBTG": "uLdboIsjSTJuXpQmsDt2wxGhvW9/LByxyxkipjYQmEb6vmBeQsd5su64bKP71Qsw3ikzozC9SLquJiRV/TsVTxiZZBvr/YWyHr4xzTndeIhuUMybivzkwGiLarpE/4/N1ZtPPJ8OEtja5x97xzpw0uqlLQcxJ0lyjTyvOgRJfAgclv/MWwM=",
    "AWSALBTGCORS": "uLdboIsjSTJuXpQmsDt2wxGhvW9/LByxyxkipjYQmEb6vmBeQsd5su64bKP71Qsw3ikzozC9SLquJiRV/TsVTxiZZBvr/YWyHr4xzTndeIhuUMybivzkwGiLarpE/4/N1ZtPPJ8OEtja5x97xzpw0uqlLQcxJ0lyjTyvOgRJfAgclv/MWwM="
}

# 4. Realizar la petición
try:
    print(f"Solicitando: {url}...")
    response = requests.get(url, headers=headers, cookies=cookies, timeout=10)
    
    # 5. Verificar resultado
    if response.status_code == 200:
        print("¡Conexión exitosa (200 OK)!")
        print("-" * 30)
        # Imprimimos los primeros 1000 caracteres del HTML de la página
        print(response.text[:1000])
    else:
        print(f"Error. Código de estado: {response.status_code}")
        print("Es posible que las cookies hayan expirado.")

except requests.exceptions.RequestException as e:
    print(f"Ocurrió un error de red: {e}")