#!/usr/bin/env python3
"""Generate the localized legal pages for EchoLinkLab apps.

Layout of this repository:

    <app>/index.html                     auto-redirects to the reader's language
    <app>/privacy-policy[-<loc>].html    privacy policy, one file per language
    <app>/support[-<loc>].html           support / contact page
    <app>/terms[-<loc>].html             terms of use page

Every page is static HTML with inline CSS so it can be served from GitHub Pages
without a build step. Edit the CONTENT table below and re-run:

    python3 tools/gen_pages.py

Adding a language = add one key to LOCALES and one entry per document in
CONTENT. Missing keys fail loudly instead of silently rendering English.
"""

import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# code -> (html lang attribute, direction, native display name)
LOCALES = {
    "en": ("en", "ltr", "English"),
    "zh-Hans": ("zh-Hans", "ltr", "简体中文"),
    "zh-Hant": ("zh-Hant", "ltr", "繁體中文"),
    "de": ("de", "ltr", "Deutsch"),
    "fr": ("fr", "ltr", "Français"),
    "ja": ("ja", "ltr", "日本語"),
    "ko": ("ko", "ltr", "한국어"),
    "ar": ("ar", "rtl", "العربية"),
    "es": ("es", "ltr", "Español"),
    "pt": ("pt", "ltr", "Português"),
    "th": ("th", "ltr", "ไทย"),
    "vi": ("vi", "ltr", "Tiếng Việt"),
    "ms": ("ms", "ltr", "Melayu"),
}

DOCS = ["privacy-policy", "support", "terms"]

EMAIL = "simplelife_privacy@126.com"
SITE = "https://echolinklab.com"
# 内容实际公开访问地址（GitHub Pages）：canonical / og:url 必须指向真实可达 URL
PUB = "https://echolinklab.github.io/privacy"
APP_STORE = "https://apps.apple.com/app/id6769044510"
EULA = "https://www.apple.com/legal/internet-services/itunes/dev/stdeula/"

CSS = """
:root { color-scheme: light dark; }
* { box-sizing: border-box; }
body { font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", "PingFang SC", "Hiragino Sans", "Noto Sans", sans-serif;
  max-width: 780px; margin: 0 auto; padding: 2.2rem 1.4rem 3rem; line-height: 1.75; color: #1d1d1f; background: #fff; -webkit-text-size-adjust: 100%; }
h1 { font-size: 1.7rem; font-weight: 600; margin: 0 0 .4rem; text-align: center; }
h2 { font-size: 1.2rem; font-weight: 600; margin: 2rem 0 .6rem; border-left: 3px solid #0a84ff; padding-left: .7rem; }
h3 { font-size: 1rem; font-weight: 600; margin: 1.2rem 0 .3rem; }
p { margin: .7rem 0; }
ul { padding-left: 1.5rem; margin: .7rem 0; }
li { margin: .45rem 0; }
a { color: #0a84ff; text-decoration: none; }
a:hover { text-decoration: underline; }
.meta { text-align: center; color: #6e6e73; font-size: .9rem; margin-bottom: 1.8rem; }
.langs { display: flex; flex-wrap: wrap; gap: .4rem .55rem; justify-content: center; margin: 1.2rem 0 0; font-size: .85rem; }
.langs a { padding: .2rem .5rem; border: 1px solid #d2d2d7; border-radius: 999px; }
.langs a[aria-current="true"] { background: #0a84ff; border-color: #0a84ff; color: #fff; }
.card { border: 1px solid #e6e6ea; border-radius: 14px; padding: 1.1rem 1.2rem; margin-top: 1.6rem; }
strong { font-weight: 600; }
footer { margin-top: 2.4rem; padding-top: 1.1rem; border-top: 1px solid #e6e6ea; font-size: .85rem; color: #6e6e73; text-align: center; }
footer nav { display: flex; flex-wrap: wrap; gap: .5rem 1rem; justify-content: center; margin-bottom: .7rem; }
@media (prefers-color-scheme: dark) {
  body { background: #1d1d1f; color: #f5f5f7; }
  .langs a { border-color: #48484d; }
  .card, footer { border-color: #38383c; }
  .meta, footer { color: #a1a1a6; }
}
[dir="rtl"] h2 { border-left: 0; border-right: 3px solid #0a84ff; padding-left: 0; padding-right: .7rem; }
[dir="rtl"] ul { padding-left: 0; padding-right: 1.5rem; }
"""

# --------------------------------------------------------------------------
# Content table. CONTENT[doc][locale] = {
#   "title": str, "h1": str, "meta": str,
#   "sections": [(heading, [paragraph, ...]), ...],
#   "foot": {"privacy": str, "support": str, "terms": str, "home": str},
# }
# --------------------------------------------------------------------------
CONTENT = {}

CONTENT["privacy-policy"] = {}

CONTENT["privacy-policy"]["en"] = {
    "title": "DualView Camera — Privacy Policy",
    "h1": "DualView Camera — Privacy Policy",
    "meta": "Effective: December 28, 2026 · DualView Camera by EchoLinkLab",
    "sections": [
        ("We collect no personal data", [
            "DualView Camera has no backend server and no user accounts. It does not collect, store or transmit analytics, crash reports, advertising or device identifiers, or usage logs. Your recordings, photos and settings live only on your device, and we cannot see them.",
        ]),
        ("Where the app does connect", [
            "The app works offline. The only network activity is Apple's StoreKit: loading the price of the one-time Pro unlock, completing a purchase, and restoring a previous purchase. That traffic goes between your device and Apple's servers under Apple's privacy policy — we never receive your payment details or your Apple ID.",
            "The first time the app loads the price, iOS may ask whether DualView Camera may use wireless data. Denying it only hides the price; recording keeps working.",
        ]),
        ("Permissions and why we ask", [
            "- Camera — to preview and record from the front and rear cameras at the same time, and to take dual-camera photos.",
            "- Microphone — to capture audio while you record.",
            "- Photo Library (add only) — to save finished videos and photos when you ask the app to. The app never reads your existing library.",
            "- Speech Recognition — to turn speech into captions after recording.",
            "Each permission is requested only when you first use the feature that needs it, and you can revoke any of them at any time in the iOS Settings app.",
        ]),
        ("Everything is processed on your device", [
            "Beauty smoothing, local retouching, portrait segmentation and virtual backgrounds, filter styles, captions and the watermark are all computed locally with Apple's on-device frameworks (AVFoundation, Core Image, Vision, Speech). Video frames, audio and captions are never uploaded, and the speech recognition model runs offline.",
        ]),
        ("Storage, deletion and your rights", [
            "Recordings are written to the app's local container and, when you choose to save them, to your photo library. You control that content completely: delete it in the Photos app, in the app's gallery, or by uninstalling DualView Camera.",
            "Because nothing is collected, there is no personal data of yours for us to export, correct or delete on our side — removing the app removes the last copy.",
        ]),
        ("Third parties", [
            "No advertising, analytics or tracking SDKs are integrated, and no data is sold, rented or shared. The only external service involved is Apple's App Store, which handles purchase and restore on its own terms.",
        ]),
        ("Children", [
            "DualView Camera is not directed to children under 13 and we do not knowingly collect information from children. Since the app collects nothing, no personal record is created when a minor uses it.",
        ]),
        ("Changes to this policy and how to reach us", [
            "We may update this policy as the app changes. The effective date at the top of the page is revised, and material changes are also surfaced inside the app.",
            "Questions about this policy, or about data in a recording you made, can reach us at <a href=\"mailto:{email}\">{email}</a>.",
        ]),
    ],
    "foot": {
        "privacy": "Privacy Policy",
        "support": "Support",
        "terms": "Terms of Use",
        "home": "EchoLinkLab",
    },
}

CONTENT["privacy-policy"]["zh-Hans"] = {
    "title": "双视相机 隐私政策",
    "h1": "双视相机 隐私政策",
    "meta": "生效日期：2026 年 12 月 28 日 · EchoLinkLab 出品的 DualView Camera（双视相机）",
    "sections": [
        ("我们不收集任何个人数据", [
            "双视相机没有后端服务器，也不需要注册账号。应用不收集、存储或传输任何统计数据、崩溃报告、广告或设备标识符、使用日志。你的录像、照片和设置只保存在本机，我们无法查看。",
        ]),
        ("应用会联网的地方", [
            "应用离线即可使用。唯一的网络行为来自 Apple 的 StoreKit：加载 Pro 一次性买断的价格、完成购买、恢复购买。这些请求只发生在你的设备与 Apple 服务器之间，并受 Apple 隐私政策约束——我们不会拿到你的付款信息，也看不到你的 Apple 账户。",
            "首次加载价格时，iOS 可能会询问「是否允许双视相机使用无线数据」。选择不允许只会让价格显示不出来，录制功能照常可用。",
        ]),
        ("权限以及我们为什么申请", [
            "- 相机——同时使用前置与后置摄像头预览、录像，以及拍摄双摄照片。",
            "- 麦克风——在录像时同步收录声音。",
            "- 相册（仅添加）——在你要求时把成片与照片保存到相册。应用不会读取你已有的相册内容。",
            "- 语音识别——在录制结束后把语音转成字幕。",
            "每一项权限都在你第一次用到对应功能时才申请，你可以随时在系统「设置」中关闭。",
        ]),
        ("所有处理都在设备端完成", [
            "美颜磨皮、局部精修、人像抠像与虚拟背景、滤镜风格、字幕和水印都由 Apple 的端侧框架（AVFoundation、Core Image、Vision、Speech）在本机计算完成。画面帧、音频和字幕不会上传，语音识别模型也完全离线运行。",
        ]),
        ("存储、删除与你的权利", [
            "录像先写入应用的本地容器，只有在你选择保存时才进入相册。这些内容完全由你掌控：可以在相册、应用内的相册页，或直接卸载应用来删除。",
            "由于我们不收集任何数据，你也没有需要我们导出、更正或删除的资料——卸载应用即删除最后一份副本。",
        ]),
        ("第三方", [
            "应用没有集成任何广告、统计或追踪 SDK，也不会出售、出租或共享数据。唯一涉及的外部服务是 Apple App Store，由它按自己的条款处理购买与恢复。",
        ]),
        ("儿童", [
            "双视相机不面向 13 岁以下儿童，我们也不会刻意收集儿童的信息。由于应用不收集数据，未成年人使用时同样不会产生个人记录。",
        ]),
        ("政策更新与联系方式", [
            "随着产品迭代我们可能更新本政策，页面顶部的生效日期会随之修改，重大变化也会在应用内提示。",
            "对本政策或你拍摄的素材有任何疑问，可联系 <a href=\"mailto:{email}\">{email}</a>。",
        ]),
    ],
    "foot": {
        "privacy": "隐私政策",
        "support": "支持与反馈",
        "terms": "使用条款",
        "home": "EchoLinkLab",
    },
}

CONTENT["privacy-policy"]["zh-Hant"] = {
    "title": "雙視相機 隱私權政策",
    "h1": "雙視相機 隱私權政策",
    "meta": "生效日期：2026 年 12 月 28 日 · EchoLinkLab 出品的 DualView Camera（雙視相機）",
    "sections": [
        ("我們不收集任何個人資料", [
            "雙視相機沒有後端伺服器，也不需要註冊帳號。App 不會收集、儲存或傳輸任何統計資料、當機報告、廣告或裝置識別碼、使用紀錄。你的錄影、照片與設定只保存在你的裝置上，我們無法檢視。",
        ]),
        ("App 會連網的地方", [
            "App 離線即可使用。唯一的網路行為來自 Apple 的 StoreKit：載入 Pro 一次性買斷的價格、完成購買、恢復購買。這些請求只發生在你的裝置與 Apple 伺服器之間，並受 Apple 隱私條款約束——我們不會取得你的付款資訊，也看不到你的 Apple 帳號。",
            "首次載入價格時，iOS 可能會詢問「是否允許雙視相機使用無線資料」。選擇不允許只會讓價格無法顯示，錄影功能照常可用。",
        ]),
        ("權限以及我們為何申請", [
            "- 相機——同時使用前、後鏡頭預覽與錄影，並拍攝雙鏡頭照片。",
            "- 麥克風——在錄影時同步收錄聲音。",
            "- 相簿（僅新增）——在你要求時把成片與照片存入相簿。App 不會讀取你既有的相簿內容。",
            "- 語音辨識——在錄影結束後將語音轉為字幕。",
            "每項權限都在你第一次使用對應功能時才申請，你可以隨時在系統「設定」中關閉。",
        ]),
        ("所有處理都在裝置端完成", [
            "美肌磨皮、局部修飾、人像抠像與虛擬背景、濾鏡風格、字幕與浮水印都由 Apple 的端側框架（AVFoundation、Core Image、Vision、Speech）在本機運算。畫面格、音訊與字幕不會上傳，語音辨識模型也完全離線執行。",
        ]),
        ("儲存、刪除與你的權利", [
            "錄影先寫入 App 的本機容器，只有在你選擇儲存時才進入相簿。這些內容完全由你掌控：可以在相簿、App 內的相簿頁，或直接解除安裝來刪除。",
            "由於我們不收集資料，也沒有需要你要求我們匯出、更正或刪除的資料——解除安裝 App 即刪除最後一份複本。",
        ]),
        ("第三方", [
            "App 未整合任何廣告、統計或追蹤 SDK，也不會出售、出租或分享資料。唯一涉及的外部服務是 Apple App Store，由其依自身條款處理購買與恢復。",
        ]),
        ("兒童", [
            "雙視相機不針對 13 歲以下兒童，我們也不會刻意收集兒童的資訊。由於 App 不收集資料，未成年人使用時同樣不會產生個人紀錄。",
        ]),
        ("政策更新與聯絡方式", [
            "隨著產品迭代我們可能更新本政策，頁面頂部的生效日期會隨之修改，重大變更也會在 App 內提示。",
            "對本政策或你拍攝的素材有任何疑問，可聯絡 <a href=\"mailto:{email}\">{email}</a>。",
        ]),
    ],
    "foot": {
        "privacy": "隱私權政策",
        "support": "支援與回饋",
        "terms": "使用條款",
        "home": "EchoLinkLab",
    },
}

