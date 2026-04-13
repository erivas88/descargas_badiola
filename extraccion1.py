import requests
from bs4 import BeautifulSoup

url = "https://lms.santanderopenacademy.com/api/v1/courses/374/pages/chapter-26-gonzalo-garrido"

headers = {
    "User-Agent": "Mozilla/5.0",
    "Referer": "https://lms.santanderopenacademy.com/",
    "Cookie": "log_session_id=ff5397f1d7875d04bb4df9d421dfa7b6; csrf_token=5eeT%2BBB4Xkd7RjtKCJaozhonwr0JE06wRxNrWbyTfGW9yNuOdiATdT0Efysn%2FJm6eESbz2QiOfUOVl8s2dgRXA%3D%3D"
}

print("📡 Consultando API...")

response = requests.get(url, headers=headers)

print("STATUS:", response.status_code)

if response.status_code == 200:
    data = response.json()
    html = data.get("body", "")

    soup = BeautifulSoup(html, "html.parser")
    iframe = soup.find("iframe")

    if iframe:
        print("✅ IFRAME:")
        print(iframe.get("src"))
    else:
        print("❌ No iframe encontrado")
else:
    print("❌ Error:", response.text)