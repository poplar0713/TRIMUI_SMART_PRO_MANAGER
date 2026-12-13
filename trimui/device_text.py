"""Device and wireless transfer strings, in LANGUAGES order."""
from .translations import columns

from .i18n import LANGUAGES, translator


def words(lang):
    index = list(LANGUAGES).index(lang)
    common = translator(lang)

    def text(key, **kwargs):
        if key in TEXT:
            return TEXT[key][index].format(**kwargs)
        return common(key, **kwargs)

    return text


TEXT = {
    "device": ("기기 정보", "Device information", "设备信息", "端末情報", "Información de la consola"),
    "storage": ("SD 카드 · 총 {total} 중 {free} 사용 가능", "SD card · {free} free of {total}",
                "SD 卡 · 共 {total}，可用 {free}", "SD カード · {total} 中 {free} 使用可能",
                "Tarjeta SD · {free} libres de {total}"),
    "where_version": (
        "게임기의 설정 → 기기 정보에서 모델명과 펌웨어 버전을 확인하세요. SD 카드만으로는 확인하기 어렵습니다.",
        "Check the model and firmware in Settings → Device information on the handheld. The SD card alone cannot identify them reliably.",
        "请在掌机的设置 → 设备信息中查看型号和固件版本。仅凭 SD 卡无法准确判断。",
        "本体の設定 → 端末情報で型番とファームウェアを確認してください。SD カードだけでは判別できません。",
        "Consulta el modelo y el firmware en Ajustes → Información del dispositivo. La tarjeta SD por sí sola no permite identificarlos con certeza."),
    "model": (
        "TRIMUI SMART PRO (TG5040) 모델이 맞습니다", "I have a TRIMUI SMART PRO (TG5040)",
        "我确认型号为 TRIMUI SMART PRO (TG5040)", "TRIMUI SMART PRO (TG5040) であることを確認しました",
        "Mi consola es una TRIMUI SMART PRO (TG5040)"),
    "installed": ("설치된 버전 (선택)  예) 1.1.1", "Installed version (optional), e.g. 1.1.1",
                  "当前版本（选填），如 1.1.1", "現在のバージョン（任意）例 1.1.1", "Versión instalada (opcional), p. ej. 1.1.1"),
    "check_fw": ("최신 버전 확인", "Check firmware", "检查固件版本", "最新版を確認", "Consultar versión"),
    "notes": ("변경 내역 ↗", "Release notes ↗", "更新日志 ↗", "変更履歴 ↗", "Novedades ↗"),
    "official": ("공식 다운로드 ↗", "Official downloads ↗", "官方下载 ↗", "公式ダウンロード ↗", "Descargas oficiales ↗"),
    "fw_idle": (
        "버전을 입력하면 공식 배포 버전과 비교합니다.", "Enter a version to compare it with the official release.",
        "输入版本号即可与官方最新版本比较。", "バージョンを入力すると公式の最新版と比較できます。",
        "Escribe la versión para compararla con la oficial."),
    "no_flash": (
        "펌웨어는 자동으로 설치하지 않습니다.", "The manager never installs firmware.",
        "管理器不会安装固件。", "このアプリではファームウェアのインストールは行いません。",
        "La aplicación no instala firmware."),
    "new_refresh": (
        "게임을 추가하거나 복원한 뒤에는 게임기에서 해당 기종의 게임 목록만 새로 고칠 수 있습니다.",
        "After adding or restoring games, you can refresh just that platform’s ROM list on the handheld.",
        "添加或恢复游戏后，可在掌机上单独刷新相应平台的游戏列表。",
        "ゲームを追加・復元した後は、本体で該当する機種のゲーム一覧だけを更新できます。",
        "Tras añadir o restaurar juegos, puedes actualizar solo la lista de esa plataforma en la consola."),
    "old_refresh": (
        "게임을 추가하거나 복원한 뒤에는 게임기에서 전체 게임 목록을 새로 고치세요.",
        "After adding or restoring games, refresh the full ROM list on the handheld.",
        "添加或恢复游戏后，请在掌机上刷新整个游戏列表。",
        "ゲームを追加・復元した後は、本体のゲーム一覧全体を更新してください。",
        "Tras añadir o restaurar juegos, actualiza la lista completa en la consola."),
    "bad_version": ("버전을 1.1.1과 같은 형식으로 입력하세요.", "Use a version like 1.1.1.",
                    "请输入类似 1.1.1 的版本号。", "1.1.1 のように入力してください。", "Usa el formato 1.1.1."),
    "fw_busy": ("공식 버전 확인 중…", "Checking official release…", "正在查询官方版本…", "公式版を確認中…", "Consultando la versión oficial…"),
    "fw_unavailable": (
        "확인하지 못했습니다. 공식 다운로드 페이지에서 확인하세요.",
        "Couldn’t check for updates. See the official downloads page.",
        "查询失败，请查看官方下载页面。", "確認できませんでした。公式ダウンロードページをご覧ください。",
        "No se pudo consultar la versión. Visita la página de descargas oficiales."),
    "version_only": ("공식 최신 버전 · {version}", "Latest official release · {version}", "官方最新版本 · {version}",
                     "公式の最新版 · {version}", "Última versión oficial · {version}"),
    "new_version": ("새 펌웨어가 있습니다 · {version}", "New firmware available · {version}", "有新固件可用 · {version}",
                    "新しいファームウェアがあります · {version}", "Hay nuevo firmware · {version}"),
    "same_version": ("입력한 버전이 최신입니다 · {version}", "The version you entered is current · {version}", "输入的版本已是最新版 · {version}",
                     "入力したバージョンは最新です · {version}", "La versión indicada está al día · {version}"),
    "ahead": (
        "입력한 버전이 공식 배포 버전({version})보다 높습니다. 모델을 확인하세요.",
        "Your entry is newer than the official release ({version}). Check your model.",
        "输入的版本高于官方版本（{version}）。请核对型号。", "入力したバージョンが公式版（{version}）より新しいため、型番をご確認ください。",
        "La versión indicada es posterior a la oficial ({version}). Comprueba el modelo."),
    "requirements": (
        "게임을 종료하고 USB 저장 모드를 끄세요. 같은 Wi-Fi에서 SFTP가 켜진 게임기의 IP 주소를 입력하세요. SSH 지원만으로는 전송되지 않을 수 있습니다.",
        "Exit the game and USB storage mode. Enter the IP of a handheld on the same Wi-Fi with SFTP enabled. SSH support alone may not include SFTP.",
        "请退出游戏并关闭 USB 存储模式。输入同一 Wi-Fi 下已启用 SFTP 的掌机 IP 地址。支持 SSH 不代表一定能使用 SFTP。",
        "ゲームと USB ストレージモードを終了し、同じ Wi-Fi で SFTP が有効な本体の IP アドレスを入力します。SSH 対応でも SFTP を利用できない場合があります。",
        "Cierra el juego y sal del modo de almacenamiento USB. Escribe la IP de la consola en la misma red Wi-Fi. Se necesita SFTP, que no siempre viene incluido con SSH."),
    "limitations": (
        "실험 기능 · /mnt/SDCARD의 지원되는 게임 및 세이브 파일을 하나씩 복사합니다. 여러 파일로 구성된 게임과 전체 백업은 USB를 이용하세요.",
        "Experimental · Copy individual supported game and save files under /mnt/SDCARD. Use USB for multi-file games and full backups.",
        "实验功能 · 可逐个复制 /mnt/SDCARD 内支持的游戏和存档文件。多文件游戏和完整备份请使用 USB。",
        "試験機能 · /mnt/SDCARD 内の対応ゲームとセーブを 1 ファイルずつコピーします。複数ファイルのゲームや完全バックアップには USB をお使いください。",
        "Experimental · Copia juegos y partidas compatibles de /mnt/SDCARD de uno en uno. Usa USB para juegos con varios archivos y copias completas."),
    "ip_address": ("게임기 IP", "Handheld IP", "掌机 IP", "本体の IP", "IP de la consola"),
    "port": ("포트", "Port", "端口", "ポート", "Puerto"),
    "show_key": ("호스트 키 확인", "Show host key", "查看主机密钥", "ホスト鍵を確認", "Ver clave del servidor"),
    "verify_key": (
        "신뢰할 수 있는 경로로 확인한 게임기의 SSH 호스트 키 지문과 대조하세요. 확인할 수 없다면 연결을 끊으세요. 로그인 정보는 저장하지 않습니다.",
        "Compare this SSH host key fingerprint with one obtained from a trusted source for your handheld. Disconnect if you can’t verify it. Login details are never saved.",
        "请通过可信渠道核对掌机的 SSH 主机密钥指纹。无法确认时请断开连接。登录信息不会保存。",
        "信頼できる方法で確認した本体の SSH ホスト鍵の指紋と照合してください。確認できない場合は切断してください。ログイン情報は保存しません。",
        "Compara esta huella de la clave SSH de la consola con la de una fuente de confianza. Desconecta si no puedes verificarla. No se guardan tus credenciales."),
    "key_matches": ("호스트 키 지문이 일치합니다", "The fingerprints match", "指纹一致", "指紋が一致しました", "Las huellas coinciden"),
    "username": ("사용자 이름", "Username", "用户名", "ユーザー名", "Usuario"),
    "password": ("비밀번호", "Password", "密码", "パスワード", "Contraseña"),
    "signin": ("SFTP 연결", "Connect via SFTP", "连接 SFTP", "SFTP で接続", "Conectar por SFTP"),
    "disconnect": ("연결 끊기", "Disconnect", "断开连接", "切断", "Desconectar"),
    "up": ("상위 폴더", "Up", "上一级", "上へ", "Subir"),
    "filename": ("현재 폴더에서 검색", "Search this folder", "搜索当前文件夹", "このフォルダーを検索", "Buscar en esta carpeta"),
    "to_pc": ("PC로 복사", "Copy to PC", "复制到电脑", "PC にコピー", "Copiar al PC"),
    "to_device": ("게임기로 복사", "Copy to handheld", "复制到掌机", "本体にコピー", "Copiar a la consola"),
    "file_hint": (
        "폴더를 두 번 클릭해 여세요. 기존 파일은 덮어쓰지 않습니다. 게임 추가 후에는 게임기에서 목록을 새로 고치세요.",
        "Double-click to open a folder. Existing files are never overwritten. Refresh the game list on the handheld after adding games.",
        "双击打开文件夹。不会覆盖已有文件。添加游戏后请在掌机上刷新列表。",
        "フォルダーはダブルクリックで開きます。既存ファイルは上書きしません。ゲームの追加後は本体で一覧を更新してください。",
        "Abre las carpetas con doble clic. Se conservan los archivos existentes. Tras añadir juegos, actualiza la lista en la consola."),
    "address": (
        "같은 네트워크에 있는 게임기의 사설 IPv4 주소를 입력하세요.",
        "Enter the handheld’s private IPv4 address on your network.",
        "请输入同一网络中掌机的私有 IPv4 地址。", "同じネットワークにある本体のプライベート IPv4 アドレスを入力してください。",
        "Indica la dirección IPv4 privada de la consola en tu red."),
    "opening": ("게임기와 통신 중…", "Contacting handheld…", "正在访问掌机…", "本体と通信中…", "Conectando con la consola…"),
    "no_ssh": (
        "연결할 수 없습니다. IP 주소, 포트와 게임기의 SSH 설정을 확인하세요.",
        "Can’t connect. Check the IP address, port and SSH settings on your handheld.",
        "连接失败。请检查掌机 IP 地址、端口和 SSH 设置。", "接続できません。本体の IP アドレス、ポート、SSH 設定をご確認ください。",
        "No se pudo conectar. Comprueba la IP, el puerto y los ajustes de SSH de la consola."),
    "no_sftp": (
        "게임기에 SFTP가 켜져 있고 /mnt/SDCARD/Roms에 접근할 수 있는지 확인하세요.",
        "Check that SFTP is enabled and /mnt/SDCARD/Roms is accessible on the handheld.",
        "请检查是否已启用 SFTP 且能访问 /mnt/SDCARD/Roms。", "SFTP が有効で /mnt/SDCARD/Roms にアクセスできるかご確認ください。",
        "Comprueba que SFTP esté activo y que se pueda acceder a /mnt/SDCARD/Roms."),
    "auth": (
        "로그인하지 못했습니다. 사용자 이름, 비밀번호와 로그인 방식을 확인하세요.",
        "Sign-in failed. Check your username, password and sign-in method.",
        "登录失败。请检查用户名、密码和登录方式。", "ログインできません。ユーザー名、パスワード、認証方法をご確認ください。",
        "No se pudo iniciar sesión. Revisa el usuario, la contraseña y el método de acceso."),
    "confirm_transfer": (
        "이 파일을 아래 폴더로 복사할까요?\n\n{name}\n→ {target}\n\n파일 하나만 복사합니다. 실제 구동 여부는 게임기에서 확인하세요.",
        "Copy this file to the folder below?\n\n{name}\n→ {target}\n\nOnly this file will be copied. Check that it works on the handheld.",
        "要将此文件复制到以下文件夹吗？\n\n{name}\n→ {target}\n\n仅复制此文件。请在掌机上确认是否可以正常运行。",
        "このファイルを次のフォルダーにコピーしますか？\n\n{name}\n→ {target}\n\nこのファイルのみコピーします。動作は本体でご確認ください。",
        "¿Copiar este archivo a la siguiente carpeta?\n\n{name}\n→ {target}\n\nSolo se copiará este archivo. Comprueba su funcionamiento en la consola."),
    "copy_file": ("복사", "Copy", "复制", "コピー", "Copiar"),
    "verifying": ("SHA-256 검증 중…", "Verifying SHA-256…", "正在验证 SHA-256…", "SHA-256 を検証中…", "Verificando SHA-256…"),
    "verified": ("복사 및 SHA-256 검증 완료", "Copied and verified with SHA-256", "复制完成，SHA-256 验证通过",
                 "コピーと SHA-256 検証が完了しました", "Copia y verificación SHA-256 completadas"),
    "unsafe_name": ("사용할 수 없는 파일명이나 경로입니다.", "Unsupported file name or path.",
                    "不支持此文件名或路径。", "このファイル名またはパスは使えません。", "Nombre o ruta no admitidos."),
    "stopped": ("전송을 취소했습니다.", "Transfer canceled.", "已取消传输。", "転送を中止しました。", "Transferencia cancelada."),
    "exists": (
        "같은 이름의 파일이 있어 복사하지 않았습니다.", "A file with this name already exists. Nothing was copied.",
        "已存在同名文件，未复制。", "同名のファイルがあるためコピーしませんでした。",
        "Ya existe un archivo con ese nombre. No se ha copiado nada."),
    "filetype": (
        "이 폴더에 맞는 파일인지 확인하세요. 추가 검사가 필요한 파일은 USB로 설치하세요.",
        "Check the file type for this folder. Use USB for files that need further checks.",
        "请确认文件格式适用于该文件夹。需进一步检查时请使用 USB 安装。",
        "このフォルダーに対応する形式か確認してください。追加の確認が必要な場合は USB を使ってください。",
        "Comprueba que el formato sea adecuado para esta carpeta. Usa USB si hace falta una comprobación adicional."),
    "verify": (
        "파일이 변경되었거나 검증에 실패했습니다. 원본을 확인하세요.",
        "The file changed or verification failed. Check the original.",
        "文件已更改或验证失败。请检查原文件。", "ファイルが変更されたか、検証に失敗しました。元のファイルをご確認ください。",
        "El archivo cambió o falló la verificación. Comprueba el original."),
    "sync": ("세이브 동기화", "Sync saves", "同步存档", "セーブを同期", "Sincronizar partidas"),
    "sync_folder": ("비교할 PC 세이브 폴더 선택", "Choose a PC save folder to compare", "选择要比较的电脑存档文件夹",
                    "比較する PC のセーブフォルダーを選択", "Elige una carpeta de partidas del PC para comparar"),
    "comparing": ("세이브 비교 중…", "Comparing saves…", "正在比较存档…", "セーブを比較中…", "Comparando partidas…"),
    "sync_help": (
        "두 폴더 중 한쪽에만 있는 세이브를 다른 쪽으로 복사합니다. 같은 이름에 내용이 다르거나 확인할 수 없는 파일은 건너뜁니다. 하위 폴더는 제외됩니다.",
        "Copy saves found on only one side to the other folder. Conflicting or unverified files are skipped. Subfolders are excluded.",
        "仅将一侧独有的存档复制到另一侧。跳过同名但内容不同或无法验证的文件。不包含子文件夹。",
        "一方にしかないセーブをもう一方にコピーします。内容が異なる同名ファイルや検証できないファイル、サブフォルダーは除外します。",
        "Se copiarán en ambos sentidos las partidas que falten. Se omiten los archivos en conflicto o sin verificar y las subcarpetas."),
    "conflict": ("충돌", "Conflict", "冲突", "競合", "Conflicto"),
    "unchanged": ("동일", "Identical", "相同", "一致", "Idéntico"),
    "copy_missing": ("누락된 파일 복사", "Copy missing files", "复制缺失文件", "不足分をコピー", "Copiar los que faltan"),
    "sync_verified": (
        "누락된 세이브를 복사하고 검증했습니다. 충돌 파일은 그대로 두었습니다.",
        "Missing saves copied and verified. Conflicts were left untouched.",
        "已复制并验证缺失的存档。冲突文件保持不变。", "不足分をコピーして検証しました。競合したファイルは変更していません。",
        "Se han copiado y verificado las partidas que faltaban. Los archivos en conflicto se han conservado."),
    "sync_partial": (
        "동기화가 중단됐습니다. 완료된 사본은 유지됩니다. 폴더를 다시 비교하세요.",
        "Sync stopped. Completed copies were kept. Compare the folders again.",
        "同步已停止。已完成的副本将保留，请重新比较文件夹。", "同期が中断されました。完了したコピーは残っています。もう一度比較してください。",
        "La sincronización se detuvo. Las copias finalizadas se conservan. Vuelve a comparar las carpetas."),
}

TEXT = columns("device", TEXT)