CONTENT["privacy-policy"]["de"] = {
    "title": "DualView Camera – Datenschutz",
    "h1": "DualView Camera – Datenschutz",
    "meta": "Gültig ab: 28. Dezember 2026 · DualView Camera von EchoLinkLab",
    "sections": [
        ("Wir erheben keine personenbezogenen Daten", [
            "DualView Camera hat keinen Backend-Server und keine Konten. Die App erfasst, speichert und überträgt keine Analysedaten, Absturzberichte, Werbe- oder Gerätekennungen und keine Nutzungsprotokolle. Aufnahmen, Fotos und Einstellungen bleiben auf deinem Gerät; wir können sie nicht einsehen.",
        ]),
        ("Wo die App das Netzwerk nutzt", [
            "Die App funktioniert offline. Die einzige Netzwerkaktivität stammt von Apples StoreKit: Laden des Preises für den einmaligen Pro-Kauf, Abschluss eines Kaufs und Wiederherstellung eines Kaufs. Dieser Austausch läuft zwischen deinem Gerät und Apple-Servern nach Apples Datenschutzbestimmungen – wir erhalten weder deine Zahlungsdaten noch deine Apple-ID.",
            "Beim ersten Laden des Preises fragt iOS möglicherweise, ob DualView Camera mobile Daten verwenden darf. Lehnst du ab, wird nur der Preis nicht angezeigt; Aufnahmen funktionieren weiterhin.",
        ]),
        ("Berechtigungen und ihr Zweck", [
            "- Kamera – gleichzeitige Vorschau und Aufnahme mit Front- und Rückkamera sowie Dual-Kamera-Fotos.",
            "- Mikrofon – Ton bei Videoaufnahmen.",
            "- Fotomediathek (nur hinzufügen) – Speichern von Videos und Fotos auf deinen Wunsch. Die App liest deine bestehende Mediathek nicht.",
            "- Spracherkennung – Umwandlung von Sprache in Untertitel nach der Aufnahme.",
            "Jede Berechtigung wird erst angefragt, wenn du die zugehörige Funktion zum ersten Mal nutzt, und kann jederzeit in den iOS-Einstellungen widerrufen werden.",
        ]),
        ("Alles wird auf dem Gerät verarbeitet", [
            "Weichzeichnung, lokale Retusche, Freistellung und virtueller Hintergrund, Filter, Untertitel und Wasserzeichen werden lokal mit Apples geräteseitigen Frameworks (AVFoundation, Core Image, Vision, Speech) berechnet. Einzelbilder, Audio und Untertitel werden nicht hochgeladen; das Spracherkennungsmodell läuft offline.",
        ]),
        ("Speicherung, Löschung und deine Rechte", [
            "Aufnahmen landen im lokalen Container der App und – nur wenn du es willst – in deiner Fotomediathek. Du bestimmst allein: Löschen in der Fotos-App, in der Galerie der App oder durch Deinstallation.",
            "Da nichts erfasst wird, gibt es auch keine Daten, die wir exportieren, berichtigen oder löschen müssten; mit der App verschwindet die letzte Kopie.",
        ]),
        ("Dritte", [
            "Es sind keine Werbe-, Analyse- oder Tracking-SDKs integriert; Daten werden nicht verkauft, vermietet oder geteilt. Der einzige externe Dienst ist der App Store, der Kauf und Wiederherstellung nach eigenen Bedingungen abwickelt.",
        ]),
        ("Kinder", [
            "DualView Camera richtet sich nicht an Kinder unter 13 Jahren, und wir sammeln wissentlich keine Informationen von Kindern. Da die App nichts erfasst, entstehen bei der Nutzung durch Minderjährige keine personenbezogenen Aufzeichnungen.",
        ]),
        ("Änderungen und Kontakt", [
            "Wir können diese Datenschutzbestimmungen anpassen; das Gültigdatum oben wird dann geändert, wesentliche Änderungen werden zudem in der App angezeigt.",
            "Fragen beantworten wir per E-Mail: <a href=\"mailto:{email}\">{email}</a>.",
        ]),
    ],
    "foot": {"privacy": "Datenschutz", "support": "Support", "terms": "Nutzungsbedingungen", "home": "EchoLinkLab"},
}

CONTENT["privacy-policy"]["fr"] = {
    "title": "DualView Camera – Politique de confidentialité",
    "h1": "DualView Camera – Politique de confidentialité",
    "meta": "En vigueur : 28 décembre 2026 · DualView Camera par EchoLinkLab",
    "sections": [
        ("Nous ne collectons aucune donnée personnelle", [
            "DualView Camera n'a aucun serveur ni compte utilisateur. L'app ne collecte, ne stocke ni ne transmet de statistiques, rapports d'incident, identifiants publicitaires ou d'appareil, ni journaux d'utilisation. Vos vidéos, photos et réglages restent sur votre appareil et nous ne pouvons pas y accéder.",
        ]),
        ("Là où l'app utilise le réseau", [
            "L'app fonctionne hors ligne. La seule activité réseau vient de StoreKit d'Apple : chargement du prix de l'achat Pro unique, achat et restauration. Ces échanges ont lieu entre votre appareil et les serveurs d'Apple selon la politique d'Apple — nous ne recevons jamais vos informations de paiement ni votre identifiant Apple.",
            "Lors du premier chargement du prix, iOS peut demander si DualView Camera peut utiliser les données cellulaires. Refuser n'empêche que l'affichage du prix ; l'enregistrement fonctionne toujours.",
        ]),
        ("Autorisations et finalités", [
            "- Appareil photo — prévisualisation et enregistrement simultanés des caméras avant et arrière, photos double caméra.",
            "- Micro — capture du son pendant l'enregistrement vidéo.",
            "- Photothèque (ajout uniquement) — enregistrer vidéos et photos quand vous le demandez. L'app ne lit pas votre photothèque existante.",
            "- Reconnaissance vocale — transformer la parole en sous-titres après l'enregistrement.",
            "Chaque autorisation n'est demandée qu'à la première utilisation de la fonction concernée et peut être retirée à tout moment dans Réglages.",
        ]),
        ("Tout est traité sur l'appareil", [
            "Lissage beauté, retouche locale, détourage et arrière-plan virtuel, filtres, sous-titres et filigrane sont calculés localement avec les frameworks d'Apple (AVFoundation, Core Image, Vision, Speech). Les images, l'audio et les sous-titres ne sont jamais téléversés ; le modèle de reconnaissance vocale fonctionne hors ligne.",
        ]),
        ("Stockage, suppression et vos droits", [
            "Les enregistrements sont écrits dans le conteneur local de l'app puis, si vous le demandez, dans votre photothèque. Vous en gardez le contrôle total : suppression dans l'app Photos, dans la galerie de l'app ou en désinstallant DualView Camera.",
            "Rien étant collecté, il n'y a aucune donnée à exporter, corriger ou supprimer de notre côté ; la désinstallation supprime la dernière copie.",
        ]),
        ("Tiers", [
            "Aucun SDK publicitaire, analytique ou de suivi n'est intégré ; aucune donnée n'est vendue, louée ou partagée. Seul l'App Store intervient, pour l'achat et la restauration, selon ses propres conditions.",
        ]),
        ("Enfants", [
            "DualView Camera ne s'adresse pas aux enfants de moins de 13 ans et nous ne collectons sciemment aucune information les concernant. L'app ne collectant rien, aucune fiche personnelle n'est créée.",
        ]),
        ("Mise à jour et contact", [
            "Nous pouvons modifier la présente politique ; la date d'entrée en vigueur est mise à jour et les changements importants sont signalés dans l'app.",
            "Pour toute question : <a href=\"mailto:{email}\">{email}</a>.",
        ]),
    ],
    "foot": {"privacy": "Confidentialité", "support": "Assistance", "terms": "Conditions d'utilisation", "home": "EchoLinkLab"},
}

CONTENT["privacy-policy"]["ja"] = {
    "title": "DualView Camera プライバシーポリシー",
    "h1": "DualView Camera プライバシーポリシー",
    "meta": "施行日：2026年12月28日 · EchoLinkLab 製 DualView Camera",
    "sections": [
        ("個人データの収集はありません", [
            "DualView Camera にはバックエンドサーバーもアカウント制度もありません。分析データ、クラッシュレポート、広告識別子や端末識別子、利用ログを収集・保存・送信することはありません。映像・写真・設定はすべて端末内に留まり、当社が閲覧することもできません。",
        ]),
        ("ネットワークを使う箇所", [
            "アプリはオフラインで動作します。通信は Apple の StoreKit によるものだけで、Pro 買い切りの価格読み込み、購入、復元に使用されます。これらは端末と Apple のサーバー間で行われ、Apple のプライバシーポリシーが適用されます。当社が支払い情報や Apple ID を受け取ることはありません。",
            "初めて価格を読み込む際、iOS が「DualView Camera のモバイルデータ通信を許可しますか」と尋ねることがあります。拒否しても価格は表示されなくなるだけで、録画は引き続き利用できます。",
        ]),
        ("権限とその目的", [
            "- カメラ — 前面と背面を同時にプレビュー・録画し、ダブルカメラ写真を撮影するため。",
            "- マイクロフォン — 動画撮影時に音声を収録するため。",
            "- フォトライブラリ（追加のみ） — ご要望に応じて完成動画や写真を保存するため。既存ライブラリの読み取りはしません。",
            "- 音声認識 — 撮影後の音声を字幕化するため。",
            "いずれの権限も該当機能を使う最初にのみ依頼し、iOS の設定からいつでも取り消せます。",
        ]),
        ("すべての処理は端末内で完結", [
            "美肌処理、部分レタッチ、人物切り抜きと仮想背景、フィルター、字幕、透かしは Apple のオンデバイスフレームワーク（AVFoundation、Core Image、Vision、Speech）でローカル計算します。映像フレーム、音声、字幕がアップロードされることはなく、音声認識モデルもオフラインで動作します。",
        ]),
        ("保存・削除・ご利用者の権利", [
            "録画はアプリのローカル領域に書き込まれ、保存を選ばれた場合にのみフォトライブラリへ追加されます。内容は写真アプリ、アプリ内ギャラリー、またはアプリの削除でいつでも消去できます。",
            "何も収集していないため、当社にエクスポートや訂正、削除を依頼いただくデータ自体が存在せず、アプリを削除すれば最後の複製も消えます。",
        ]),
        ("第三者", [
            "広告・分析・トラッキング SDK は組み込んでおらず、データの売却・貸与・共有もありません。関与する外部サービスは App Store のみで、購入と復元は Apple の規約に基づいて処理されます。",
        ]),
        ("お子さま", [
            "本アプリは13歳未満のお子さまを対象としておらず、お子さまから意図的に情報を集めることもありません。データを収集しないため、未成年が利用しても個人情報記録は生成されません。",
        ]),
        ("更新とお問い合わせ", [
            "改善に伴い本ポリシーを更新する場合があります。その際は冒頭の施行日を変更し、重要な変更はアプリ内でもお知らせします。",
            "ご質問は <a href=\"mailto:{email}\">{email}</a> までご連絡ください。",
        ]),
    ],
    "foot": {"privacy": "プライバシーポリシー", "support": "サポート", "terms": "利用規約", "home": "EchoLinkLab"},
}

CONTENT["privacy-policy"]["ko"] = {
    "title": "DualView Camera 개인정보 처리방침",
    "h1": "DualView Camera 개인정보 처리방침",
    "meta": "시행일: 2026년 12월 28일 · EchoLinkLab의 DualView Camera",
    "sections": [
        ("개인 데이터를 수집하지 않습니다", [
            "DualView Camera에는 백엔드 서버도 계정 체계도 없습니다. 분석 데이터, 충돌 보고서, 광고 또는 기기 식별자, 사용 로그를 수집·저장·전송하지 않습니다. 녹화물, 사진, 설정은 기기에만 남으며 당사가 열람할 수도 없습니다.",
        ]),
        ("네트워크를 사용하는 부분", [
            "앱은 오프라인으로 동작합니다. 통신은 Apple StoreKit 관련, 즉 Pro 일시불 가격 불러오기, 구매, 복원에만 사용됩니다. 이 요청은 기기와 Apple 서버 사이에서 Apple의 개인정보 방침에 따라 처리되며, 당사는 결제 정보나 Apple ID를 받지 않습니다.",
            "처음으로 가격을 불러올 때 iOS가 DualView Camera의 모바일 데이터 사용 허용을 물어볼 수 있습니다. 거부하면 가격만 표시되지 않을 뿐, 녹화는 계속 사용할 수 있습니다.",
        ]),
        ("권한과 사용 목적", [
            "- 카메라 — 전면과 후면을 동시에 미리보기·녹화하고 더블 카메라 사진을 촬영하기 위한 목적.",
            "- 마이크 — 동영상 녹화 중 소리를 담기 위한 목적.",
            "- 사진 보관함(추가만) — 요청하신 완성 영상과 사진을 저장하기 위한 목적. 기존 보관함은 읽지 않습니다.",
            "- 음성 인식 — 녹화 후 음성을 자막으로 변환하기 위한 목적.",
            "각 권한은 해당 기능을 처음 사용할 때만 요청하며, iOS 설정에서 언제라도 철회할 수 있습니다.",
        ]),
        ("모든 처리는 기기 내에서", [
            "피부 보정, 부분 레터칭, 인물 분리 및 가상 배경, 필터, 자막, 워터마크는 Apple의 기기 내 프레임워크(AVFoundation, Core Image, Vision, Speech)로 로컬 계산됩니다. 프레임, 오디오, 자막이 업로드되지 않으며 음성 인식 모델도 오프라인으로 동작합니다.",
        ]),
        ("저장, 삭제 및 이용자의 권리", [
            "녹화물은 앱의 로컬 컨테이너에 저장되고, 저장하시기로 선택한 경우에만 사진 보관함으로 이동합니다. 사진 앱, 앱 내 갤러리 또는 앱 제거를 통해 언제든 삭제할 수 있습니다.",
            "수집하는 데이터가 없으므로 당사가 내보내거나 정정·삭제할 자료도 없으며, 앱을 삭제하면 마지막 사본까지 사라집니다.",
        ]),
        ("제3자", [
            "광고·분석·추적 SDK를 포함하지 않고 데이터를 판매·대여·공유하지 않습니다. 관여하는 외부 서비스는 App Store뿐이며 구매와 복원은 Apple의 약관에 따라 처리됩니다.",
        ]),
        ("아동", [
            "본 앱은 만 13세 미만 아동을 대상으로 하지 않으며, 아동을 대상으로 의도적으로 정보를 수집하지 않습니다. 데이터를 수집하지 않으므로 미성년자가 사용해도 개인정보 기록이 생성되지 않습니다.",
        ]),
        ("갱신 및 문의", [
            "제품 개선에 따라 본 방침을 변경할 수 있으며, 변경 시 상단 시행일을 갱신하고 중요한 내용은 앱 내에서도 안내합니다.",
            "문의는 <a href=\"mailto:{email}\">{email}</a>로 보내 주세요.",
        ]),
    ],
    "foot": {"privacy": "개인정보 처리방침", "support": "지원", "terms": "이용약관", "home": "EchoLinkLab"},
}

