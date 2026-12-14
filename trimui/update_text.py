"""App update messages in the same language order as i18n.LANGUAGES."""

TEXT = {
    "upd_title": ("앱 업데이트", "App update", "应用更新", "アプリの更新", "Actualizar la aplicación"),
    "upd_check": (
        "업데이트 확인", "Check for updates", "检查更新", "更新を確認", "Buscar actualizaciones",
    ),
    "upd_auto": (
        "앱을 시작할 때 자동으로 업데이트 확인",
        "Automatically check for updates on startup",
        "启动应用时自动检查更新",
        "起動時に更新を自動で確認する",
        "Buscar actualizaciones al iniciar la aplicación",
    ),
    "upd_checking": (
        "업데이트를 확인하고 있습니다…", "Checking for updates…", "正在检查更新…",
        "更新を確認しています…", "Buscando actualizaciones…",
    ),
    "upd_available": (
        "새 버전이 있습니다 (v{version}).",
        "Update available (v{version}).",
        "新版本 v{version} 已发布。",
        "新しいバージョン v{version} を利用できます。",
        "Ya está disponible la versión v{version}.",
    ),
    "upd_current": (
        "설치된 버전", "Installed version", "已安装版本", "現在のバージョン", "Versión instalada",
    ),
    "upd_latest": (
        "최신 버전을 사용 중입니다.", "You’re up to date.", "已是最新版本。",
        "最新バージョンを使用しています。", "Ya tienes la última versión.",
    ),
    "upd_install": (
        "업데이트 후 앱 재시작", "Update and restart", "更新并重启应用",
        "更新してアプリを再起動", "Actualizar y reiniciar la aplicación",
    ),
    "upd_later": ("나중에", "Later", "稍后", "後で", "Más tarde"),
    "upd_release": ("GitHub에서 보기", "View on GitHub", "在 GitHub 上查看", "GitHub で見る", "Ver en GitHub"),
    "upd_note": (
        "GitHub Releases에서 앱 버전만 확인합니다. 게임과 저장 데이터는 전송하지 않습니다. 설치 시점은 직접 선택할 수 있습니다.",
        "The app only checks GitHub Releases for a newer version. No games or save data are sent. You choose when to install.",
        "应用仅在 GitHub Releases 上检查版本，不会上传游戏或存档。你可以自行选择安装时间。",
        "GitHub Releases でアプリのバージョンだけを確認します。ゲームやセーブデータは送信しません。インストールのタイミングは自分で選べます。",
        "La aplicación solo consulta la versión en GitHub Releases. No envía juegos ni partidas guardadas. Tú decides cuándo instalar la actualización.",
    ),
    "upd_downloading": (
        "업데이트를 다운로드하고 있습니다…", "Downloading update…", "正在下载更新…",
        "更新をダウンロードしています…", "Descargando la actualización…",
    ),
    "upd_verifying": (
        "업데이트 파일을 검증하고 있습니다…", "Verifying update…", "正在校验更新文件…",
        "更新ファイルを検証しています…", "Verificando la actualización…",
    ),
    "upd_installing": (
        "앱을 다시 시작하고 있습니다…", "Restarting the app…", "正在重启应用…",
        "アプリを再起動しています…", "Reiniciando la aplicación…",
    ),
    "upd_network": (
        "업데이트를 확인하거나 다운로드할 수 없습니다. 인터넷 연결을 확인하고 잠시 후 다시 시도하세요.",
        "Couldn’t check for updates or download the file. Check your internet connection and try again later.",
        "无法检查或下载更新。请检查网络连接，稍后再试。",
        "更新の確認またはダウンロードができませんでした。インターネット接続を確認し、しばらくしてからもう一度お試しください。",
        "No se pudo buscar o descargar la actualización. Comprueba la conexión a Internet y vuelve a intentarlo más tarde.",
    ),
    "upd_invalid": (
        "배포 정보나 파일의 SHA-256 해시가 일치하지 않아 업데이트를 중단했습니다.",
        "The release details or SHA-256 hash didn’t match. The update was stopped.",
        "发布信息或文件的 SHA-256 哈希值不匹配，已停止更新。",
        "リリース情報またはファイルの SHA-256 ハッシュが一致しないため、更新を中止しました。",
        "Se ha detenido la actualización porque los datos de la versión o el hash SHA-256 no coinciden.",
    ),
    "upd_disk": (
        "앱 파일을 저장하거나 교체할 수 없습니다. 디스크 여유 공간과 폴더 쓰기 권한을 확인하세요.",
        "Couldn’t save or replace the app file. Check your free disk space and folder permissions.",
        "无法保存或替换应用文件。请检查剩余磁盘空间和文件夹写入权限。",
        "アプリのファイルを保存または置換できませんでした。ディスクの空き容量とフォルダーの書き込み権限を確認してください。",
        "No se pudo guardar o sustituir el archivo de la aplicación. Comprueba el espacio libre y los permisos de la carpeta.",
    ),
    "upd_source": (
        "소스 코드로 실행 중입니다. GitHub에서 최신 소스 코드를 받아 업데이트하세요.",
        "You’re running from source. Get the latest code from GitHub to update.",
        "当前从源码运行。请从 GitHub 获取最新源码进行更新。",
        "ソースコードから実行中です。GitHub から最新のコードを取得して更新してください。",
        "Estás ejecutando la aplicación desde el código fuente. Descarga el código más reciente de GitHub para actualizarla.",
    ),
    "upd_mac": (
        "macOS 앱은 업데이트를 자동으로 설치하지 않습니다. GitHub에서 새 DMG를 받아 응용 프로그램 폴더의 앱을 교체하세요.",
        "The macOS app doesn’t install updates itself. Download the new DMG from GitHub and replace the app in Applications.",
        "macOS 版不会自动安装更新。请从 GitHub 下载新的 DMG，并替换“应用程序”文件夹中的应用。",
        "macOS 版は更新を自動でインストールしません。GitHub から新しい DMG をダウンロードし、「アプリケーション」フォルダのアプリを置き換えてください。",
        "La versión para macOS no instala las actualizaciones por sí sola. Descarga el nuevo DMG de GitHub y reemplaza la aplicación en Aplicaciones.",
    ),
    "upd_busy": (
        "게임 파일 전송이 끝날 때까지 기다려 주세요.",
        "Wait for the game file transfer to finish.",
        "请等待游戏文件传输完成。",
        "ゲームファイルの転送が終わるまでお待ちください。",
        "Espera a que termine la transferencia de los archivos del juego.",
    ),
    "upd_manual": (
        "직접 다운로드", "Download manually", "手动下载", "手動でダウンロード", "Descargar manualmente",
    ),
    "upd_success": (
        "v{version} 업데이트를 완료했습니다.", "Updated to v{version}.", "已更新至 v{version}。",
        "v{version} に更新しました。", "Se ha actualizado a la versión v{version}.",
    ),
    "upd_failed": (
        "자동 업데이트에 실패했습니다. 이전 버전을 다시 실행하거나 GitHub에서 최신 버전을 받으세요.",
        "The automatic update failed. Reopen the previous version or download the latest from GitHub.",
        "自动更新失败。请重新打开旧版本，或从 GitHub 下载最新版本。",
        "自動更新に失敗しました。以前のバージョンを起動し直すか、GitHub から最新版をダウンロードしてください。",
        "La actualización automática ha fallado. Vuelve a abrir la versión anterior o descarga la última desde GitHub.",
    ),
    "upd_ready": (
        "파일의 SHA-256 해시를 확인한 뒤 앱을 다시 시작합니다. 설정과 백업은 그대로 유지됩니다.",
        "The app checks the file’s SHA-256 hash before restarting. Your settings and backups are kept.",
        "应用会在重启前校验文件的 SHA-256 哈希值。设置和备份都会保留。",
        "ファイルの SHA-256 ハッシュを確認してからアプリを再起動します。設定とバックアップは保持されます。",
        "La aplicación verifica el hash SHA-256 del archivo antes de reiniciarse. Se conservan tus ajustes y copias de seguridad.",
    ),
    "upd_idle": (
        "‘업데이트 확인’을 눌러 새 버전이 있는지 확인하세요.",
        "Select Check for updates to look for a new version.",
        "点击“检查更新”查看是否有新版本。",
        "「更新を確認」を押すと、新しいバージョンがあるか確認できます。",
        "Pulsa «Buscar actualizaciones» para ver si hay una versión nueva.",
    ),
    "upd_sidebar": ("업데이트", "Updates", "更新", "更新", "Actualizar"),
}
