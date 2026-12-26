# 星之卡比 × 复联6 · 互动图文版

把《我将严肃考虑星之卡比加入《复仇者联盟6》的可行性》做成了可交互的单页长文：完整原文 + 4 张原创概念插画 + 29 组信息图 / 梗图，共 33 处视觉模块。

## 内容

- 全文 7 章，保留原文全部段落与观点
- 互动功能：阅读进度条、目录跳转、剧透遮罩、吐槽开关、字号/明暗主题、图片灯箱
- 专属模块：桥段查重滑块、角色手办陈列柜、74 人首发阵容墙、卡比「复制能力」彩蛋、复联6 预测投票
- 单文件自包含：`index.html` 内嵌全部图片（无需外部图片服务）

## 文件

| 文件 | 说明 |
| --- | --- |
| `index.html` | 自包含互动页面（主交付） |
| `assets/*.jpg` | 4 张概念插画压缩版（源素材） |
| `icon-512.png` | PWA / APK 图标 |
| `manifest.json` / `sw.js` | PWA 配置 |
| `qrcode.png` | 带应用标题的在线链接二维码 |
| `build_apk.py` | PWABuilder CloudAPK 云打包脚本 |
| `upload_pgyer.py` | 蒲公英上传脚本（环境变量读取凭据） |
| `kirby-avengers6.apk` | 自动签名安卓安装包 |

## 标准发布流程

每次做完一个应用 / 网页 / 游戏，交付固定包含四件套：

1. **在线链接**：用发布能力部署目录，拿到可访问 URL（静态站点直接托管，无需自建服务器）。
2. **二维码**：用二维码库把在线链接编码，叠加应用标题生成 `qrcode.png`，并用解码器校验可扫。
3. **蒲公英**：本机无 JDK / Android SDK 时，用 PWABuilder CloudAPK 云打包：
   - `POST https://pwabuilder-cloudapk.azurewebsites.net/generateAppPackage`
   - `signingMode: "new"`，`signing` 需填 `alias / countryCode / fullName / organization / organizationalUnit`
   - 解压 zip 取 APK，再 `POST https://upload.pgyer.com/apiv2/app/upload`（文件字段名为 `file`）
   - 凭据 `PGYER_API_KEY` / `PGYER_UKEY` 读 Windows 用户级环境变量，不落盘、不进代码库
4. **GitHub**：源码 + 素材 + 脚本 + 二维码 + README 推送到默认私有仓库；`.gitignore` 排除 keystore 与构建中间产物。

发布前校验：JS 语法（`node --check`）、图表定义与引用一致、线上资源 HTTP 200、二维码解码回原链接。

## 在线访问

- WorkBuddy 托管：https://kirby-avengers6-article.app.workbuddy.host/?sharecode=T7VHRCUZAO
- GitHub Pages（公开仓库）：https://qiangsi.github.io/kirby-avengers6-interactive-article/

页面为纯静态单文件，所有交互（查重滑块、手办柜、74 人阵容墙详情、卡比复制彩蛋、灯箱缩放、本地投票）均由前端 JS 完成，Pages 静态托管下完全可用；投票结果保存在浏览器 `localStorage`，不依赖后端。

> 仓库已按要求设为公开；发布前已确认仓库内不含签名 keystore、Token 或明文凭据，脚本仅读取环境变量。

## 本地预览

```bash
python -m http.server 8000
# 打开 http://127.0.0.1:8000
```