CONTENT["privacy-policy"]["ar"] = {
    "title": "DualView Camera — سياسة الخصوصية",
    "h1": "DualView Camera — سياسة الخصوصية",
    "meta": "سارية من: 28 ديسمبر 2026 · تطبيق DualView Camera من EchoLinkLab",
    "sections": [
        ("لا نجمع أي بيانات شخصية", [
            "لا يحتوي DualView Camera على خوادم خلفية ولا على حسابات للمستخدمين. لا يجمع التطبيق بيانات تحليلية ولا تقارير أعطال ولا معرّفات إعلانية أو معرّفات للأجهزة ولا سجلات استخدام، ولا يخزّن أيًّا منها أو يرسله. تبقى تسجيلاتك وصورك وإعداداتك على جهازك فقط، ولا يمكننا الاطّلاع عليها.",
        ]),
        ("أين يستخدم التطبيق الشبكة", [
            "يعمل التطبيق دون اتصال. النشاط الشبكي الوحيد يأتي من StoreKit من Apple: تحميل سعر ترقية Pro المدفوعة مرة واحدة، وإتمام عملية الشراء، واستعادة الشراء. يجري هذا بين جهازك وخوادم Apple وفق سياسة خصوصية Apple — لا تصل إلينا بيانات الدفع ولا معرّف Apple الخاص بك.",
            "عند تحميل السعر لأول مرة قد يسأل iOS عمّا إذا كان يُسمح لـ DualView Camera باستخدام البيانات اللاسلكية. الرفض يمنع ظهور السعر فقط، وتستمر عملية التسجيل في العمل.",
        ]),
        ("الأذونات وسبب طلبها", [
            "- الكاميرا — للمعاينة والتسجيل من الكاميرا الأمامية والخلفية في الوقت نفسه ولالتقاط صور بالكاميرا المزدوجة.",
            "- الميكروفون — لتسجيل الصوت أثناء تصوير الفيديو.",
            "- مكتبة الصور (إضافة فقط) — لحفظ الفيديو والصور النهائيين عند طلبك. لا يقرأ التطبيق مكتبتك الحالية.",
            "- التعرّف على الكلام — لتحويل الكلام إلى تسميات توضيحية بعد التسجيل.",
            "يُطلب كل إذن عند أول استخدام للميزة التي تحتاجه فقط، ويمكنك سحبه في أي وقت من إعدادات iOS.",
        ]),
        ("تتم المعالجة على الجهاز بالكامل", [
            "تنعيم البشرة والتجميل الموضعي وعزل الشخص والخلفيات الافتراضية والأنماط والتسميات التوضيحية والعلامة المائية، كلها تُحسب محليًا باستخدام أطر Apple التي تعمل على الجهاز (AVFoundation وCore Image وVision وSpeech). لا تُرفع الإطارات ولا الصوت ولا التسميات إلى أي خادم، ويعمل نموذج التعرّف على الكلام دون اتصال.",
        ]),
        ("التخزين والحذف وحقوقك", [
            "تُكتب التسجيلات في مساحة التطبيق المحلية، ثم تنتقل إلى مكتبة الصور فقط عندما تختار ذلك. أنت تتحكّم بها بالكامل: يمكنك حذفها من تطبيق الصور أو من معرض التطبيق أو بحذف التطبيق.",
            "ولمّا كنا لا نجمع شيئًا، فلا توجد بيانات لنصدّرها أو نصحّحها أو نحذفها من جانبنا؛ إزالة التطبيق تحذف النسخة الأخيرة.",
        ]),
        ("أطراف ثالثة", [
            "لا يدمج التطبيق أي حزم إعلانية أو تحليلية أو تتبّع، ولا نبيع البيانات أو نؤجّرها أو نشاركها. الخدمة الخارجية الوحيدة هي App Store الذي يتولّى الشراء والاستعادة وفق شروطه.",
        ]),
        ("الأطفال", [
            "لا يستهدف التطبيق الأطفال دون 13 عامًا، ولا نجمع عمدًا أي معلومات عنهم. وبما أن التطبيق لا يجمع بيانات، فلا تُنشأ أي سجلات شخصية عند استخدام القاصرين له.",
        ]),
        ("التحديثات وطريقة التواصل", [
            "قد نحدّث هذه السياسة مع تطوّر المنتج، ويُعدَّل تاريخ السريان أعلاه، كما نعلن التغييرات الجوهرية داخل التطبيق.",
            "أي استفسار يمكن إرساله إلى <a href=\"mailto:{email}\">{email}</a>.",
        ]),
    ],
    "foot": {"privacy": "سياسة الخصوصية", "support": "الدعم", "terms": "شروط الاستخدام", "home": "EchoLinkLab"},
}

CONTENT["privacy-policy"]["es"] = {
    "title": "DualView Camera — Política de privacidad",
    "h1": "DualView Camera — Política de privacidad",
    "meta": "Vigente desde: 28 de diciembre de 2026 · DualView Camera de EchoLinkLab",
    "sections": [
        ("No recopilamos datos personales", [
            "DualView Camera no tiene servidores propios ni cuentas de usuario. La app no recopila, almacena ni transmite analíticas, informes de bloqueo, identificadores publicitarios o de dispositivo, ni registros de uso. Tus vídeos, fotos y ajustes se quedan en tu dispositivo y no podemos verlos.",
        ]),
        ("Dónde usa la red la app", [
            "La app funciona sin conexión. La única actividad de red es StoreKit de Apple: cargar el precio de la compra única de Pro, completar la compra y restaurarla. Ese tráfico va entre tu dispositivo y los servidores de Apple según la política de Apple; nunca recibimos tus datos de pago ni tu ID de Apple.",
            "La primera vez que se carga el precio, iOS puede preguntar si DualView Camera puede usar datos móviles. Si lo deniegas solo no se mostrará el precio; la grabación seguirá funcionando.",
        ]),
        ("Permisos y para qué los pedimos", [
            "- Cámara — previsualizar y grabar a la vez con la cámara frontal y la trasera, y hacer fotos con doble cámara.",
            "- Micrófono — capturar audio mientras grabas vídeo.",
            "- Fototeca (solo añadir) — guardar vídeos y fotos terminados cuando lo pides. La app no lee tu fototeca existente.",
            "- Reconocimiento de voz — convertir el habla en subtítulos después de grabar.",
            "Cada permiso se solicita solo cuando usas por primera vez la función que lo necesita y puedes revocarlo cuando quieras en Ajustes.",
        ]),
        ("Todo se procesa en el dispositivo", [
            "El suavizado de belleza, el retoque local, el recorte de persona y los fondos virtuales, los filtros, los subtítulos y la marca de agua se calculan localmente con las tecnologías de Apple en el dispositivo (AVFoundation, Core Image, Vision, Speech). Los fotogramas, el audio y los subtítulos no se suben a ningún servidor, y el modelo de reconocimiento de voz funciona sin conexión.",
        ]),
        ("Almacenamiento, borrado y tus derechos", [
            "Las grabaciones se escriben en el contenedor local de la app y solo van a tu fototeca si tú lo pides. Tú controlas ese contenido: bórralo en la app Fotos, en la galería de la app o desinstalando DualView Camera.",
            "Como no recopilamos nada, tampoco hay datos que exportar, corregir o eliminar por nuestra parte; al desinstalar desaparece la última copia.",
        ]),
        ("Terceros", [
            "No integramos SDK de publicidad, analítica ni seguimiento, y no vendemos, alquilamos ni compartimos datos. El único servicio externo implicado es App Store, que gestiona la compra y la restauración según sus condiciones.",
        ]),
        ("Menores", [
            "DualView Camera no está dirigido a menores de 13 años y no recopilamos deliberadamente información de menores. Al no recoger datos, no se crea ningún registro personal cuando los usa un menor.",
        ]),
        ("Cambios y contacto", [
            "Podemos actualizar esta política; la fecha de vigencia cambiará y los cambios importantes también se anunciarán dentro de la app.",
            "Cualquier pregunta: <a href=\"mailto:{email}\">{email}</a>.",
        ]),
    ],
    "foot": {"privacy": "Privacidad", "support": "Soporte", "terms": "Términos de uso", "home": "EchoLinkLab"},
}

CONTENT["privacy-policy"]["pt"] = {
    "title": "DualView Camera — Política de privacidade",
    "h1": "DualView Camera — Política de privacidade",
    "meta": "Em vigor desde: 28 de dezembro de 2026 · DualView Camera da EchoLinkLab",
    "sections": [
        ("Não coletamos dados pessoais", [
            "O DualView Camera não tem servidor próprio nem contas de usuário. O app não coleta, armazena nem transmite análises, relatórios de falhas, identificadores de publicidade ou de dispositivo, nem registros de uso. Suas gravações, fotos e ajustes ficam apenas no seu dispositivo, e não podemos vê-los.",
        ]),
        ("Onde o app usa a rede", [
            "O app funciona offline. A única atividade de rede vem do StoreKit da Apple: carregar o preço da compra única do Pro, concluir a compra e restaurá-la. Esse tráfego ocorre entre o seu dispositivo e os servidores da Apple conforme a política da Apple — nunca recebemos seus dados de pagamento nem o seu ID Apple.",
            "Na primeira vez que o preço é carregado, o iOS pode perguntar se o DualView Camera pode usar dados móveis. Negar apenas esconde o preço; a gravação continua funcionando.",
        ]),
        ("Permissões e por que pedimos", [
            "- Câmera — pré-visualizar e gravar ao mesmo tempo com as câmeras frontal e traseira e tirar fotos com câmera dupla.",
            "- Microfone — capturar áudio durante a gravação de vídeo.",
            "- Fotos (somente adição) — salvar vídeos e fotos prontos quando você pedir. O app não lê a sua biblioteca existente.",
            "- Reconhecimento de fala — transformar a fala em legendas após a gravação.",
            "Cada permissão só é solicitada no primeiro uso do recurso correspondente e pode ser revogada a qualquer momento nos Ajustes.",
        ]),
        ("Tudo é processado no dispositivo", [
            "Suavização de beleza, retoque local, recorte de pessoa e fundos virtuais, filtros, legendas e marca d'água são calculados localmente com os frameworks da Apple no dispositivo (AVFoundation, Core Image, Vision, Speech). Quadros, áudio e legendas não são enviados, e o modelo de reconhecimento de fala roda offline.",
        ]),
        ("Armazenamento, exclusão e os seus direitos", [
            "As gravações são gravadas no contêiner local do app e só vão para a sua biblioteca quando você escolhe salvar. Você controla totalmente esse conteúdo: exclua no app Fotos, na galeria do app ou desinstalando o DualView Camera.",
            "Como nada é coletado, também não há dados para exportar, corrigir ou excluir do nosso lado — desinstalar apaga a última cópia.",
        ]),
        ("Terceiros", [
            "Não integramos SDK de publicidade, análise ou rastreamento, e não vendemos, alugamos nem compartilhamos dados. O único serviço externo envolvido é a App Store, que trata compra e restauração conforme suas próprias condições.",
        ]),
        ("Crianças", [
            "O DualView Camera não se destina a crianças menores de 13 anos e não coletamos deliberadamente informações de crianças. Como o app não coleta nada, nenhum registro pessoal é criado quando um menor o usa.",
        ]),
        ("Alterações e contato", [
            "Podemos atualizar esta política; a data de vigência no topo muda e alterações importantes também são avisadas dentro do app.",
            "Dúvidas: <a href=\"mailto:{email}\">{email}</a>.",
        ]),
    ],
    "foot": {"privacy": "Privacidade", "support": "Suporte", "terms": "Termos de uso", "home": "EchoLinkLab"},
}

