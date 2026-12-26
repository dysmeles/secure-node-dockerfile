#!/usr/bin/env python3
"""Generate docs/lang/README.<code>.md from one template so every language says the same thing."""
import os

BAR = ("[🇬🇧 English](../../README.md) · [🇨🇳 中文](README.zh.md) · [🇪🇸 Español](README.es.md) · "
       "[🇮🇳 हिन्दी](README.hi.md) · [🇧🇷 Português](README.pt.md) · [🇷🇺 Русский](README.ru.md) · "
       "[🇯🇵 日本語](README.ja.md) · [🇫🇷 Français](README.fr.md) · [🇩🇪 Deutsch](README.de.md) · "
       "[🇰🇷 한국어](README.ko.md)")

T = {
"fr": dict(title="Dockerfile multi-stage sécurisé pour Node.js",
 tag="**Essayez d'abord, installez ensuite.** Un clic, rien à installer : GitHub construit trois images et affiche les vrais chiffres.",
 s1="1. Tester (3 minutes, sans installation)",
 steps=["Ouvrez l'onglet **Actions** de ce dépôt.", "Choisissez **launchtest** dans la liste de gauche.", "Cliquez sur **Run workflow**, ouvrez l'exécution terminée et lisez le **Summary**."],
 cmt="Le bouton demande un accès en écriture au dépôt. Sans cet accès, ouvrez la dernière exécution (le test tourne aussi chaque lundi) ou forkez le dépôt. Le propriétaire, les membres et les collaborateurs peuvent aussi commenter `/launchtest` sur une issue.",
 res="Résultat (exécution réelle du 26 déc. 2026)",
 h=["Image","Téléchargement","Décompressée","Tourne en tant que","npm dedans","apk dedans","CVE critiques / élevées"], r1="Mono-étage classique, `node:26`", r2="Mono-étage, `node:26-alpine`", r3="**Ce dépôt**",
 root="root (UID 0)", unpriv="utilisateur non privilégié (UID 1001)", yes="oui", no="non",
 b1="**Poids :** 1 176 Mo de moins (87 %) une fois décompressée, par rapport à l'image classique. Face à l'Alpine mono-étage, le gain est de 22 Mo, grâce au retrait de npm : c'est surtout Alpine qui allège l'image.",
 b2="**Sécurité :** le processus n'est pas root et ne peut pas réécrire son propre code, npm et yarn sont retirés, les scripts d'installation sont désactivés et `tini` gère les signaux. `apk`, le gestionnaire de paquets d'Alpine, reste présent.",
 b3="Chaque exécution mesure à nouveau ; vos chiffres peuvent différer légèrement.",
 s2="2. Installer et utiliser", need="Docker est nécessaire.",
 app="L'application d'exemple répond sur `http://localhost:3000/health`. Pour votre propre application, remplacez `src/server.js` et le script `build` de `package.json`.",
 s3="3. Contenu", st=[("deps","Installe uniquement les dépendances de production, scripts désactivés"),("build","Installe les dépendances de développement et construit dans `dist/`"),("rootfs","Prépare le système : ajoute `tini`, retire npm et yarn"),("runtime","Repart de zéro, copie le résultat, tourne sous l'utilisateur `nodejs`")],
 hs=["Étape","Rôle"],
 s4="4. Limites", l=["L'application d'exemple est volontairement minuscule ; une vraie application pèse plus.","Les scripts d'installation sont désactivés : les modules natifs qui en ont besoin (`bcrypt` par exemple) peuvent ne pas fonctionner sans adaptation.","Cela réduit le risque mais ne garantit pas la sécurité : analysez votre image finale et mettez à jour les images de base.","Failles de sécurité : voir [SECURITY.md](../../SECURITY.md)."],
 lic="Licence", lictext="[MIT](../../LICENSE) : vous pouvez utiliser, modifier et distribuer ce projet, y compris à des fins commerciales, en conservant la mention de copyright et le texte de la licence.",
 gh="Version anglaise : seule la [version anglaise](../../README.md) fait foi."),
"es": dict(title="Dockerfile multi-stage seguro para Node.js",
 tag="**Pruébalo primero, instálalo después.** Un clic, nada que instalar: GitHub construye tres imágenes y muestra los números reales.",
 s1="1. Probar (3 minutos, sin instalar)",
 steps=["Abre la pestaña **Actions** de este repositorio.", "Elige **launchtest** en la lista de la izquierda.", "Pulsa **Run workflow**, abre la ejecución terminada y lee el **Summary**."],
 cmt="El botón requiere permiso de escritura en el repositorio. Sin él, abre la última ejecución (la prueba también se ejecuta cada lunes) o haz un fork. El propietario, los miembros y los colaboradores también pueden comentar `/launchtest` en una issue.",
 res="Resultado (ejecución real del 26 dic. 2026)",
 h=["Imagen","Descarga","Descomprimida","Se ejecuta como","npm dentro","apk dentro","CVE críticas / altas"], r1="Una sola etapa clásica, `node:26`", r2="Una sola etapa, `node:26-alpine`", r3="**Este repositorio**",
 root="root (UID 0)", unpriv="usuario sin privilegios (UID 1001)", yes="sí", no="no",
 b1="**Peso:** 1176 MB menos (87 %) una vez descomprimida, frente a la imagen clásica. Frente a Alpine de una etapa la ganancia es de 22 MB, gracias a quitar npm: es sobre todo Alpine lo que reduce la imagen.",
 b2="**Seguridad:** el proceso no es root y no puede reescribir su propio código, se eliminan npm y yarn, los scripts de instalación están desactivados y `tini` gestiona las señales. `apk`, el gestor de paquetes de Alpine, sigue presente.",
 b3="Cada ejecución mide de nuevo; tus cifras pueden variar ligeramente.",
 s2="2. Instalar y usar", need="Necesitas Docker.",
 app="La app de ejemplo responde en `http://localhost:3000/health`. Para tu propia app, sustituye `src/server.js` y el script `build` de `package.json`.",
 s3="3. Contenido", st=[("deps","Instala solo dependencias de producción, con scripts desactivados"),("build","Instala dependencias de desarrollo y compila en `dist/`"),("rootfs","Prepara el sistema: añade `tini`, elimina npm y yarn"),("runtime","Parte de cero, copia el resultado, se ejecuta como el usuario `nodejs`")],
 hs=["Etapa","Función"],
 s4="4. Límites", l=["La app de ejemplo es minúscula a propósito; una app real pesa más.","Los scripts de instalación están desactivados: los módulos nativos que los necesitan (por ejemplo `bcrypt`) pueden no funcionar sin cambios.","Reduce el riesgo pero no garantiza la seguridad: analiza tu imagen final y mantén actualizadas las imágenes base.","Problemas de seguridad: consulta [SECURITY.md](../../SECURITY.md)."],
 lic="Licencia", lictext="[MIT](../../LICENSE): puedes usar, modificar y distribuir este proyecto, también con fines comerciales, si conservas el aviso de copyright y el texto de la licencia.",
 gh="Solo la [versión en inglés](../../README.md) es la de referencia."),
"pt": dict(title="Dockerfile multi-stage seguro para Node.js",
 tag="**Teste primeiro, instale depois.** Um clique, nada para instalar: o GitHub constrói três imagens e mostra os números reais.",
 s1="1. Testar (3 minutos, sem instalar)",
 steps=["Abra a aba **Actions** deste repositório.", "Escolha **launchtest** na lista à esquerda.", "Clique em **Run workflow**, abra a execução concluída e leia o **Summary**."],
 cmt="O botão exige acesso de escrita ao repositório. Sem esse acesso, abra a última execução (o teste também roda toda segunda-feira) ou faça um fork. O proprietário, os membros e os colaboradores também podem comentar `/launchtest` em uma issue.",
 res="Resultado (execução real de 26 dez. 2026)",
 h=["Imagem","Download","Descompactada","Executa como","npm dentro","apk dentro","CVEs críticas / altas"], r1="Estágio único clássico, `node:26`", r2="Estágio único, `node:26-alpine`", r3="**Este repositório**",
 root="root (UID 0)", unpriv="usuário sem privilégios (UID 1001)", yes="sim", no="não",
 b1="**Peso:** 1176 MB a menos (87%) depois de descompactada, em relação à imagem clássica. Contra o Alpine de estágio único o ganho é de 22 MB, graças à remoção do npm: é principalmente o Alpine que reduz a imagem.",
 b2="**Segurança:** o processo não é root e não pode reescrever o próprio código, npm e yarn são removidos, os scripts de instalação ficam desativados e o `tini` trata os sinais. O `apk`, gerenciador de pacotes do Alpine, continua presente.",
 b3="Cada execução mede novamente; seus números podem variar um pouco.",
 s2="2. Instalar e usar", need="Você precisa do Docker.",
 app="O app de exemplo responde em `http://localhost:3000/health`. Para o seu app, substitua `src/server.js` e o script `build` do `package.json`.",
 s3="3. Conteúdo", st=[("deps","Instala só as dependências de produção, com scripts desativados"),("build","Instala dependências de desenvolvimento e compila em `dist/`"),("rootfs","Prepara o sistema: adiciona `tini`, remove npm e yarn"),("runtime","Começa do zero, copia o resultado, executa como o usuário `nodejs`")],
 hs=["Estágio","Função"],
 s4="4. Limites", l=["O app de exemplo é minúsculo de propósito; um app real pesa mais.","Os scripts de instalação ficam desativados: módulos nativos que precisam deles (por exemplo `bcrypt`) podem não funcionar sem ajustes.","Isso reduz o risco, mas não garante segurança: analise sua imagem final e mantenha as imagens base atualizadas.","Problemas de segurança: veja [SECURITY.md](../../SECURITY.md)."],
 lic="Licença", lictext="[MIT](../../LICENSE): você pode usar, modificar e distribuir este projeto, inclusive para fins comerciais, mantendo o aviso de copyright e o texto da licença.",
 gh="Apenas a [versão em inglês](../../README.md) é a de referência."),
"de": dict(title="Sicheres Multi-Stage-Dockerfile für Node.js",
 tag="**Erst testen, dann installieren.** Ein Klick, nichts zu installieren: GitHub baut drei Images und zeigt die echten Zahlen.",
 s1="1. Testen (3 Minuten, ohne Installation)",
 steps=["Öffne den Tab **Actions** dieses Repositorys.", "Wähle links **launchtest**.", "Klicke **Run workflow**, öffne den fertigen Lauf und lies die **Summary**."],
 cmt="Der Button erfordert Schreibzugriff auf das Repository. Ohne diesen Zugriff öffne den letzten Lauf (der Test läuft auch jeden Montag) oder forke das Repository. Eigentümer, Mitglieder und Mitwirkende können auch `/launchtest` in einem Issue kommentieren.",
 res="Ergebnis (echter Lauf vom 26. Dez. 2026)",
 h=["Image","Download","Entpackt","Läuft als","npm enthalten","apk enthalten","CVEs kritisch / hoch"], r1="Klassisch einstufig, `node:26`", r2="Einstufig, `node:26-alpine`", r3="**Dieses Repository**",
 root="root (UID 0)", unpriv="unprivilegierter Benutzer (UID 1001)", yes="ja", no="nein",
 b1="**Gewicht:** entpackt 1176 MB weniger (87 %) als das klassische Image. Gegenüber einstufigem Alpine beträgt der Gewinn 22 MB, weil npm entfernt wird: Vor allem Alpine macht das Image klein.",
 b2="**Sicherheit:** Der Prozess läuft nicht als root und kann seinen eigenen Code nicht überschreiben, npm und yarn sind entfernt, Installationsskripte sind deaktiviert und `tini` verarbeitet Signale. `apk`, der Paketmanager von Alpine, bleibt vorhanden.",
 b3="Jeder Lauf misst neu; deine Zahlen können leicht abweichen.",
 s2="2. Installieren und nutzen", need="Du brauchst Docker.",
 app="Die Beispiel-App antwortet unter `http://localhost:3000/health`. Für deine eigene App ersetze `src/server.js` und das `build`-Skript in `package.json`.",
 s3="3. Inhalt", st=[("deps","Installiert nur Produktions-Abhängigkeiten, Skripte deaktiviert"),("build","Installiert Entwicklungs-Abhängigkeiten und baut nach `dist/`"),("rootfs","Bereitet das System vor: fügt `tini` hinzu, entfernt npm und yarn"),("runtime","Beginnt bei null, kopiert das Ergebnis, läuft als Benutzer `nodejs`")],
 hs=["Stufe","Aufgabe"],
 s4="4. Grenzen", l=["Die Beispiel-App ist absichtlich winzig; echte Apps sind größer.","Installationsskripte sind deaktiviert: Native Module, die sie brauchen (zum Beispiel `bcrypt`), funktionieren ohne Anpassung möglicherweise nicht.","Das senkt das Risiko, garantiert aber keine Sicherheit: Scanne dein finales Image und halte Basis-Images aktuell.","Sicherheitslücken: siehe [SECURITY.md](../../SECURITY.md)."],
 lic="Lizenz", lictext="[MIT](../../LICENSE): Du darfst dieses Projekt nutzen, ändern und weitergeben, auch kommerziell, solange der Copyright-Hinweis und der Lizenztext erhalten bleiben.",
 gh="Maßgeblich ist nur die [englische Version](../../README.md)."),
"zh": dict(title="面向 Node.js 的安全多阶段 Dockerfile",
 tag="**先试用，再安装。** 只需点一下，无需安装任何东西：GitHub 会构建三个镜像并显示真实数据。",
 s1="1. 试用（3 分钟，无需安装）",
 steps=["打开本仓库的 **Actions** 标签页。", "在左侧列表中选择 **launchtest**。", "点击 **Run workflow**，打开运行完成的记录并查看 **Summary**。"],
 cmt="该按钮需要仓库的写入权限。没有权限时，请打开最近一次运行（测试每周一也会自动运行），或 fork 本仓库。仓库所有者、成员和协作者也可以在 issue 下评论 `/launchtest`。",
 res="结果（2026 年 12 月 26 日的真实运行）",
 h=["镜像","下载大小","解压后大小","运行身份","内含 npm","内含 apk","CVE（严重 / 高危）"], r1="经典单阶段，`node:26`", r2="单阶段，`node:26-alpine`", r3="**本仓库**",
 root="root（UID 0）", unpriv="非特权用户（UID 1001）", yes="是", no="否",
 b1="**体积：** 解压后比经典镜像少 1176 MB（87%）。相比单阶段 Alpine 少 22 MB，这来自移除 npm：真正缩小镜像的主要是 Alpine。",
 b2="**安全：** 进程不以 root 运行，也无法改写自身代码；已移除 npm 和 yarn，已禁用安装脚本，并由 `tini` 处理信号。Alpine 的包管理器 `apk` 仍然保留。",
 b3="每次运行都会重新测量；你的数字可能略有不同。",
 s2="2. 安装与使用", need="需要安装 Docker。",
 app="示例应用在 `http://localhost:3000/health` 响应。要用于你自己的应用，请替换 `src/server.js` 和 `package.json` 中的 `build` 脚本。",
 s3="3. 内容", st=[("deps","只安装生产依赖，禁用脚本"),("build","安装开发依赖并构建到 `dist/`"),("rootfs","准备系统：添加 `tini`，移除 npm 和 yarn"),("runtime","从空镜像开始，复制构建结果，以用户 `nodejs` 运行")],
 hs=["阶段","作用"],
 s4="4. 局限", l=["示例应用刻意做得很小；真实应用会更大。","安装脚本已禁用：依赖安装脚本的原生模块（例如 `bcrypt`）可能需要调整才能工作。","这能降低风险，但不能保证安全：请扫描最终镜像并及时更新基础镜像。","安全问题：见 [SECURITY.md](../../SECURITY.md)。"],
 lic="许可证", lictext="[MIT](../../LICENSE)：你可以使用、修改和分发本项目，包括商业用途，但须保留版权声明和许可证文本。",
 gh="仅[英文版](../../README.md)具有权威性。"),
"ja": dict(title="Node.js 向けの安全なマルチステージ Dockerfile",
 tag="**まず試して、あとでインストール。** ワンクリック、インストール不要。GitHub が 3 つのイメージをビルドして実測値を表示します。",
 s1="1. 試す（3 分、インストール不要）",
 steps=["このリポジトリの **Actions** タブを開きます。", "左の一覧から **launchtest** を選びます。", "**Run workflow** をクリックし、完了した実行を開いて **Summary** を読みます。"],
 cmt="このボタンにはリポジトリへの書き込み権限が必要です。権限がない場合は、最新の実行を開くか（テストは毎週月曜日にも実行されます）、リポジトリをフォークしてください。オーナー、メンバー、コラボレーターは issue に `/launchtest` とコメントしても実行できます。",
 res="結果（2026 年 12 月 26 日の実際の実行）",
 h=["イメージ","ダウンロード","展開後","実行ユーザー","npm 同梱","apk 同梱","CVE（緊急 / 高）"], r1="従来の単一ステージ、`node:26`", r2="単一ステージ、`node:26-alpine`", r3="**このリポジトリ**",
 root="root（UID 0）", unpriv="非特権ユーザー（UID 1001）", yes="あり", no="なし",
 b1="**サイズ：** 展開後のサイズは従来のイメージより 1176 MB 小さくなります（87%）。単一ステージの Alpine との差は 22 MB で、npm の削除によるものです。小さくしているのは主に Alpine です。",
 b2="**セキュリティ：** プロセスは root で動かず、自身のコードを書き換えられません。npm と yarn は削除、インストールスクリプトは無効、シグナルは `tini` が処理します。Alpine のパッケージマネージャー `apk` は残っています。",
 b3="実行のたびに再計測します。数値は多少異なる場合があります。",
 s2="2. インストールと使い方", need="Docker が必要です。",
 app="サンプルアプリは `http://localhost:3000/health` で応答します。自分のアプリに使うには `src/server.js` と `package.json` の `build` スクリプトを置き換えてください。",
 s3="3. 内容", st=[("deps","本番依存関係のみをインストール（スクリプト無効）"),("build","開発依存関係をインストールして `dist/` にビルド"),("rootfs","システムを準備：`tini` を追加し、npm と yarn を削除"),("runtime","空の状態から始めて成果物をコピーし、ユーザー `nodejs` で実行")],
 hs=["ステージ","役割"],
 s4="4. 制限", l=["サンプルアプリは意図的に極小です。実際のアプリはもっと大きくなります。","インストールスクリプトは無効です。それを必要とするネイティブモジュール（`bcrypt` など）は、調整しないと動かない場合があります。","リスクを下げますが、安全を保証するものではありません。最終イメージをスキャンし、ベースイメージを最新に保ってください。","セキュリティ上の問題：[SECURITY.md](../../SECURITY.md) を参照。"],
 lic="ライセンス", lictext="[MIT](../../LICENSE)：著作権表示とライセンス文を残せば、商用も含めて自由に使用、変更、配布できます。",
 gh="正本は[英語版](../../README.md)のみです。"),
"ru": dict(title="Безопасный многоэтапный Dockerfile для Node.js",
 tag="**Сначала проверьте, потом устанавливайте.** Один клик, ничего устанавливать не нужно: GitHub соберёт три образа и покажет реальные цифры.",
 s1="1. Проверка (3 минуты, без установки)",
 steps=["Откройте вкладку **Actions** этого репозитория.", "Выберите **launchtest** в списке слева.", "Нажмите **Run workflow**, откройте завершённый запуск и прочитайте **Summary**."],
 cmt="Для кнопки нужен доступ на запись в репозиторий. Без него откройте последний запуск (тест также выполняется каждый понедельник) или сделайте форк. Владелец, участники и соавторы могут также написать `/launchtest` в комментарии к issue.",
 res="Результат (реальный запуск 26 дек. 2026)",
 h=["Образ","Загрузка","В распакованном виде","Запускается от","npm внутри","apk внутри","CVE: критические / высокие"], r1="Классический одноэтапный, `node:26`", r2="Одноэтапный, `node:26-alpine`", r3="**Этот репозиторий**",
 root="root (UID 0)", unpriv="непривилегированного пользователя (UID 1001)", yes="да", no="нет",
 b1="**Размер:** в распакованном виде на 1176 МБ меньше (87 %), чем классический образ. По сравнению с одноэтапным Alpine выигрыш 22 МБ за счёт удаления npm: образ уменьшает в основном Alpine.",
 b2="**Безопасность:** процесс не работает от root и не может переписать собственный код, npm и yarn удалены, скрипты установки отключены, сигналы обрабатывает `tini`. `apk`, менеджер пакетов Alpine, остаётся в образе.",
 b3="Каждый запуск измеряет заново; ваши цифры могут немного отличаться.",
 s2="2. Установка и использование", need="Нужен Docker.",
 app="Пример приложения отвечает по адресу `http://localhost:3000/health`. Для своего приложения замените `src/server.js` и скрипт `build` в `package.json`.",
 s3="3. Состав", st=[("deps","Устанавливает только production-зависимости, скрипты отключены"),("build","Устанавливает dev-зависимости и собирает в `dist/`"),("rootfs","Готовит систему: добавляет `tini`, удаляет npm и yarn"),("runtime","Начинает с нуля, копирует результат, работает от пользователя `nodejs`")],
 hs=["Этап","Роль"],
 s4="4. Ограничения", l=["Пример приложения намеренно крошечный; реальные приложения весят больше.","Скрипты установки отключены: нативные модули, которым они нужны (например, `bcrypt`), могут не работать без доработки.","Это снижает риск, но не гарантирует безопасность: сканируйте итоговый образ и обновляйте базовые образы.","Уязвимости: см. [SECURITY.md](../../SECURITY.md)."],
 lic="Лицензия", lictext="[MIT](../../LICENSE): проект можно использовать, изменять и распространять, в том числе в коммерческих целях, сохраняя уведомление об авторских правах и текст лицензии.",
 gh="Авторитетна только [английская версия](../../README.md)."),
"hi": dict(title="Node.js के लिए सुरक्षित मल्टी-स्टेज Dockerfile",
 tag="**पहले आज़माएँ, फिर इंस्टॉल करें।** एक क्लिक, कुछ इंस्टॉल नहीं करना: GitHub तीन इमेज बनाकर असली आँकड़े दिखाता है।",
 s1="1. आज़माएँ (3 मिनट, बिना इंस्टॉल)",
 steps=["इस रिपॉज़िटरी का **Actions** टैब खोलें।", "बाईं सूची में **launchtest** चुनें।", "**Run workflow** दबाएँ, पूरा हुआ रन खोलें और **Summary** पढ़ें।"],
 cmt="इस बटन के लिए रिपॉज़िटरी में लिखने की अनुमति चाहिए। अनुमति न हो तो सबसे हाल का रन खोलें (टेस्ट हर सोमवार को भी चलता है) या रिपॉज़िटरी फ़ोर्क करें। मालिक, सदस्य और सहयोगी किसी issue में `/launchtest` कमेंट भी कर सकते हैं।",
 res="परिणाम (26 दिसं. 2026 का असली रन)",
 h=["इमेज","डाउनलोड","अनपैक होने पर","किस यूज़र से चलता है","npm अंदर","apk अंदर","CVE (गंभीर / उच्च)"], r1="क्लासिक सिंगल-स्टेज, `node:26`", r2="सिंगल-स्टेज, `node:26-alpine`", r3="**यह रिपॉज़िटरी**",
 root="root (UID 0)", unpriv="बिना विशेषाधिकार वाला यूज़र (UID 1001)", yes="हाँ", no="नहीं",
 b1="**आकार:** अनपैक होने पर क्लासिक इमेज से 1176 MB कम (87%)। सिंगल-स्टेज Alpine की तुलना में 22 MB की बचत है, जो npm हटाने से मिलती है: इमेज को मुख्य रूप से Alpine छोटा करता है।",
 b2="**सुरक्षा:** प्रोसेस root से नहीं चलता और अपना कोड नहीं बदल सकता, npm और yarn हटा दिए गए हैं, इंस्टॉल स्क्रिप्ट बंद हैं और सिग्नल `tini` संभालता है। Alpine का पैकेज मैनेजर `apk` मौजूद रहता है।",
 b3="हर रन दोबारा मापता है; आपके आँकड़े थोड़े अलग हो सकते हैं।",
 s2="2. इंस्टॉल और उपयोग", need="Docker ज़रूरी है।",
 app="उदाहरण ऐप `http://localhost:3000/health` पर जवाब देता है। अपने ऐप के लिए `src/server.js` और `package.json` का `build` स्क्रिप्ट बदलें।",
 s3="3. अंदर क्या है", st=[("deps","सिर्फ़ प्रोडक्शन डिपेंडेंसी इंस्टॉल करता है, स्क्रिप्ट बंद"),("build","डेव डिपेंडेंसी इंस्टॉल करके `dist/` में बिल्ड करता है"),("rootfs","सिस्टम तैयार करता है: `tini` जोड़ता है, npm और yarn हटाता है"),("runtime","शून्य से शुरू करता है, नतीजा कॉपी करता है, यूज़र `nodejs` से चलता है")],
 hs=["स्टेज","काम"],
 s4="4. सीमाएँ", l=["उदाहरण ऐप जानबूझकर बहुत छोटा है; असली ऐप भारी होते हैं।","इंस्टॉल स्क्रिप्ट बंद हैं: जिन नेटिव मॉड्यूल को इनकी ज़रूरत है (जैसे `bcrypt`), वे बिना बदलाव के शायद न चलें।","इससे जोखिम घटता है, सुरक्षा की गारंटी नहीं मिलती: अपनी अंतिम इमेज स्कैन करें और बेस इमेज अपडेट रखें।","सुरक्षा समस्याएँ: [SECURITY.md](../../SECURITY.md) देखें।"],
 lic="लाइसेंस", lictext="[MIT](../../LICENSE): कॉपीराइट सूचना और लाइसेंस का पाठ बनाए रखते हुए आप इस प्रोजेक्ट का उपयोग, बदलाव और वितरण कर सकते हैं, व्यावसायिक रूप से भी।",
 gh="केवल [अंग्रेज़ी संस्करण](../../README.md) ही प्रामाणिक है।"),
"ko": dict(title="Node.js용 안전한 멀티 스테이지 Dockerfile",
 tag="**먼저 써 보고, 나중에 설치하세요.** 클릭 한 번, 설치할 것 없음: GitHub가 이미지 세 개를 빌드해 실제 수치를 보여 줍니다.",
 s1="1. 테스트 (3분, 설치 불필요)",
 steps=["이 저장소의 **Actions** 탭을 엽니다.", "왼쪽 목록에서 **launchtest**를 선택합니다.", "**Run workflow**를 누르고, 끝난 실행을 열어 **Summary**를 확인합니다."],
 cmt="이 버튼을 쓰려면 저장소 쓰기 권한이 필요합니다. 권한이 없으면 최근 실행을 열거나(테스트는 매주 월요일에도 실행됩니다) 저장소를 포크하세요. 소유자, 멤버, 협업자는 이슈에 `/launchtest`라고 댓글을 달아도 됩니다.",
 res="결과 (2026년 12월 26일 실제 실행)",
 h=["이미지","다운로드","압축 해제 후","실행 사용자","npm 포함","apk 포함","CVE (심각 / 높음)"], r1="기존 단일 스테이지, `node:26`", r2="단일 스테이지, `node:26-alpine`", r3="**이 저장소**",
 root="root (UID 0)", unpriv="권한 없는 사용자 (UID 1001)", yes="있음", no="없음",
 b1="**용량:** 압축 해제 후 기준으로 기존 이미지보다 1176MB 작습니다(87%). 단일 스테이지 Alpine과의 차이는 22MB이며 npm을 제거한 덕분입니다. 이미지를 작게 만드는 것은 주로 Alpine입니다.",
 b2="**보안:** 프로세스가 root로 실행되지 않고 자신의 코드를 고쳐 쓸 수 없으며, npm과 yarn을 제거했고, 설치 스크립트를 끄고, 시그널은 `tini`가 처리합니다. Alpine의 패키지 매니저 `apk`는 남아 있습니다.",
 b3="실행할 때마다 다시 측정하므로 수치가 조금 다를 수 있습니다.",
 s2="2. 설치와 사용", need="Docker가 필요합니다.",
 app="예제 앱은 `http://localhost:3000/health`에서 응답합니다. 자신의 앱에 쓰려면 `src/server.js`와 `package.json`의 `build` 스크립트를 바꾸세요.",
 s3="3. 구성", st=[("deps","프로덕션 의존성만 설치, 스크립트 비활성화"),("build","개발 의존성을 설치하고 `dist/`로 빌드"),("rootfs","시스템 준비: `tini` 추가, npm과 yarn 제거"),("runtime","빈 이미지에서 시작해 결과물을 복사하고 `nodejs` 사용자로 실행")],
 hs=["단계","역할"],
 s4="4. 한계", l=["예제 앱은 일부러 아주 작게 만들었습니다. 실제 앱은 더 큽니다.","설치 스크립트가 꺼져 있어, 이를 필요로 하는 네이티브 모듈(예: `bcrypt`)은 조정 없이는 동작하지 않을 수 있습니다.","위험을 줄여 줄 뿐 보안을 보장하지는 않습니다. 최종 이미지를 스캔하고 베이스 이미지를 최신으로 유지하세요.","보안 문제: [SECURITY.md](../../SECURITY.md)를 보세요."],
 lic="라이선스", lictext="[MIT](../../LICENSE): 저작권 표시와 라이선스 문구를 유지하면 상업적 용도를 포함해 자유롭게 사용, 수정, 배포할 수 있습니다.",
 gh="[영어 버전](../../README.md)만이 기준입니다."),
}

