import requests
import tkinter.messagebox as tkmb

headers = {
    'Content-Type': 'application/x-www-form-urlencoded',
    'Accept': 'application/json',
    'RqUID': 'c6505155-ec73-445f-9a8b-3b9b16731490',
    'Authorization': 'Basic MDE5Y2IwNjAtMDdmZC03YWQ2LTg2YjMtNDk3YTY0ZDc3Y2ZiOmQ3ZGU2Y2RhLWM1MGUtNDZkMi1iMDc0LTQ3MjViYWYxNTRjYw=='
}

data = {
'scope': 'GIGACHAT_API_PERS'
}

def getToken():
    url = "https://ngw.devices.sberbank.ru:9443/api/v2/oauth"
    getData = requests.post(url, headers=headers, data=data, verify=False)
    token = getData.json()['access_token']
    return token

try:
    getToken()
except Exception as e:
    tkmb.showerror("Ошибка", f"Не удалось получить токен: {str(e)}")