CONTENT["privacy-policy"]["th"] = {
    "title": "DualView Camera — นโยบายความเป็นส่วนตัว",
    "h1": "DualView Camera — นโยบายความเป็นส่วนตัว",
    "meta": "มีผลตั้งแต่: 28 ธันวาคม 2026 · DualView Camera โดย EchoLinkLab",
    "sections": [
        ("เราไม่เก็บข้อมูลส่วนบุคคล", [
            "DualView Camera ไม่มีเซิร์ฟเวอร์หลังบ้านและไม่มีระบบบัญชีผู้ใช้ แอปไม่เก็บ ไม่จัดเก็บ และไม่ส่งต่อข้อมูลการวิเคราะห์ รายงานข้อผิดพลาด ตัวระบุโฆษณาหรือตัวระบุอุปกรณ์ รวมถึงบันทึกการใช้งาน วิดีโอ ภาพถ่าย และการตั้งค่าทั้งหมดอยู่ในอุปกรณ์ของคุณเท่านั้น เราไม่สามารถมองเห็นได้",
        ]),
        ("จุดที่แอปใช้เครือข่าย", [
            "แอปใช้งานแบบออฟไลน์ได้ กิจกรรมเครือข่ายเพียงอย่างเดียวคือ StoreKit ของ Apple ได้แก่ การโหลดราคาของ Pro แบบซื้อครั้งเดียว การดำเนินการซื้อ และการกู้คืนการซื้อ ข้อมูลเหล่านี้เดินทางระหว่างอุปกรณ์ของคุณกับเซิร์ฟเวอร์ของ Apple ภายใต้ นโยบายความเป็นส่วนตัวของ Apple — เราไม่ได้รับข้อมูลการชำระเงินและไม่เห็น Apple ID ของคุณ",
            "ในการโหลดราคาครั้งแรก iOS อาจถามว่าอนุญาตให้ DualView Camera ใช้ข้อมูลไร้สายหรือไม่ หากปฏิเสธจะแสดงเฉพาะราคาไม่ได้ แต่การบันทึกยังทำงานตามปกติ",
        ]),
        ("สิทธิ์การเข้าถึงและเหตุผลที่ขอ", [
            "- กล้อง — ดูตัวอย่างและบันทึกพร้อมกันจากกล้องหน้าและกล้องหลัง รวมถึงถ่ายภาพด้วยกล้องคู่",
            "- ไมโครโฟน — บันทึกเสียงระหว่างการถ่ายวิดีโอ",
            "- คลังรูปภาพ (เพิ่มอย่างเดียว) — บันทึกวิดีโอและรูปภาพสำเร็จรูปเมื่อคุณสั่ง แอปไม่อ่านคลังที่มีอยู่ของคุณ",
            "- การรู้จำเสียงพูด — แปลงคำพูดเป็นคำบรรยายหลังการบันทึก",
            "แต่ละสิทธิ์จะขอเมื่อคุณใช้ฟีเจอร์นั้นเป็นครั้งแรก และคุณถอนสิทธิ์ได้ทุกเมื่อในการตั้งค่าของ iOS",
        ]),
        ("การประมวลผลทั้งหมดอยู่บนอุปกรณ์", [
            "การปรับผิวเรียบ การรีทัชเฉพาะจุด การตัดพื้นหลังบุคคลและฉากเสมือน ฟิลเตอร์ คำบรรยาย และลายน้ำ ล้วนคำนวณในเครื่องด้วยเฟรมเวิร์กบนอุปกรณ์ของ Apple (AVFoundation, Core Image, Vision, Speech) ไม่มีการอัปโหลดภาพ เสียง หรือคำบรรยาย และโมเดลรู้จำเสียงพูดก็ทำงานออฟไลน์",
        ]),
        ("การจัดเก็บ การลบ และสิทธิ์ของคุณ", [
            "ไฟล์บันทึกจะถูกเขียนลงในพื้นที่ของแอปในเครื่อง และจะเข้าไปยังคลังรูปภาพก็ต่อเมื่อคุณเลือกบันทึก คุณควบคุมเนื้อหาได้เต็มที่ ลบผ่านแอปภาพ, แกลเลอรีในแอป หรือลบแอปออก",
            "เนื่องจากเราไม่เก็บข้อมูล จึงไม่มีข้อมูลใดให้คุณขอคัดออก แก้ไข หรือลบจากฝ่ายเรา และการลบแอปจะลบสำเนาสุดท้ายออกไปด้วย",
        ]),
        ("บุคคลที่สาม", [
            "ไม่มีการรวม SDK โฆษณา การวิเคราะห์ หรือการติดตาม เราไม่ขาย ให้เช่า หรือแบ่งปันข้อมูล บริการภายนอกเดียวที่เกี่ยวข้องคือ App Store ซึ่งจัดการการซื้อและการกู้คืนตามเงื่อนไขของ Apple เอง",
        ]),
        ("เด็ก", [
            "แอปนี้ไม่ได้มุ่งเป้าไปที่เด็กอายุต่ำกว่า 13 ปี และเราไม่ได้เก็บข้อมูลของเด็กโดยเจตนา เนื่องจากแอปไม่เก็บข้อมูล จึงไม่เกิดบันทึกข้อมูลส่วนบุคคลเมื่อผู้เยาว์ใช้งาน",
        ]),
        ("การเปลี่ยนแปลงและช่องทางการติดต่อ", [
            "เราอาจปรับปรุงนโยบายนี้ เมื่อมีการเปลี่ยนแปลงวันที่มีผลด้านบนจะได้รับการแก้ไข และการเปลี่ยนแปลงสำคัญจะแจ้งภายในแอป",
            "สอบถามได้ที่ <a href=\"mailto:{email}\">{email}</a>",
        ]),
    ],
    "foot": {"privacy": "นโยบายความเป็นส่วนตัว", "support": "การสนับสนุน", "terms": "ข้อกำหนดการใช้งาน", "home": "EchoLinkLab"},
}

CONTENT["privacy-policy"]["vi"] = {
    "title": "DualView Camera — Chính sách quyền riêng tư",
    "h1": "DualView Camera — Chính sách quyền riêng tư",
    "meta": "Ngày có hiệu lực: 28 tháng 12, 2026 · DualView Camera bởi EchoLinkLab",
    "sections": [
        ("Chúng tôi không thu thập dữ liệu cá nhân", [
            "DualView Camera không có máy chủ riêng và không có hệ thống tài khoản. Ứng dụng không thu thập, lưu trữ hay truyền đi dữ liệu phân tích, báo cáo sự cố, định danh quảng cáo hoặc thiết bị, cũng như nhật ký sử dụng. Bản ghi hình, ảnh chụp và cài đặt của bạn chỉ nằm trên thiết bị của bạn và chúng tôi không thể xem được.",
        ]),
        ("Nơi ứng dụng kết nối mạng", [
            "Ứng dụng hoạt động ngoại tuyến. Hoạt động mạng duy nhất là StoreKit của Apple: tải giá mở khóa Pro mua một lần, hoàn tất thanh toán và khôi phục giao dịch mua trước đó. Lưu lượng này diễn ra giữa thiết bị của bạn và máy chủ của Apple theo Chính sách quyền riêng tư của Apple — chúng tôi không bao giờ nhận thông tin thanh toán hay Apple ID của bạn.",
            "Lần đầu ứng dụng tải giá, iOS có thể hỏi liệu DualView Camera có được phép sử dụng dữ liệu không dây hay không. Từ chối chỉ khiến giá không hiển thị; việc quay hình vẫn hoạt động bình thường.",
        ]),
        ("Quyền truy cập và lý do yêu cầu", [
            "- Máy ảnh — xem trước và quay cùng lúc từ camera trước và camera sau, và chụp ảnh bằng camera kép.",
            "- Micrô — thu âm khi bạn quay hình.",
            "- Thư viện ảnh (chỉ thêm) — lưu video và ảnh đã hoàn tất vào thư viện khi bạn yêu cầu. Ứng dụng không bao giờ đọc thư viện sẵn có của bạn.",
            "- Nhận dạng giọng nói — chuyển giọng nói thành phụ đề sau khi quay.",
            "Mỗi quyền chỉ được yêu cầu khi bạn lần đầu dùng tính năng cần quyền đó, và bạn có thể thu hồi bất kỳ quyền nào bất cứ lúc nào trong ứng dụng Cài đặt của iOS.",
        ]),
        ("Mọi xử lý đều thực hiện trên thiết bị", [
            "Làm mịn và làm đẹp da, chỉnh sửa cục bộ, tách chân dung và hậu cảnh ảo, phong cách bộ lọc, phụ đề và hình mờ đều được tính toán cục bộ bằng các framework trên thiết bị của Apple (AVFoundation, Core Image, Vision, Speech). Khung hình video, âm thanh và phụ đề không bao giờ được tải lên, và mô hình nhận dạng giọng nói chạy ngoại tuyến.",
        ]),
        ("Lưu trữ, xóa và quyền của bạn", [
            "Bản ghi được ghi vào bộ nhớ cục bộ của ứng dụng và, khi bạn chọn lưu, vào thư viện ảnh của bạn. Bạn kiểm soát hoàn toàn nội dung đó: xóa trong ứng dụng Ảnh, trong thư viện của ứng dụng, hoặc bằng cách gỡ cài đặt DualView Camera.",
            "Vì không thu thập dữ liệu, chúng tôi không giữ dữ liệu cá nhân nào của bạn để xuất, chỉnh sửa hay xóa — gỡ ứng dụng là xóa bản sao cuối cùng.",
        ]),
        ("Bên thứ ba", [
            "Không tích hợp SDK quảng cáo, phân tích hay theo dõi, và không bán, cho thuê hay chia sẻ dữ liệu. Dịch vụ bên ngoài duy nhất liên quan là App Store của Apple, nơi xử lý mua và khôi phục theo điều khoản riêng của Apple.",
        ]),
        ("Trẻ em", [
            "DualView Camera không hướng đến trẻ em dưới 13 tuổi và chúng tôi không cố ý thu thập thông tin của trẻ em. Vì ứng dụng không thu thập gì, không bản ghi cá nhân nào được tạo ra khi trẻ vị thành niên sử dụng.",
        ]),
        ("Thay đổi chính sách và liên hệ", [
            "Chúng tôi có thể cập nhật chính sách này khi ứng dụng thay đổi. Ngày có hiệu lực ở đầu trang được điều chỉnh và các thay đổi quan trọng cũng được thông báo trong ứng dụng.",
            "Mọi thắc mắc về chính sách này hoặc về dữ liệu trong bản ghi bạn đã quay, vui lòng liên hệ <a href=\"mailto:{email}\">{email}</a>.",
        ]),
    ],
    "foot": {"privacy": "Chính sách quyền riêng tư", "support": "Hỗ trợ", "terms": "Điều khoản sử dụng", "home": "EchoLinkLab"},
}

CONTENT["privacy-policy"]["ms"] = {
    "title": "DualView Camera — Dasar Privasi",
    "h1": "DualView Camera — Dasar Privasi",
    "meta": "Berkuat kuasa: 28 Disember 2026 · DualView Camera oleh EchoLinkLab",
    "sections": [
        ("Kami tidak mengumpul data peribadi", [
            "DualView Camera tidak mempunyai pelayan backend dan tiada akaun pengguna. Aplikasi ini tidak mengumpul, menyimpan atau menghantar analitik, laporan ranap, pengecam iklan atau peranti, atau log penggunaan. Rakaman, foto dan tetapan anda berada di peranti anda sahaja dan kami tidak dapat melihatnya.",
        ]),
        ("Tempat aplikasi bersambung ke rangkaian", [
            "Aplikasi berfungsi di luar talian. Satu-satunya aktiviti rangkaian ialah StoreKit Apple: memuatkan harga buka kunci Pro sekali beli, menyelesaikan pembelian, dan memulihkan pembelian terdahulu. Trafik itu berlaku antara peranti anda dan pelayan Apple di bawah Dasar Privasi Apple — kami tidak pernah menerima butiran pembayaran atau Apple ID anda.",
            "Kali pertama aplikasi memuatkan harga, iOS mungkin bertanya sama ada DualView Camera boleh menggunakan data wayarles. Menolaknya hanya menyembunyikan harga; rakaman terus berfungsi.",
        ]),
        ("Kebenaran dan sebab kami meminta", [
            "- Kamera — untuk melihat pratonton dan merakam serentak daripada kamera hadapan dan belakang, dan mengambil gambar kamera dwi.",
            "- Mikrofon — untuk merakam audio semasa anda merakam video.",
            "- Pustaka Foto (tambah sahaja) — untuk menyimpan video dan foto yang telah siap apabila anda meminta. Aplikasi tidak pernah membaca pustaka sedia ada anda.",
            "- Pengecaman Pertuturan — untuk menukar pertuturan kepada sari kata selepas merakam.",
            "Setiap kebenaran diminta hanya apabila anda pertama kali menggunakan ciri yang memerlukannya, dan anda boleh membatalkannya pada bila-bila masa dalam aplikasi Tetapan iOS.",
        ]),
        ("Semua pemprosesan dilakukan pada peranti", [
            "Kesan pemulusan kulit, sentuhan setempat, pengepisan potret dan latar belakang maya, gaya penapis, sari kata dan tera air semuanya dikira secara setempat dengan rangka kerja pada peranti Apple (AVFoundation, Core Image, Vision, Speech). Bingkai video, audio dan sari kata tidak pernah dimuat naik, dan model pengecaman pertuturan berjalan di luar talian.",
        ]),
        ("Penyimpanan, pemadaman dan hak anda", [
            "Rakaman ditulis ke dalam bekas setempat aplikasi dan, apabila anda memilih untuk menyimpannya, ke pustaka foto anda. Anda mengawal kandungan itu sepenuhnya: padam dalam aplikasi Foto, dalam galeri aplikasi, atau dengan menyahpasang DualView Camera.",
            "Oleh kerana tiada apa yang dikumpul, tiada data peribadi anda di pihak kami untuk dieksport, diperbetulkan atau dipadam — menyahpasang aplikasi membuang salinan terakhir.",
        ]),
        ("Pihak ketiga", [
            "Tiada SDK iklan, analitik atau penjejakan disepadukan, dan tiada data dijual, disewa atau dikongsi. Satu-satunya perkhidmatan luar yang terlibat ialah App Store Apple, yang mengendalikan pembelian dan pemulihan mengikut termanya sendiri.",
        ]),
        ("Kanak-kanak", [
            "DualView Camera tidak ditujukan kepada kanak-kanak bawah 13 tahun dan kami tidak sengaja mengumpul maklumat daripada kanak-kanak. Oleh kerana aplikasi tidak mengumpul apa-apa, tiada rekod peribadi dicipta apabila kanak-kanak menggunakannya.",
        ]),
        ("Perubahan pada dasar ini dan cara menghubungi kami", [
            "Kami mungkin mengemas kini dasar ini apabila aplikasi berubah. Tarikh kuat kuasa di bahagian atas halaman disemak semula, dan perubahan material turut dipaparkan dalam aplikasi.",
            "Soalan tentang dasar ini, atau tentang data dalam rakaman yang anda buat, boleh disampaikan kepada kami di <a href=\"mailto:{email}\">{email}</a>.",
        ]),
    ],
    "foot": {"privacy": "Dasar Privasi", "support": "Sokongan", "terms": "Terma Penggunaan", "home": "EchoLinkLab"},
}

