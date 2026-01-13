import requests, urllib3
urllib3.disable_warnings()

IP = "192.168.1.79"
USER = "Administrator"
PASS = "X2ZWGHP7"

s = requests.Session()

# Создаём сессию
login = s.post(
    f"https://{IP}/redfish/v1/SessionService/Sessions/",
    json={"UserName": USER, "Password": PASS},
    verify=False
)
token = login.headers.get("X-Auth-Token")

# Корректный ResetType для iLO 4
power = s.post(
    f"https://{IP}/redfish/v1/Systems/1/Actions/ComputerSystem.Reset",
    json={"ResetType": "PushPowerButton"},
    headers={"X-Auth-Token": token},
    verify=False
)

print(power.status_code, power.text)