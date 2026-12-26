"""使用 PWABuilder CloudAPK 将已发布的网页打包为 Android APK。"""
import json
import sys
import zipfile
import requests

BASE = "https://kirby-avengers6-article.app.workbuddy.host"
CODE = "T7VHRCUZAO"

payload = {
    "appVersion": "1.0.0.0",
    "appVersionCode": 1,
    "backgroundColor": "#0a0d16",
    "display": "standalone",
    "enableNotifications": False,
    "enableSiteSettingsShortcut": True,
    "fallbackType": "customtabs",
    "features": {
        "locationDelegation": {"enabled": False},
        "playBilling": {"enabled": False},
    },
    "host": BASE,
    "iconUrl": f"{BASE}/icon-512.png?sharecode={CODE}",
    "includeSourceCode": False,
    "isChromeOSOnly": False,
    "launcherName": "卡比复联6",
    "name": "星之卡比 × 复联6 · 互动图文",
    "navigationColor": "#0a0d16",
    "navigationColorDark": "#0a0d16",
    "navigationDividerColor": "#0a0d16",
    "navigationDividerColorDark": "#0a0d16",
    "orientation": "default",
    "packageId": "com.maodou.kirbyavengers6",
    "shareTarget": None,
    "shortcuts": [],
    "signing": {
        "alias": "kirbyavengers6",
        "countryCode": "CN",
        "fullName": "WorkBuddy User",
        "organization": "Personal",
        "organizationalUnit": "Apps",
    },
    "signingMode": "new",
    "splashScreenFadeOutDuration": 300,
    "startUrl": f"/?sharecode={CODE}",
    "themeColor": "#0a0d16",
    "webManifestUrl": f"{BASE}/manifest.json?sharecode={CODE}",
}

r = requests.post(
    "https://pwabuilder-cloudapk.azurewebsites.net/generateAppPackage",
    json=payload,
    timeout=300,
)
print("HTTP", r.status_code, r.headers.get("content-type"))
if r.status_code != 200:
    print(r.text[:2000])
    sys.exit(1)

if "zip" not in r.headers.get("content-type", "") and not r.content[:2] == b"PK":
    print(r.text[:2000])
    sys.exit(1)

with open("app-package.zip", "wb") as f:
    f.write(r.content)

with zipfile.ZipFile("app-package.zip") as z:
    names = z.namelist()
    print("files:", names)
    apks = [n for n in names if n.lower().endswith(".apk")]
    if not apks:
        sys.exit("No APK in package")
    z.extract(apks[0], ".")
    print("APK:", apks[0])