CONTENT["support"] = {}

CONTENT["support"]["en"] = {
    "title": "DualView Camera — Support",
    "h1": "DualView Camera — Support",
    "meta": "EchoLinkLab · Support and feedback",
    "sections": [
        ("Get in touch", [
            "Write to <a href=\"mailto:{email}\">{email}</a>. Including your iPhone model, iOS version and the app version (Settings → About) helps us reproduce the issue. Because the app collects nothing, we cannot look at your recordings — attach a screenshot or a short description instead.",
        ]),
        ("Frequently asked", [
            "- Where are my videos? — Recordings are saved to the app's gallery and, when you choose, to your photo library.",
            "- How do I get Pro back? — Open the paywall and tap Restore Purchase. The purchase is tied to your Apple ID, not to this app.",
            "- How do I turn beauty off? — Settings → Beauty: switch off face smoothing; intensity, filter styles, local retouch and virtual backgrounds are Pro.",
            "- Does the app need the internet? — Only to load the price, buy or restore Pro through the App Store. Recording, editing and captions run on the device.",
            "- Which iPhones are supported? — Dual-camera recording needs iPhone XS or later; other features work on older models.",
        ]),
        ("Before you report", [
            "Reinstalling the app does not delete your saved videos, but it does remove in-app settings. Export anything you want to keep first, then send us the details above.",
        ]),
    ],
    "foot": {"privacy": "Privacy Policy", "support": "Support", "terms": "Terms of Use", "home": "EchoLinkLab"},
}

CONTENT["support"]["zh-Hans"] = {
    "title": "双视相机 支持与反馈",
    "h1": "双视相机 支持与反馈",
    "meta": "EchoLinkLab · 支持与反馈",
    "sections": [
        ("联系我们", [
            "请发邮件到 <a href=\"mailto:{email}\">{email}</a>，并附上机型、iOS 版本与 App 版本（设置 → 关于 → 版本）。由于应用不收集任何数据，我们无法查看你的录像，请尽量用截图或文字描述问题现场。",
        ]),
        ("常见问题", [
            "- 视频保存在哪里？—— 录像先存到应用内的相册，你选择保存后会出现在系统相册。",
            "- 如何找回 Pro？—— 打开付费页点「恢复购买」。购买记录绑定你的 Apple 账户，而不是本机。",
            "- 怎么关掉美颜？—— 设置 → 美颜：关闭「美颜磨皮」即可；强度、滤镜风格、局部精修与虚拟背景属于 Pro 功能。",
            "- 应用需要联网吗？—— 只有在 App Store 加载价格、购买或恢复 Pro 时才联网，录制、合成与字幕都在本机完成。",
            "- 哪些机型支持？—— 双摄同录需要 iPhone XS 及更新机型，其余功能在更早机型也可使用。",
        ]),
        ("反馈前请先确认", [
            "卸载应用不会删除你已保存到相册的视频，但会清除应用内的设置。请先导出需要保留的素材，再把上面的信息发给我们。",
        ]),
    ],
    "foot": {"privacy": "隐私政策", "support": "支持与反馈", "terms": "使用条款", "home": "EchoLinkLab"},
}

CONTENT["support"]["zh-Hant"] = {
    "title": "雙視相機 支援與回饋",
    "h1": "雙視相機 支援與回饋",
    "meta": "EchoLinkLab · 支援與回饋",
    "sections": [
        ("聯絡我們", [
            "請寄信至 <a href=\"mailto:{email}\">{email}</a>，並附上機型、iOS 版本與 App 版本（設定 → 關於 → 版本）。由於 App 不收集資料，我們無法檢視你的錄影，請盡量提供截圖或文字說明。",
        ]),
        ("常見問題", [
            "- 影片存在哪裡？—— 錄影先存到 App 內的相簿，你選擇儲存後才會出現在系統相簿。",
            "- 如何找回 Pro？—— 開啟付費頁點「恢復購買」。購買紀錄綁定你的 Apple 帳號，而非本機。",
            "- 如何關閉美肌？—— 設定 → 美肌：關閉「美肌磨皮」即可；強度、濾鏡風格、局部修飾與虛擬背景為 Pro 功能。",
            "- App 需要連網嗎？—— 只有在 App Store 載入價格、購買或恢復 Pro 時才連網，錄影、合成與字幕都在本機完成。",
            "- 支援哪些機型？—— 雙鏡頭同時錄影需 iPhone XS 或後續機型，其他功能在更早機型亦可使用。",
        ]),
        ("回饋前請先確認", [
            "解除安裝不會刪除已存入相簿的影片，但會清除 App 內設定。請先備份需要保留的素材，再把上述資訊寄給我們。",
        ]),
    ],
    "foot": {"privacy": "隱私權政策", "support": "支援與回饋", "terms": "使用條款", "home": "EchoLinkLab"},
}

CONTENT["support"]["de"] = {
    "title": "DualView Camera – Support",
    "h1": "DualView Camera – Support",
    "meta": "EchoLinkLab · Support und Feedback",
    "sections": [
        ("Kontakt", [
            "Schreib uns an <a href=\"mailto:{email}\">{email}</a> – mit iPhone-Modell, iOS-Version und App-Version (Einstellungen → Info). Da die App nichts erfasst, können wir deine Aufnahmen nicht einsehen; ein Screenshot oder eine kurze Beschreibung hilft uns weiter.",
        ]),
        ("Häufige Fragen", [
            "- Wo sind meine Videos? – Aufnahmen liegen in der Galerie der App und, wenn du es wählst, in deiner Fotomediathek.",
            "- Wie bekomme ich Pro zurück? – Öffne die Kaufseite und tippe auf „Kauf wiederherstellen“. Der Kauf ist an deine Apple-ID gebunden.",
            "- Wie schalte ich die Schönheit aus? – Einstellungen → Schönheit: Weichzeichnung deaktivieren; Intensität, Filter, Retusche und virtueller Hintergrund sind Pro.",
            "- Braucht die App Internet? – Nur zum Laden des Preises sowie für Kauf und Wiederherstellung über den App Store. Aufnehmen, Rechnen und Untertitel laufen auf dem Gerät.",
            "- Welche Geräte? – Dual-Kamera-Aufnahme erfordert iPhone XS oder neuer; übrige Funktionen gehen auch auf älteren Modellen.",
        ]),
        ("Vor dem Melden", [
            "Eine Deinstallation löscht keine gesicherten Videos, entfernt aber die Einstellungen der App. Exportiere zuerst, was du behalten willst.",
        ]),
    ],
    "foot": {"privacy": "Datenschutz", "support": "Support", "terms": "Nutzungsbedingungen", "home": "EchoLinkLab"},
}

CONTENT["support"]["fr"] = {
    "title": "DualView Camera – Assistance",
    "h1": "DualView Camera – Assistance",
    "meta": "EchoLinkLab · Assistance et retours",
    "sections": [
        ("Nous écrire", [
            "Écrivez à <a href=\"mailto:{email}\">{email}</a> en précisant le modèle d'iPhone, la version d'iOS et la version de l'app (Réglages → À propos). L'app ne collectant rien, nous ne voyons pas vos vidéos : une capture d'écran ou une description courte nous aide.",
        ]),
        ("Questions fréquentes", [
            "- Où sont mes vidéos ? — Les enregistrements restent dans la galerie de l'app puis, si vous le demandez, dans votre photothèque.",
            "- Comment retrouver Pro ? — Ouvrez l'écran d'achat et touchez « Restaurer l'achat ». L'achat est lié à votre identifiant Apple.",
            "- Comment désactiver la beauté ? — Réglages → Beauté : coupez le lissage ; intensité, filtres, retouche et arrière-plan virtuel sont des fonctions Pro.",
            "- L'app a-t-elle besoin d'Internet ? — Uniquement pour charger le prix, acheter ou restaurer via l'App Store. Enregistrement, calcul et sous-titres se font sur l'appareil.",
            "- Quels iPhone ? — L'enregistrement double caméra exige un iPhone XS ou plus récent ; le reste fonctionne sur les modèles antérieurs.",
        ]),
        ("Avant de signaler", [
            "Désinstaller n'efface pas les vidéos déjà enregistrées dans la photothèque, mais supprime les réglages de l'app. Exportez d'abord ce que vous souhaitez garder.",
        ]),
    ],
    "foot": {"privacy": "Confidentialité", "support": "Assistance", "terms": "Conditions d'utilisation", "home": "EchoLinkLab"},
}

CONTENT["support"]["ja"] = {
    "title": "DualView Camera サポート",
    "h1": "DualView Camera サポート",
    "meta": "EchoLinkLab · サポートとフィードバック",
    "sections": [
        ("お問い合わせ", [
            "<a href=\"mailto:{email}\">{email}</a> までご連絡ください。iPhone 機種、iOS バージョン、アプリのバージョン（設定 → 情報）を添えていただけると再現しやすくなります。アプリはデータを収集していないため、録画内容をこちらで見ることはできません。スクリーンショットや状況の説明をご送付ください。",
        ]),
        ("よくあるご質問", [
            "- 動画はどこに？ — 録画はまずアプリ内のギャラリーに保存され、選べばフォトライブラリにも追加されます。",
            "- Pro を取り戻すには？ — 課金画面の「購入を復元」をタップしてください。購入は Apple ID に紐付きます。",
            "- 美肌を切るには？ — 設定 → 美肌で「美肌補正」をオフにします。強度、フィルター、部分レタッチ、仮想背景は Pro 機能です。",
            "- ネットは必要？ — App Store での価格読み込み・購入・復元のみ。撮影も合成も字幕も端末内で処理します。",
            "- 対応機種は？ — デュアルカメラ録画は iPhone XS 以降、その他の機能はそれ以前の機種でも使えます。",
        ]),
        ("ご報告の前に", [
            "アプリを削除しても保存済みの動画は消えませんが、アプリ内の設定はリセットされます。必要な素材は先に書き出してください。",
        ]),
    ],
    "foot": {"privacy": "プライバシーポリシー", "support": "サポート", "terms": "利用規約", "home": "EchoLinkLab"},
}

CONTENT["support"]["ko"] = {
    "title": "DualView Camera 지원",
    "h1": "DualView Camera 지원",
    "meta": "EchoLinkLab · 지원 및 의견",
    "sections": [
        ("문의 방법", [
            "<a href=\"mailto:{email}\">{email}</a>으로 iPhone 기종, iOS 버전, 앱 버전(설정 → 정보 → 버전)을 적어 보내 주세요. 앱이 데이터를 수집하지 않으므로 녹화물은 확인할 수 없으니 스크린샷이나 상황 설명을 첨부해 주시면 좋습니다.",
        ]),
        ("자주 묻는 질문", [
            "- 영상은 어디에? — 녹화물은 먼저 앱 내 갤러리에 저장되고, 선택하면 사진 보관함으로 이동합니다.",
            "- Pro를 되찾으려면? — 결제 화면에서 '구입 복원'을 누르세요. 구매는 Apple ID에 연결됩니다.",
            "- 보정을 끄는 방법? — 설정 → 보정에서 '피부 보정'을 끄면 됩니다. 강도, 필터, 부분 레터칭, 가상 배경은 Pro 기능입니다.",
            "- 인터넷이 필요한가요? — App Store에서 가격 불러오기, 구매, 복원에만 연결되고 녹화·합성·자막은 기기에서 처리됩니다.",
            "- 지원 기종은? — 듀얼 카메라 녹화는 iPhone XS 이후 기종이며 나머지 기능은 이전 기종에서도 사용할 수 있습니다.",
        ]),
        ("신고 전에", [
            "앱을 삭제해도 이미 보관함에 저장한 영상은 지워지지 않지만 앱 설정은 초기화됩니다. 필요한 자료는 먼저 내보내 주세요.",
        ]),
    ],
    "foot": {"privacy": "개인정보 처리방침", "support": "지원", "terms": "이용약관", "home": "EchoLinkLab"},
}

