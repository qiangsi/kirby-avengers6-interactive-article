"""上传 APK 到蒲公英分发。凭据直接从 Windows 用户级环境变量读取，不落盘。"""
import os
import sys
import requests

api_key = os.environ.get("PGYER_API_KEY")
ukey = os.environ.get("PGYER_UKEY")
if not api_key:
    sys.exit("Missing PGYER_API_KEY environment variable (Windows user-level)")

apk = "kirby-avengers6.apk"
data = {
    "_api_key": api_key,
    "buildInstallType": "1",  # 1=公开安装
    "buildName": "星之卡比 × 复联6 · 互动图文",
    "buildUpdateDescription": "全文互动图文版：原创配图 + 查重滑块 + 手办柜 + 卡比彩蛋",
}
if ukey:
    data["uKey"] = ukey

with open(apk, "rb") as f:
    files = {"file": (apk, f, "application/vnd.android.package-archive")}
    # 新版蒲公英旧接口已迁移到 upload.pgyer.com，文件字段名为 file
    r = requests.post("https://upload.pgyer.com/apiv2/app/upload", data=data, files=files, timeout=300)

print("HTTP", r.status_code)
try:
    j = r.json()
except Exception:
    print(r.text[:1500])
    sys.exit(1)

if j.get("code") != 0:
    print("Upload failed:", j.get("message"), j.get("data"))
    sys.exit(1)

d = j["data"]
print("buildKey:", d.get("buildKey"))
print("shortcut: https://pgyer.com/" + str(d.get("buildShortcutUrl")))
print("version:", d.get("buildVersion"), d.get("buildVersionNo"))