def render(c):
    st = "\n".join(f"| `{a}` | {b} |" for a, b in c["st"])
    steps = "\n".join(f"{i}. {s}" for i, s in enumerate(c["steps"], 1))
    lim = "\n".join(f"- {x}" for x in c["l"])
    return f"""# {c['title']}

{c['tag']}

{BAR}

> {c['gh']}

## {c['s1']}

{steps}

{c['cmt']}

### {c['res']}

| {' | '.join(c['h'])} |
|---|---:|---:|---:|:---:|:---:|:---:|
| {c['r1']} | 445 MB | 1346 MB | {c['root']} | {c['yes']} | {c['no']} | 14 / 126 |
| {c['r2']} | 63 MB | 192 MB | {c['root']} | {c['yes']} | {c['yes']} | 0 / 26 |
| {c['r3']} | **60 MB** | **170 MB** | **{c['unpriv']}** | **{c['no']}** | {c['yes']} | **0 / 3** |

- {c['b1']}
- {c['b2']}
- {c['b3']}

## {c['s2']}

{c['need']}

```sh
git clone https://github.com/dysmeles/secure-node-dockerfile.git
cd secure-node-dockerfile
docker build -t node-health-app .
docker run --rm -p 3000:3000 node-health-app
```

{c['app']}

## {c['s3']}

| {c['hs'][0]} | {c['hs'][1]} |
|---|---|
{st}

## {c['s4']}

{lim}

## {c['lic']}

{c['lictext']}
"""

os.makedirs("docs/lang", exist_ok=True)
for code, c in T.items():
    open(f"docs/lang/README.{code}.md", "w", encoding="utf-8").write(render(c))
print("generated", len(T), "files")