CONTENT["support"]["ar"] = {
    "title": "DualView Camera — الدعم",
    "h1": "DualView Camera — الدعم",
    "meta": "EchoLinkLab · الدعم والملاحظات",
    "sections": [
        ("تواصل معنا", [
            "راسلنا على <a href=\"mailto:{email}\">{email}</a> مع طراز الآيفون وإصدار iOS وإصدار التطبيق (الإعدادات ← حول). لأن التطبيق لا يجمع بيانات، لا يمكننا الاطّلاع على تسجيلاتك، فأرفق لقطة شاشة أو وصفًا مختصرًا.",
        ]),
        ("أسئلة متكررة", [
            "- أين مقاطع الفيديو؟ — تُحفظ التسجيلات في معرض التطبيق، ثم في مكتبة الصور عندما تختار ذلك.",
            "- كيف أستعيد Pro؟ — افتح صفحة الشراء واضغط «استعادة الشراء». الشراء مرتبط بمعرّف Apple لديك.",
            "- كيف أوقف التجميل؟ — الإعدادات ← التجميل: عطّل تنعيم البشرة؛ الشدة والأنماط والتجميل الموضعي والخلفية الافتراضية ميزة Pro.",
            "- هل يحتاج التطبيق الإنترنت؟ — فقط لتحميل السعر والشراء والاستعادة عبر App Store. التسجيل والمعالجة والتسميات تتم على الجهاز.",
            "- ما الأجهزة المدعومة؟ — التسجيل بالكاميرا المزدوجة يتطلب iPhone XS أو أحدث، وبقية الميزات تعمل على الطرازات الأقدم.",
        ]),
        ("قبل الإبلاغ", [
            "حذف التطبيق لا يمسح الفيديوهات المحفوظة في مكتبة الصور، لكنه يعيد ضبط إعدادات التطبيق. صدّر ما تريد الاحتفاظ به أولًا.",
        ]),
    ],
    "foot": {"privacy": "سياسة الخصوصية", "support": "الدعم", "terms": "شروط الاستخدام", "home": "EchoLinkLab"},
}

CONTENT["support"]["es"] = {
    "title": "DualView Camera — Soporte",
    "h1": "DualView Camera — Soporte",
    "meta": "EchoLinkLab · Soporte y comentarios",
    "sections": [
        ("Escríbenos", [
            "Escribe a <a href=\"mailto:{email}\">{email}</a> indicando modelo de iPhone, versión de iOS y versión de la app (Ajustes → Acerca de). Como la app no recopila nada, no podemos ver tus grabaciones: adjunta una captura o una descripción breve.",
        ]),
        ("Preguntas frecuentes", [
            "- ¿Dónde están mis vídeos? — Las grabaciones se guardan en la galería de la app y, si lo pides, en tu fototeca.",
            "- ¿Cómo recupero Pro? — Abre la pantalla de compra y pulsa «Restaurar compra». La compra está ligada a tu ID de Apple.",
            "- ¿Cómo quito la belleza? — Ajustes → Belleza: desactiva el suavizado; intensidad, filtros, retoque y fondo virtual son funciones Pro.",
            "- ¿Necesita internet la app? — Solo para cargar el precio, comprar o restaurar en App Store. Grabar, componer y los subtítulos se hacen en el dispositivo.",
            "- ¿Qué iPhone? — La grabación con doble cámara requiere iPhone XS o posterior; lo demás funciona en modelos anteriores.",
        ]),
        ("Antes de reportar", [
            "Desinstalar no borra los vídeos ya guardados en la fototeca, pero sí reinicia los ajustes de la app. Exporta antes lo que quieras conservar.",
        ]),
    ],
    "foot": {"privacy": "Privacidad", "support": "Soporte", "terms": "Términos de uso", "home": "EchoLinkLab"},
}

CONTENT["support"]["pt"] = {
    "title": "DualView Camera — Suporte",
    "h1": "DualView Camera — Suporte",
    "meta": "EchoLinkLab · Suporte e comentários",
    "sections": [
        ("Fale conosco", [
            "Escreva para <a href=\"mailto:{email}\">{email}</a> informando o modelo do iPhone, a versão do iOS e a versão do app (Ajustes → Sobre). Como o app não coleta nada, não vemos suas gravações: anexe uma captura de tela ou uma descrição curta.",
        ]),
        ("Perguntas frequentes", [
            "- Onde estão meus vídeos? — As gravações ficam na galeria do app e, se você escolher, na sua biblioteca de fotos.",
            "- Como recupero o Pro? — Abra a tela de compra e toque em «Restaurar compra». A compra está vinculada ao seu ID Apple.",
            "- Como desligo a beleza? — Ajustes → Beleza: desative o suavizado; intensidade, filtros, retoque e fundo virtual são recursos Pro.",
            "- O app precisa de internet? — Só para carregar o preço, comprar ou restaurar na App Store. Gravar, compor e gerar legendas acontece no dispositivo.",
            "- Quais iPhones? — A gravação com câmera dupla exige iPhone XS ou posterior; o resto funciona em modelos anteriores.",
        ]),
        ("Antes de relatar", [
            "Desinstalar não apaga os vídeos já salvos na biblioteca, mas zera os ajustes do app. Exporte antes o que quiser guardar.",
        ]),
    ],
    "foot": {"privacy": "Privacidade", "support": "Suporte", "terms": "Termos de uso", "home": "EchoLinkLab"},
}

CONTENT["support"]["th"] = {
    "title": "DualView Camera — การสนับสนุน",
    "h1": "DualView Camera — การสนับสนุน",
    "meta": "EchoLinkLab · การสนับสนุนและข้อเสนอแนะ",
    "sections": [
        ("ติดต่อเรา", [
            "ส่งอีเมลถึง <a href=\"mailto:{email}\">{email}</a> พร้อมระบุรุ่น iPhone เวอร์ชัน iOS และเวอร์ชันแอป (การตั้งค่า → เกี่ยวกับ) เนื่องจากแอปไม่เก็บข้อมูล เราจึงดูวิดีโอของคุณไม่ได้ กรุณาแนบภาพหน้าจอหรือคำอธิบายย่อ",
        ]),
        ("คำถามที่พบบ่อย", [
            "- วิดีโออยู่ที่ไหน — ไฟล์บันทึกอยู่ในแกลเลอรีของแอป และจะไปโผล่ในคลังรูปภาพเมื่อคุณเลือกบันทึก",
            "- กู้คืน Pro อย่างไร — เปิดหน้าชำระเงินแล้วแตะ «กู้คืนการซื้อ» การซื้อผูกกับ Apple ID ของคุณ",
            "- ปิดความงามอย่างไร — การตั้งค่า → ความงาม: ปิดการปรับผิวเรียบ ส่วนความเข้ม ฟิลเตอร์ รีทัช และฉากเสมือนเป็นฟีเจอร์ Pro",
            "- แอปต้องต่อเน็ตไหม — เฉพาะตอนโหลดราคา ซื้อ หรือกู้คืนผ่าน App Store เท่านั้น การบันทึก การรวมคลิป และคำบรรยายทำบนอุปกรณ์",
            "- รองรับเครื่องไหน — การบันทึกด้วยกล้องคู่ต้องใช้ iPhone XS ขึ้นไป ฟีเจอร์อื่นใช้กับรุ่นเก่าได้",
        ]),
        ("ก่อนแจ้งปัญหา", [
            "การลบแอปไม่ลบวิดีโอที่บันทึกไว้ในคลังรูปภาพ แต่จะรีเซ็ตการตั้งค่าภายในแอป กรุณาส่งออกสิ่งที่จะเก็บไว้ก่อน",
        ]),
    ],
    "foot": {"privacy": "นโยบายความเป็นส่วนตัว", "support": "การสนับสนุน", "terms": "ข้อกำหนดการใช้งาน", "home": "EchoLinkLab"},
}

CONTENT["support"]["vi"] = {
    "title": "DualView Camera — Hỗ trợ",
    "h1": "DualView Camera — Hỗ trợ",
    "meta": "EchoLinkLab · Hỗ trợ và phản hồi",
    "sections": [
        ("Liên hệ với chúng tôi", [
            "Hãy viết thư đến <a href=\"mailto:{email}\">{email}</a>. Cho biết model iPhone, phiên bản iOS và phiên bản ứng dụng (Cài đặt → Giới thiệu) giúp chúng tôi tái hiện sự cố. Vì ứng dụng không thu thập dữ liệu, chúng tôi không thể xem bản ghi của bạn — hãy đính kèm ảnh chụp màn hình hoặc mô tả ngắn thay thế.",
        ]),
        ("Câu hỏi thường gặp", [
            "- Video của tôi ở đâu? — Bản ghi được lưu vào thư viện trong ứng dụng và, khi bạn chọn, vào thư viện ảnh của bạn.",
            "- Làm sao lấy lại Pro? — Mở màn hình thanh toán và chạm Khôi phục giao dịch mua. Giao dịch mua gắn với Apple ID của bạn, không gắn với bản cài ứng dụng này.",
            "- Làm sao tắt làm đẹp? — Cài đặt → Làm đẹp: tắt tính năng làm mịn da; cường độ, kiểu bộ lọc, chỉnh sửa cục bộ và nền ảo là tính năng Pro.",
            "- Ứng dụng có cần mạng không? — Chỉ cần mạng để tải giá, mua hoặc khôi phục Pro qua App Store. Quay, chỉnh sửa và phụ đề chạy trên thiết bị.",
            "- Những iPhone nào được hỗ trợ? — Quay camera kép cần iPhone XS trở lên; các tính năng khác hoạt động trên các model cũ hơn.",
        ]),
        ("Trước khi báo lỗi", [
            "Cài lại ứng dụng không xóa video đã lưu của bạn, nhưng sẽ xóa cài đặt trong ứng dụng. Hãy xuất những gì bạn muốn giữ lại trước, rồi gửi cho chúng tôi các chi tiết ở trên.",
        ]),
    ],
    "foot": {"privacy": "Chính sách quyền riêng tư", "support": "Hỗ trợ", "terms": "Điều khoản sử dụng", "home": "EchoLinkLab"},
}

CONTENT["support"]["ms"] = {
    "title": "DualView Camera — Sokongan",
    "h1": "DualView Camera — Sokongan",
    "meta": "EchoLinkLab · Sokongan dan maklum balas",
    "sections": [
        ("Hubungi kami", [
            "Hantarkan e-mel kepada <a href=\"mailto:{email}\">{email}</a>. Menyertakan model iPhone, versi iOS dan versi aplikasi (Tetapan → Perihal) membantu kami menyelesaikan masalah. Oleh kerana aplikasi tidak mengumpul data, kami tidak dapat melihat rakaman anda — lampirkan tangkapan skrin atau penerangan ringkas sebagai gantinya.",
        ]),
        ("Soalan lazim", [
            "- Di manakah video saya? — Rakaman disimpan dalam galeri aplikasi dan, apabila anda memilih, dalam pustaka foto anda.",
            "- Bagaimana memulihkan Pro? — Buka skrin pembelian dan ketik Pulihkan Pembelian. Pembelian terikat pada Apple ID anda, bukan pada aplikasi ini.",
            "- Bagaimana mematikan kecantikan? — Tetapan → Kecantikan: matikan pelicinan muka; keamatan, gaya penapis, sentuhan setempat dan latar maya ialah ciri Pro.",
            "- Perlukah aplikasi ini internet? — Hanya untuk memuatkan harga, membeli atau memulihkan Pro melalui App Store. Merakam, menyunting dan sari kata berjalan pada peranti.",
            "- iPhone mana yang disokong? — Rakaman kamera dwi memerlukan iPhone XS atau lebih baharu; ciri lain berfungsi pada model lama.",
        ]),
        ("Sebelum melaporkan masalah", [
            "Memasang semula aplikasi tidak memadam video yang telah disimpan, tetapi memadam tetapan dalam aplikasi. Eksport apa sahaja yang ingin anda simpan terlebih dahulu, kemudian hantar butiran di atas kepada kami.",
        ]),
    ],
    "foot": {"privacy": "Dasar Privasi", "support": "Sokongan", "terms": "Terma Penggunaan", "home": "EchoLinkLab"},
}

CONTENT["terms"] = {}

CONTENT["terms"]["en"] = {
    "title": "DualView Camera — Terms of Use",
    "h1": "DualView Camera — Terms of Use",
    "meta": "Effective: December 28, 2026 · EchoLinkLab",
    "sections": [
        ("License", [
            "EchoLinkLab grants you a personal, non-exclusive, non-transferable license to use DualView Camera on Apple devices you own or control, as permitted by Apple's App Store Terms of Service.",
        ]),
        ("Pro purchase", [
            "Pro is a one-time purchase with no subscription and no auto-renewal. It unlocks beauty intensity, filter styles, local retouching, virtual backgrounds and removes the free-version recording limit and watermark. Family Sharing is supported. Payments are processed by Apple, and refunds are handled by Apple under the App Store refund policy.",
        ]),
        ("Using the app responsibly", [
            "Record only where you are allowed to, and respect the people you film: get consent where required and follow local law on image and audio capture. Do not use the app to create or distribute unlawful content. You own your recordings and are responsible for them.",
        ]),
        ("Standard EULA and changes", [
            "The app is distributed through the App Store under Apple's <a href=\"{eula}\">Standard End User License Agreement</a>. We may update these terms with new versions; the effective date above changes accordingly.",
        ]),
    ],
    "foot": {"privacy": "Privacy Policy", "support": "Support", "terms": "Terms of Use", "home": "EchoLinkLab"},
}

CONTENT["terms"]["zh-Hans"] = {
    "title": "双视相机 使用条款",
    "h1": "双视相机 使用条款",
    "meta": "生效日期：2026 年 12 月 28 日 · EchoLinkLab",
    "sections": [
        ("许可范围", [
            "EchoLinkLab 授予你一项个人的、非独占的、不可转让的使用许可，让你在自己拥有或控制的 Apple 设备上使用双视相机，并须符合 Apple App Store 服务条款。",
        ]),
        ("Pro 买断", [
            "Pro 为一次性买断，没有订阅、不会自动续费。购买后解锁美颜强度、滤镜风格、局部精修与虚拟背景，并取消免费版录制时长限制与水印。支持 Apple 家庭共享。款项由 Apple 收取，退款按 App Store 退款政策由 Apple 处理。",
        ]),
        ("合规使用", [
            "请在允许的场合拍摄，并尊重被拍摄者：需要时先取得同意，遵守当地关于影像与声音采集的法律。不得用本应用制作或传播违法内容。你拥有自己的拍摄内容，也对其负责。",
        ]),
        ("标准协议与更新", [
            "本应用通过 App Store 发行，适用 Apple 的<a href=\"{eula}\">标准最终用户许可协议</a>。我们可能随新版本更新条款，以上生效日期会同步修改。",
        ]),
    ],
    "foot": {"privacy": "隐私政策", "support": "支持与反馈", "terms": "使用条款", "home": "EchoLinkLab"},
}

