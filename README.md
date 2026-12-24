<div align="center">

# 巴哈姆特自動簽到
### Bahamut Auto Sign

**每天的簽到，交給雲端。**

<img src="docs/images/readme-banner.png" alt="巴哈姆特自動簽到 V2.2 專案主視覺" width="900">

輕量化的巴哈姆特每日簽到工具，透過 GitHub Actions 執行排程，無須額外架設伺服器，也不必讓電腦持續開機。

![Version](https://img.shields.io/badge/version-v2.2.0--rc.1-147d80?style=flat-square)
![Python](https://img.shields.io/badge/Python-3.12-3776AB?style=flat-square&logo=python&logoColor=white)
![GitHub Actions](https://img.shields.io/badge/GitHub-Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white)
![Language](https://img.shields.io/badge/語言-繁體中文-64748b?style=flat-square)

[![建立私人專案](https://img.shields.io/badge/開始使用-建立私人專案-16816f?style=for-the-badge&logo=github)](https://github.com/new?template_owner=Enas31-tech&template_name=Bahamut-Auto-Sign-V2.2&visibility=private)

[專案網站](https://enas31-tech.github.io/Bahamut-Auto-Sign-V2.2/) · [English](README.en.md) · [部署指南](DEPLOY.md) · [更新紀錄](CHANGELOG.md) · [安全政策](SECURITY.md)

<a href="https://enas31-tech.github.io/Bahamut-Auto-Sign-V2.2/support/"><img src="docs/images/coffee-button.png" alt="請作者喝咖啡" width="280" height="64"></a>

</div>

<!-- PERSONAL_SIGNIN_STATS_START -->
<div align="center">

[![開發者實際簽到統計（已驗證日數、最後驗證時間）](docs/assets/signin-stats.svg)](https://enas31-tech.github.io/Bahamut-Auto-Sign-V2.2/#signin-stats-title)

</div>

> 此為公開範本維護者的統計。建立私人執行庫後，首次簽到工作流程將在此處改為自己的統計；請勿將私人紀錄庫公開。
<!-- PERSONAL_SIGNIN_STATS_END -->

> **V2.2.0-rc.1｜Public Preview**
>
> 本專案為非官方工具，提供一般帳密登入及選擇性 TOTP 兩步驟驗證。此版本仍處於 Release Candidate（RC）階段，並非正式穩定版；使用前請先閱讀安全政策與部署指南。

---

## 專案特色

| 功能 | 說明 |
| :--- | :--- |
| ☁️ **雲端自動排程** | 透過 GitHub Actions 執行每日任務，不必保持電腦開機。 |
| 🕒 **每日多時段檢查** | 每日 08:15、14:15、22:15（台灣時間）執行，降低漏簽風險。 |
| ✓ **簽到狀態確認** | 查詢當日簽到狀態；已驗證的當日紀錄會略過後續登入。 |
| 🔑 **TOTP 兩步驟驗證** | 可選擇設定驗證器原始密鑰，支援六位數時間型驗證碼。 |
| ↔ **登入模式相容** | 未啟用 TOTP 的帳號可沿用一般帳密登入，不需新增 TOTP 設定。 |
| 🔒 **安全異常停止** | 遇到特定登入或驗證異常時停止重試，待人工排除後再解除鎖定。 |
| 📊 **簽到紀錄與統計** | 在私人執行庫保存每日紀錄、月份統計及連續驗證天數。 |
| ✉️ **GitHub 失敗通知** | 可透過 GitHub 原生通知接收工作流程失敗 Email，無須設定 SMTP。 |

## V2.2.0 版本更新

本次更新聚焦於登入相容性與帳號驗證流程，並延續既有排程、紀錄及安全停止機制。

- **新增選擇性 TOTP 支援**：支援啟用驗證器兩步驟驗證的帳號。
- **保留一般登入方式**：未啟用 TOTP 的帳號不需要額外設定。
- **離線測試**：13 項離線功能及相容性測試通過。
- **登入模式驗收**：一般登入與 TOTP 登入均有維護者實機成功回報；跨日排程及長期穩定性仍待獨立驗證。
- **文件與安全說明**：同步整理中英文說明、部署指南、更新紀錄及安全政策。

> 目前版本為 Release Candidate（RC）。離線測試通過及登入成功回報，不代表所有排程情境、服務相容性或長期執行穩定性均已完成驗證。

## 快速開始

一般使用者不需要自行修改程式碼。建議依序完成以下步驟：

### 01｜建立私人執行庫

點擊頁首「建立私人專案」，或前往公開來源庫選擇 **Use this template → Create a new repository**，並將新儲存庫設為 **Private**。

請使用範本建立私人庫，不要直接在公開來源庫執行，也不要將帳號憑證放入公開儲存庫。範本入口須由維護者啟用；若無法使用，請參閱[部署指南](DEPLOY.md)。

### 02｜設定 GitHub Secrets

進入私人執行庫：

**Settings → Secrets and variables → Actions → New repository secret**

| Secret 名稱 | 設定內容 |
| :--- | :--- |
| `USER_ACCOUNT` | 巴哈姆特登入帳號 |
| `USER_PASSWORD` | 巴哈姆特登入密碼 |
| `TOTP_SECRET` | 僅啟用 TOTP 者設定：驗證器原始 Base32 密鑰 |

未啟用兩步驟驗證者，只需設定前兩項。啟用 TOTP 者應填入官方設定時提供的**原始密鑰**，不是每 30 秒變動的六位數驗證碼。

若無法安全取得原始密鑰，請維持人工驗證；不要使用第三方網站解碼，也不要分享驗證 QR Code。

**重要安全提醒：** 將帳號密碼與 TOTP 原始密鑰同時存放在 GitHub Secrets，會降低兩個驗證因素彼此隔離的效果。若無法接受此風險，請勿使用雲端自動登入，改採人工簽到。絕不可在公開儲存庫設定帳號 Secrets。

### 03｜執行首次測試

1. 開啟 **Actions → Offline tests**，確認離線測試成功。
2. 進入 **Bahamut Daily Sign-in → Run workflow**。
3. 選擇 `main` 分支後執行。
4. 首次執行不要勾選 `reset_block`。

若 Actions 尚未啟用，請依 GitHub 畫面提示開啟。若已使用其他自動簽到工具，請先停用舊版，避免重複操作。

### 04｜確認簽到結果

- 查看 GitHub Actions 執行結果及 Summary。
- 前往巴哈姆特網站確認當日簽到狀態。
- 確認私人執行庫已更新 `signin-state.json` 與 `signin-report.md`。
- 後續再觀察隔日排程與補簽結果。

## 每日排程

| 台灣時間（UTC+8） | 執行任務 |
| :---: | :--- |
| **08:15** | 每日簽到 |
| **14:15** | 第一次補簽檢查 |
| **22:15** | 最後補簽及異常回報 |

GitHub Actions 排程屬於盡力而為服務，實際啟動時間可能延遲。已驗證的當日簽到紀錄會略過後續登入；暫時性網路錯誤留待下一時段處理，不會密集重試。遇到帳號安全或驗證異常時，工作流程會停止並等待人工處理。

## Email 失敗通知

本工具使用 GitHub 原生通知，不另外連接 SMTP、Discord 或 LINE。

前往 [GitHub 個人通知設定](https://github.com/settings/notifications)，找到 Actions 相關通知，依介面選項啟用 Email 與工作流程失敗通知。是否收到通知仍取決於 GitHub 帳號設定及服務狀態。

## 常見問題

<details>
<summary><b>公開來源庫的排程顯示 Skipped，是故障嗎？</b></summary>

不是。這是預期的安全限制：只有私人儲存庫的 `main` 分支會執行簽到。公開來源庫僅供原始碼展示、版本管理及離線測試。請在自己的私人執行庫查看簽到紀錄。
</details>

<details>
<summary><b>沒有 Run workflow 按鈕怎麼辦？</b></summary>

確認 Actions 已啟用、工作流程已存在於預設分支 `main`，並選擇 **Bahamut Daily Sign-in** 工作流程，而不是 All workflows。
</details>

<details>
<summary><b>顯示 already_signed 是錯誤嗎？</b></summary>

不是。這代表程式已辨識當日簽到狀態。首次使用時仍建議前往巴哈姆特網站確認。
</details>

<details>
<summary><b>遇到安全鎖定、驗證碼或登入異常怎麼辦？</b></summary>

請先前往巴哈姆特網站人工處理，確認帳密及帳號狀態。排除問題後，才可手動執行並視情況勾選 `reset_block`。

程式不會繞過安全驗證；TOTP 錯誤或其他安全驗證要求會停止執行，不會自動降級登入。目前不支援簡訊、Email、推播及硬體金鑰驗證。
</details>

<details>
<summary><b>可以自行修改排程時間嗎？</b></summary>

進階使用者可修改 `.github/workflows/actions.yml` 中的 UTC cron。若調整最後一個執行時段，也必須同步修改 `FINAL_SLOT` 比對條件。一般使用者不需要修改。
</details>

<details>
<summary><b>為什麼工具統計和巴哈姆特的累計數字不同？</b></summary>

本工具的統計只包含自身已記錄的日期，不等同巴哈姆特帳號的歷史累計；未執行的日期不會自動補入統計。
</details>

## 安全與隱私

- 公開儲存庫僅供原始碼展示、版本管理及離線測試；實際簽到應在私人儲存庫執行。
- 妥善保管帳號密碼與 TOTP 原始密鑰，不要將敏感資訊寫入程式碼、README、Issues、提交紀錄或執行日誌。
- TOTP 原始密鑰應受到與帳號密碼同等或更高程度的保護。
- 遇到額外驗證、帳號限制或安全異常時，應停止自動操作並由使用者人工處理。
- 工作流程已明確設定必要的 `contents: write` 工作權限；一般情況不需要放寬整個儲存庫的預設權限。

詳細規範請見[安全政策](SECURITY.md)。

## 相關文章

- [巴哈姆特相關文章](https://home.gamer.com.tw/artwork.php?sn=6442709)

## 專案定位與使用須知

本專案為非官方技術研究與個人自動化工具，與巴哈姆特電玩資訊站無官方合作或授權關係。

使用前請自行確認相關服務規範、帳號安全要求及第三方原始碼再散布權利。現有 API adapter 延續既有協定資訊，並非 clean-room 實作；原始來源授權與服務規範相容性尚待確認。本專案目前未提供已核實的開源授權，請勿將其視為已取得自由再散布或商業使用授權。

長期排程穩定性、跨日簽到及補簽情境仍需持續驗證。詳細來源與授權資訊請見 [CREDITS.md](CREDITS.md)。

## 開發與維護

一般使用者不需要安裝 Python。以下指令僅供本機測試與開發者使用：

```powershell
py -3.12 -m pip install -r requirements.txt
py -3.12 -m unittest discover -s tests -v
```

主要目錄：

```text
.github/workflows/   簽到及離線測試工作流程
baha/                API、服務與狀態管理
tests/               離線單元測試
docs/                GitHub Pages 專案網站
```

維護者發布、範本及網站設定請參閱 [DEPLOY.md](DEPLOY.md)。請勿將私人簽到紀錄或私人 Git 歷史帶入公開來源庫。

---

<div align="center">

**Bahamut Auto Sign**

讓日常流程更簡單，讓自動化更容易管理。

[專案網站](https://enas31-tech.github.io/Bahamut-Auto-Sign-V2.2/) · [更新紀錄](CHANGELOG.md) · [安全政策](SECURITY.md)

</div>