CONTENT["terms"]["zh-Hant"] = {
    "title": "雙視相機 使用條款",
    "h1": "雙視相機 使用條款",
    "meta": "生效日期：2026 年 12 月 28 日 · EchoLinkLab",
    "sections": [
        ("授權範圍", [
            "EchoLinkLab 授予你一項個人的、非獨佔的、不可轉讓的使用授權，得在你擁有或控制的 Apple 裝置上使用雙視相機，並須符合 Apple App Store 服務條款。",
        ]),
        ("Pro 買斷", [
            "Pro 為一次性買斷，無訂閱、不會自動續費。購買後解鎖美肌強度、濾鏡風格、局部修飾與虛擬背景，並取消免費版錄影時數限制與浮水印。支援 Apple 家人共享。款項由 Apple 收取，退款依 App Store 退款政策由 Apple 處理。",
        ]),
        ("合規使用", [
            "請在允許的場合拍攝，並尊重被拍攝者：必要時先取得同意，遵守當地關於影像與聲音蒐集的法規。不得用本 App 製作或散布違法內容。你擁有自己的拍攝內容，也須對其負責。",
        ]),
        ("標準協議與更新", [
            "本 App 透過 App Store 發行，適用 Apple 的<a href=\"{eula}\">標準最終使用者授權合約</a>。我們可能隨新版本更新條款，上方生效日期會同步修改。",
        ]),
    ],
    "foot": {"privacy": "隱私權政策", "support": "支援與回饋", "terms": "使用條款", "home": "EchoLinkLab"},
}

CONTENT["terms"]["de"] = {
    "title": "DualView Camera – Nutzungsbedingungen",
    "h1": "DualView Camera – Nutzungsbedingungen",
    "meta": "Gültig ab: 28. Dezember 2026 · EchoLinkLab",
    "sections": [
        ("Lizenz", [
            "EchoLinkLab gewährt dir eine persönliche, nicht ausschließliche und nicht übertragbare Lizenz, DualView Camera auf Apple-Geräten zu nutzen, die dir gehören oder die du kontrollierst – gemäß den App-Store-Bedingungen von Apple.",
        ]),
        ("Pro-Kauf", [
            "Pro ist ein einmaliger Kauf ohne Abonnement und ohne automatische Verlängerung. Er schaltet Intensität, Filter, Retusche und virtuellen Hintergrund frei und entfernt Zeitlimit und Wasserzeichen der kostenlosen Version. Familienfreigabe wird unterstützt. Die Zahlung wickelt Apple ab; Erstattungen erfolgen nach der App-Store-Erstattungsrichtlinie durch Apple.",
        ]),
        ("Verantwortungsvolle Nutzung", [
            "Nehme nur dort auf, wo du darfst, und respektiere gefilmte Personen: hole wo nötig deren Einwilligung ein und beachte lokales Recht zu Bild- und Tonaufnahmen. Erzeuge und verbreite keine rechtswidrigen Inhalte. Deine Aufnahmen gehören dir; du trägst die Verantwortung dafür.",
        ]),
        ("Standard-EULA und Änderungen", [
            "Die App wird über den App Store gemäß der <a href=\"{eula}\">Standard-Endbenutzer-Lizenzvereinbarung</a> von Apple vertrieben. Wir können diese Bedingungen mit neuen Versionen anpassen; das Gültigdatum oben ändert sich entsprechend.",
        ]),
    ],
    "foot": {"privacy": "Datenschutz", "support": "Support", "terms": "Nutzungsbedingungen", "home": "EchoLinkLab"},
}

CONTENT["terms"]["fr"] = {
    "title": "DualView Camera – Conditions d'utilisation",
    "h1": "DualView Camera – Conditions d'utilisation",
    "meta": "En vigueur : 28 décembre 2026 · EchoLinkLab",
    "sections": [
        ("Licence", [
            "EchoLinkLab vous accorde une licence personnelle, non exclusive et non cessible pour utiliser DualView Camera sur les appareils Apple que vous possédez ou contrôlez, conformément aux conditions de l'App Store d'Apple.",
        ]),
        ("Achat Pro", [
            "Pro est un achat unique, sans abonnement ni renouvellement automatique : il débloque l'intensité, les filtres, la retouche et l'arrière-plan virtuel, et retire la limite de durée et le filigrane de la version gratuite. Le partage familial est pris en charge. Le paiement est assuré par Apple, les remboursements suivent la politique de remboursement de l'App Store.",
        ]),
        ("Usage responsable", [
            "Enregistrez uniquement là où vous y êtes autorisé et respectez les personnes filmées : recueillez le consentement requis et respectez la loi locale sur la capture d'images et de son. Ne créez ni ne diffusez aucun contenu illicite. Vos enregistrements vous appartiennent et vous en êtes responsable.",
        ]),
        ("Contrat standard et mises à jour", [
            "L'app est distribuée via l'App Store selon le <a href=\"{eula}\">Contrat de licence d'utilisation finale standard</a> d'Apple. Nous pouvons modifier ces conditions avec de nouvelles versions ; la date ci-dessus est alors mise à jour.",
        ]),
    ],
    "foot": {"privacy": "Confidentialité", "support": "Assistance", "terms": "Conditions d'utilisation", "home": "EchoLinkLab"},
}

CONTENT["terms"]["ja"] = {
    "title": "DualView Camera 利用規約",
    "h1": "DualView Camera 利用規約",
    "meta": "施行日：2026年12月28日 · EchoLinkLab",
    "sections": [
        ("ライセンス", [
            "EchoLinkLab は、あなたが所有または管理する Apple 端末上で本アプリを利用する、個人的・非独占・譲渡不可のライセンスを付与します。Apple の App Store 利用条件に従うものとします。",
        ]),
        ("Pro について", [
            "Pro は買い切りで、サブスクリプションや自動更新はありません。強度、フィルター、部分レタッチ、仮想背景が利用可能になり、無料版の録画時間制限と透かしが外れます。ファミリー共有に対応。決済は Apple が行い、返金は App Store の方針に従って Apple が処理します。",
        ]),
        ("適切なご利用", [
            "撮影が認められた場所で利用し、映り込む人を尊重してください。必要な場合は同意を得て、映像・音声の記録に関する現地法を遵守してください。違法なコンテンツの作成・配布にはご利用いただけません。撮影物の権利と責任はご利用者に帰属します。",
        ]),
        ("標準契約書と変更", [
            "本アプリは App Store 経由で配布され、Apple の<a href=\"{eula}\">標準最終ユーザー使用許諾契約</a>が適用されます。新しいバージョンとともに本規約を変更することがあり、その場合は施行日が更新されます。",
        ]),
    ],
    "foot": {"privacy": "プライバシーポリシー", "support": "サポート", "terms": "利用規約", "home": "EchoLinkLab"},
}

CONTENT["terms"]["ko"] = {
    "title": "DualView Camera 이용약관",
    "h1": "DualView Camera 이용약관",
    "meta": "시행일: 2026년 12월 28일 · EchoLinkLab",
    "sections": [
        ("라이선스", [
            "EchoLinkLab은 귀하가 소유하거나 관리하는 Apple 기기에서 본 앱을 사용하기 위한 개인적, 비독점, 양도 불가능한 라이선스를 부여합니다. Apple App Store 서비스 조건을 따라야 합니다.",
        ]),
        ("Pro 구매", [
            "Pro는 구독이나 자동 갱신이 없는 일시불 구매이며, 강도·필터·부분 레터칭·가상 배경이 열리고 무료 버전의 녹화 시간 제한과 워터마크가 제거됩니다. 가족 공유를 지원합니다. 결제는 Apple이 처리하고 환불은 App Store 환불 정책에 따라 Apple이 결정합니다.",
        ]),
        ("책임 있는 사용", [
            "촬영이 허용된 장소에서만 사용하고 촬영 대상자를 존중하세요. 필요한 경우 동의를 받고 영상·음성 녹취에 관한 현지 법을 준수해야 합니다. 불법 콘텐츠를 만들거나 배포하는 용도로 사용할 수 없으며, 녹화물에 대한 권리와 책임은 사용자에게 있습니다.",
        ]),
        ("표준 계약과 변경", [
            "본 앱은 App Store를 통해 배포되며 Apple의 <a href=\"{eula}\">표준 최종 사용자 사용권 계약</a>이 적용됩니다. 새 버전과 함께 조건이 변경될 수 있으며, 위의 시행일이 함께 갱신됩니다.",
        ]),
    ],
    "foot": {"privacy": "개인정보 처리방침", "support": "지원", "terms": "이용약관", "home": "EchoLinkLab"},
}

CONTENT["terms"]["ar"] = {
    "title": "DualView Camera — شروط الاستخدام",
    "h1": "DualView Camera — شروط الاستخدام",
    "meta": "سارية من: 28 ديسمبر 2026 · EchoLinkLab",
    "sections": [
        ("الترخيص", [
            "تمنحك EchoLinkLab ترخيصًا شخصيًا وغير حصري وغير قابل للتحويل لاستخدام DualView Camera على أجهزة Apple التي تملكها أو تتحكّم بها، وفق شروط استخدام App Store من Apple.",
        ]),
        ("شراء Pro", [
            "ترقية Pro شراء لمرة واحدة بلا اشتراك ولا تجديد تلقائي؛ تفتح الشدة والأنماط والتجميل الموضعي والخلفية الافتراضية وتزيل حدّ المدة والعلامة المائية في الإصدار المجاني. تدعم المشاركة العائلية. تجري Apple عملية الدفع، وتُعالَج عمليات الاسترداد وفق سياسة الاسترداد في App Store.",
        ]),
        ("الاستخدام المسؤول", [
            "سجّل حيث يُسمح لك بذلك، واحترم من تصوّرهم: احصل على الموافقة عند الحاجة والتزم بقوانين التصوير الصوتي والمرئي المحلية. لا تستخدم التطبيق لإنشاء محتوى غير قانوني أو نشره. التسجيلات ملكك وأنت مسؤول عنها.",
        ]),
        ("الاتفاقية القياسية والتحديثات", [
            "يُوزَّع التطبيق عبر App Store وفق <a href=\"{eula}\">اتفاقية ترخيص المستخدم النهائي القياسية</a> من Apple. قد نحدّث هذه الشروط مع إصدارات جديدة، ويتغيّر تاريخ السريان أعلاه تبعًا لذلك.",
        ]),
    ],
    "foot": {"privacy": "سياسة الخصوصية", "support": "الدعم", "terms": "شروط الاستخدام", "home": "EchoLinkLab"},
}

CONTENT["terms"]["es"] = {
    "title": "DualView Camera — Términos de uso",
    "h1": "DualView Camera — Términos de uso",
    "meta": "Vigente desde: 28 de diciembre de 2026 · EchoLinkLab",
    "sections": [
        ("Licencia", [
            "EchoLinkLab te concede una licencia personal, no exclusiva e intransferible para usar DualView Camera en los dispositivos Apple que poseas o controles, conforme a las condiciones de App Store de Apple.",
        ]),
        ("Compra de Pro", [
            "Pro es una compra única, sin suscripción ni renovación automática: desbloquea intensidad, filtros, retoque y fondo virtual, y quita el límite de tiempo y la marca de agua de la versión gratuita. Admite En Familia. El pago lo gestiona Apple y los reembolsos se tramitan según la política de reembolsos de App Store.",
        ]),
        ("Uso responsable", [
            "Graba solo donde esté permitido y respeta a las personas que filmas: obtén consentimiento cuando haga falta y cumple la normativa local sobre captura de imagen y audio. No uses la app para crear o difundir contenido ilegal. Las grabaciones son tuyas y tú respondes por ellas.",
        ]),
        ("EULA estándar y cambios", [
            "La app se distribuye en App Store bajo el <a href=\"{eula}\">Contrato de licencia estándar de usuario final</a> de Apple. Podemos actualizar estos términos con nuevas versiones; la fecha de vigencia indicada cambia en consecuencia.",
        ]),
    ],
    "foot": {"privacy": "Privacidad", "support": "Soporte", "terms": "Términos de uso", "home": "EchoLinkLab"},
}

CONTENT["terms"]["pt"] = {
    "title": "DualView Camera — Termos de uso",
    "h1": "DualView Camera — Termos de uso",
    "meta": "Em vigor desde: 28 de dezembro de 2026 · EchoLinkLab",
    "sections": [
        ("Licença", [
            "A EchoLinkLab concede a você uma licença pessoal, não exclusiva e intransferível para usar o DualView Camera em dispositivos Apple que você possua ou controle, conforme os termos da App Store da Apple.",
        ]),
        ("Compra do Pro", [
            "O Pro é uma compra única, sem assinatura nem renovação automática: libera intensidade, filtros, retoque e fundo virtual e remove o limite de duração e a marca d'água da versão gratuita. Compatível com Compartilhamento Familiar. O pagamento é processado pela Apple e os reembolsos seguem a política de reembolsos da App Store.",
        ]),
        ("Uso responsável", [
            "Grave apenas onde for permitido e respeite as pessoas filmadas: obtenha consentimento quando necessário e cumpra a legislação local sobre captação de imagem e áudio. Não use o app para criar ou distribuir conteúdo ilegal. As gravações são suas e você responde por elas.",
        ]),
        ("EULA padrão e alterações", [
            "O app é distribuído pela App Store sob o <a href=\"{eula}\">Contrato de Licença de Usuário Final Padrão</a> da Apple. Podemos atualizar estes termos em novas versões; a data de vigência acima muda conforme o caso.",
        ]),
    ],
    "foot": {"privacy": "Privacidade", "support": "Suporte", "terms": "Termos de uso", "home": "EchoLinkLab"},
}

CONTENT["terms"]["th"] = {
    "title": "DualView Camera — ข้อกำหนดการใช้งาน",
    "h1": "DualView Camera — ข้อกำหนดการใช้งาน",
    "meta": "มีผลตั้งแต่: 28 ธันวาคม 2026 · EchoLinkLab",
    "sections": [
        ("สัญญาอนุญาต", [
            "EchoLinkLab มอบสัญญาอนุญาตส่วนบุคคล ไม่แต่เพียงผู้เดียว และโอนต่อไม่ได้ ให้คุณใช้ DualView Camera บนอุปกรณ์ Apple ที่เป็นของคุณหรืออยู่ในการควบคุมของคุณ ภายใต้ข้อกำหนดการใช้งาน App Store ของ Apple",
        ]),
        ("การซื้อ Pro", [
            "Pro เป็นการซื้อครั้งเดียว ไม่มีระบบสมัครสมาชิกและไม่ต่ออายุอัตโนมัติ ปลดล็อกความเข้ม ฟิลเตอร์ การรีทัช และฉากเสมือน พร้อมถอดจำกัดเวลาและลายน้ำของเวอร์ชันฟรีออก รองรับการแชร์ในครอบครัว Apple เป็นผู้ดำเนินการชำระเงิน และการคืนเงินเป็นไปตามนโยบายการคืนเงินของ App Store",
        ]),
        ("การใช้งานอย่างรับผิดชอบ", [
            "บันทึกเฉพาะในสถานที่ที่อนุญาตและเคารพผู้ที่ถูกถ่าย ขอความยินยอมเมื่อจำเป็น และปฏิบัติตามกฎหมายท้องถิ่นว่าด้วยการบันทึกภาพและเสียง ห้ามใช้แอปสร้างหรือเผยแพร่เนื้อหาที่ผิดกฎหมาย คุณเป็นเจ้าของไฟล์บันทึกและต้องรับผิดชอบต่อเนื้อหาเหล่านั้น",
        ]),
        ("ข้อตกลงมาตรฐานและการเปลี่ยนแปลง", [
            "แอปกระจายผ่าน App Store ภายใต้<a href=\"{eula}\">สัญญาอนุญาตผู้ใช้ปลายทางมาตรฐาน</a>ของ Apple เราอาจปรับปรุงข้อกำหนดเหล่านี้พร้อมเวอร์ชันใหม่ และวันที่มีผลข้างต้นจะเปลี่ยนตาม",
        ]),
    ],
    "foot": {"privacy": "นโยบายความเป็นส่วนตัว", "support": "การสนับสนุน", "terms": "ข้อกำหนดการใช้งาน", "home": "EchoLinkLab"},
}



CONTENT["terms"]["vi"] = {
    "title": "DualView Camera — Điều khoản sử dụng",
    "h1": "DualView Camera — Điều khoản sử dụng",
    "meta": "Ngày có hiệu lực: 28 tháng 12, 2026 · EchoLinkLab",
    "sections": [
        ("Giấy phép", [
            "EchoLinkLab cấp cho bạn giấy phép sử dụng cá nhân, không độc quyền, không thể chuyển nhượng để dùng DualView Camera trên các thiết bị Apple mà bạn sở hữu hoặc kiểm soát, theo Điều khoản Dịch vụ App Store của Apple.",
        ]),
        ("Mua Pro", [
            "Pro là gói mua một lần, không có đăng ký và không tự động gia hạn. Pro mở khóa cường độ làm đẹp, kiểu bộ lọc, chỉnh sửa cục bộ và nền ảo; bản miễn phí cũng được bỏ giới hạn độ dài video và gỡ hình mờ. Có hỗ trợ Chia sẻ gia đình. Apple xử lý thanh toán và khoản hoàn tiền theo chính sách hoàn tiền của App Store.",
        ]),
        ("Sử dụng có trách nhiệm", [
            "Chỉ quay ở những nơi được phép và tôn trọng đối tượng được quay: xin phép khi cần thiết và tuân thủ pháp luật địa phương về ghi hình ảnh và âm thanh. Không dùng ứng dụng để tạo hoặc phát tán nội dung bất hợp pháp. Bản ghi thuộc sở hữu của bạn và bạn chịu trách nhiệm về chúng.",
        ]),
        ("Điều khoản chuẩn và thay đổi", [
            "Ứng dụng được phát hành qua App Store theo <a href=\"{eula}\">Thỏa thuận cấp phép sử dụng chuẩn (Standard EULA)</a> của Apple. Chúng tôi có thể cập nhật các điều khoản này cùng các phiên bản mới; ngày có hiệu lực ở trên sẽ thay đổi tương ứng.",
        ]),
    ],
    "foot": {"privacy": "Chính sách quyền riêng tư", "support": "Hỗ trợ", "terms": "Điều khoản sử dụng", "home": "EchoLinkLab"},
}

CONTENT["terms"]["ms"] = {
    "title": "DualView Camera — Terma Penggunaan",
    "h1": "DualView Camera — Terma Penggunaan",
    "meta": "Berkuat kuasa: 28 Disember 2026 · EchoLinkLab",
    "sections": [
        ("Lesen", [
            "EchoLinkLab memberikan anda lesen peribadi, tidak eksklusif dan tidak boleh dipindahkan untuk menggunakan DualView Camera pada peranti Apple yang anda miliki atau kawal, seperti yang dibenarkan oleh Terma Perkhidmatan App Store Apple.",
        ]),
        ("Pembelian Pro", [
            "Pro ialah pembelian sekali sahaja tanpa langganan dan tanpa pembaharuan automatik. Pro membuka keamatan kecantikan, gaya penapis, sentuhan setempat dan latar maya, serta membuang had rakaman dan tera air versi percuma. Perkongsian Keluarga disokong. Pembayaran diproses oleh Apple, dan bayaran balik dikendalikan oleh Apple di bawah polisi bayaran balik App Store.",
        ]),
        ("Penggunaan secara bertanggungjawab", [
            "Rakam hanya di tempat yang dibenarkan dan hormati orang yang anda rakam: dapatkan persetujuan apabila diperlukan dan ikut undang-undang tempatan tentang rakaman imej dan audio. Jangan gunakan aplikasi ini untuk mencipta atau mengedarkan kandungan haram. Rakaman anda adalah milik anda dan anda bertanggungjawab terhadapnya.",
        ]),
        ("EULA standard dan perubahan", [
            "Aplikasi diedarkan melalui App Store di bawah <a href=\"{eula}\">Perjanjian Lesen Pengguna Akhir Standard</a> Apple. Kami mungkin mengemas kini terma ini bersama versi baharu; tarikh kuat kuasa di atas berubah sewajarnya.",
        ]),
    ],
    "foot": {"privacy": "Dasar Privasi", "support": "Sokongan", "terms": "Terma Penggunaan", "home": "EchoLinkLab"},
}

# --------------------------------------------------------------------------
# Page rendering
# --------------------------------------------------------------------------

def lang_links(doc, loc):
    items = []
    for code in LOCALES:
        name = LOCALES[code][2]
        fname = "%s%s.html" % (doc, "" if code == "en" else "-" + code)
        current = ' aria-current="true"' if code == loc else ""
        items.append('<a href="%s"%s>%s</a>' % (fname, current, name))
    return '<div class="langs">%s</div>' % "\n    ".join(items)


def render(doc, loc, data):
    html_lang, direction, native = LOCALES[loc]
    suffix = "" if loc == "en" else "-" + loc
    other = data["foot"]
    sections = []
    for heading, paras in data["sections"]:
        blocks = []
        pending = []
        for p in paras:
            p = p.replace("{email}", EMAIL).replace("{eula}", EULA)
            if p.startswith("- "):
                pending.append("<li>%s</li>" % p[2:])
                continue
            if pending:
                blocks.append("<ul>%s</ul>" % "".join(pending))
                pending = []
            blocks.append("<p>%s</p>" % p)
        if pending:
            blocks.append("<ul>%s</ul>" % "".join(pending))
        sections.append("<h2>%s</h2>\n    %s" % (heading, "\n    ".join(blocks)))

    footer = (
        '<footer><nav>'
        '<a href="privacy-policy%s.html">%s</a>'
        '<a href="support%s.html">%s</a>'
        '<a href="terms%s.html">%s</a>'
        '<a href="%s/apps/dualview/">%s</a>'
        '</nav>'
        '<div>© 2026 EchoLinkLab. %s</div>'
        '</footer>'
    ) % (
        suffix, other["privacy"],
        suffix, other["support"],
        suffix, other["terms"],
        SITE, other["home"],
        "All rights reserved.",
    )

    return """<!DOCTYPE html>
<html lang="%(lang)s" dir="%(dir)s">
<head>
<meta charset="utf-8">
<title>%(title)s</title>
<meta name="description" content="%(desc)s">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<link rel="canonical" href="%(pub)s/dualview/%(file)s">
<meta property="og:type" content="website">
<meta property="og:title" content="%(title)s">
<meta property="og:description" content="%(desc)s">
<meta property="og:url" content="%(pub)s/dualview/%(file)s">
<meta property="og:locale" content="%(oglocale)s">
<meta name="twitter:card" content="summary">
<style>%(css)s</style>
</head>
<body>
<h1>%(h1)s</h1>
<p class="meta">%(meta)s</p>
%(sections)s
%(langs)s
%(footer)s
</body>
</html>
""" % {
        "lang": html_lang,
        "dir": direction,
        "title": data["title"],
        "desc": data["meta"],
        "pub": PUB,
        "oglocale": html_lang.replace("-", "_") if html_lang != "zh-Hans" else "zh_CN",
        "site": SITE,
        "file": "%s%s.html" % (doc, suffix),
        "css": CSS,
        "h1": data["h1"],
        "meta": data["meta"],
        "sections": "\n".join(sections),
        "langs": lang_links(doc, loc),
        "footer": footer,
    }


INDEX = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>DualView Camera — Privacy, Support &amp; Terms</title>
<meta name="description" content="DualView Camera privacy policy, support and terms of use in 13 languages, published by EchoLinkLab.">
<link rel="canonical" href="%(pub)s/dualview/">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<style>%(css)s</style>
</head>
<body>
<h1>DualView Camera</h1>
<p class="meta">EchoLinkLab · Privacy Policy, Support and Terms of Use</p>
<div class="card">
<h2>Choose your language</h2>
<ul>
%(list)s
</ul>
<noscript><p>This page can also be opened directly in any language above.</p></noscript>
</div>
<footer><nav>
<a href="%(site)s/apps/dualview/">EchoLinkLab</a>
<a href="%(appstore)s">App Store</a>
</nav><div>© 2026 EchoLinkLab. All rights reserved.</div></footer>
<script>
(function () {
  var supported = %(supported)s;
  var preferred = navigator.languages || [navigator.language || 'en'];
  var pick = 'en';
  for (var i = 0; i < preferred.length; i++) {
    var p = (preferred[i] || '').toLowerCase();
    if (p.indexOf('zh') === 0) {
      if (p.indexOf('hant') >= 0 || p.indexOf('tw') >= 0 || p.indexOf('hk') >= 0 || p.indexOf('mo') >= 0) { pick = 'zh-Hant'; }
      else { pick = 'zh-Hans'; }
      break;
    }
    for (var j = 0; j < supported.length; j++) {
      if (p.indexOf(supported[j].toLowerCase()) === 0) { pick = supported[j]; break; }
    }
    if (pick !== 'en') { break; }
  }
  if (pick !== 'en' || (preferred[0] || '').toLowerCase().indexOf('en') !== 0) {
    window.location.replace('privacy-policy' + (pick === 'en' ? '' : '-' + pick) + '.html');
  }
})();
</script>
</body>
</html>
"""


def build(app_dir):
    base = os.path.join(ROOT, app_dir)
    if not os.path.isdir(base):
        sys.exit("no such app directory: %s" % base)
    for doc in DOCS:
        table = CONTENT.get(doc)
        if not table:
            sys.exit("no content for doc: %s" % doc)
        for loc in LOCALES:
            if loc not in table:
                sys.exit("missing %s translation for %s" % (loc, doc))
            out = os.path.join(base, "%s%s.html" % (doc, "" if loc == "en" else "-" + loc))
            with open(out, "w", encoding="utf-8") as fh:
                fh.write(render(doc, loc, table[loc]))
            print("wrote %s" % out)
    # index page: language picker + auto redirect
    items = []
    for code in LOCALES:
        fname = "%s%s.html" % ("privacy-policy", "" if code == "en" else "-" + code)
        items.append('<li><a href="%s">%s</a> — <a href="support%s.html">Support</a> · <a href="terms%s.html">Terms</a></li>'
                     % (fname, LOCALES[code][2], "" if code == "en" else "-" + code, "" if code == "en" else "-" + code))
    html = INDEX % {
        "css": CSS,
        "site": SITE,
        "pub": PUB,
        "appstore": APP_STORE,
        "list": "\n".join(items),
        "supported": json.dumps(list(LOCALES.keys()), ensure_ascii=False),
    }
    with open(os.path.join(base, "index.html"), "w", encoding="utf-8") as fh:
        fh.write(html)
    print("wrote %s" % os.path.join(base, "index.html"))


if __name__ == "__main__":
    build(sys.argv[1] if len(sys.argv) > 1 else "dualview")
