"""Handheld firmware comparison and opt-in transfers over SFTP."""

TOPICS = {
    "check_firmware": {
        "ko": (
            "게임기 펌웨어 확인",
            "‘관리 도구 → 기기와 펌웨어’에서 TG5040의 공식 펌웨어 버전을 확인하세요. SD 카드를 연결했다면 남은 용량도 표시됩니다.",
            (
                ("기종 확인", "게임기의 설정 → 기기 정보에서 모델명과 펌웨어 버전을 확인하세요. TRIMUI SMART PRO (TG5040)가 맞을 때만 확인란을 선택하세요."),
                ("버전 비교", "1.1.1처럼 숫자 세 개를 점으로 구분해 입력하고 ‘최신 버전 확인’을 누르세요. 입력란을 비워 두면 공식 최신 버전만 표시됩니다."),
                ("변경 내역 읽기", "‘변경 내역’에서 개선 사항을 읽고 ‘공식 다운로드’에서 모델과 파일을 다시 확인하세요. 앱은 게임기에 펌웨어를 설치하지 않습니다."),
            ),
            "SD 카드만으로는 설치된 버전을 확인할 수 없습니다. 펌웨어 1.1.0부터는 게임을 추가한 기종의 목록만 새로 고칠 수 있습니다.",
        ),
        "en": (
            "Check handheld firmware",
            "Open Tools → Device & firmware to check the official release for the TG5040. If a card is connected, its free space is shown here too.",
            (
                ("Confirm the model", "On the handheld, open Settings → Device information. Check the box in the app only if your model is a TRIMUI SMART PRO (TG5040)."),
                ("Compare versions", "Enter the three version numbers separated by dots, such as 1.1.1, then choose Check firmware. Leave the field blank to see just the latest official version."),
                ("Read the release notes", "Read what changed and check the model and files on the official downloads page. The app never installs firmware on your handheld."),
            ),
            "The SD card alone cannot identify the installed version. Firmware 1.1.0 and later lets you refresh only the platform where you added games.",
        ),
        "zh": (
            "查看掌机固件",
            "在「管理工具 → 设备与固件」中查看 TG5040 的官方固件版本。连接存储卡后还可查看剩余空间。",
            (
                ("确认型号", "打开掌机的「设置 → 设备信息」，核对型号和固件版本。仅当型号为 TRIMUI SMART PRO (TG5040) 时才勾选确认框。"),
                ("比较版本", "按 1.1.1 这样的格式输入版本号，然后点击「检查固件版本」。留空时只显示官方最新版本。"),
                ("阅读更新日志", "查看更新内容并在官方下载页面再次核对型号和文件。应用不会为掌机安装固件。"),
            ),
            "仅凭存储卡无法确认已安装的版本。固件 1.1.0 及以上版本可单独刷新刚添加游戏的平台列表。",
        ),
        "ja": (
            "本体のファームウェアを確認",
            "「管理ツール → 本体とファームウェア」で TG5040 の公式版を確認できます。カードを接続すると空き容量も表示されます。",
            (
                ("型番を確認", "本体の設定 → 端末情報を開き、型番とバージョンを確認します。TRIMUI SMART PRO (TG5040) の場合のみチェックを入れてください。"),
                ("バージョンを比較", "1.1.1 のように入力して「最新版を確認」を押します。空欄のままなら公式の最新バージョンだけが表示されます。"),
                ("変更履歴を読む", "変更点を読み、公式ダウンロードページで型番とファイルを再確認します。アプリから本体にファームウェアがインストールされることはありません。"),
            ),
            "カードだけでは現在のバージョンを判別できません。1.1.0 以降はゲームを追加した機種の一覧だけを更新できます。",
        ),
        "es": (
            "Consultar el firmware",
            "Abre Herramientas → Consola y firmware para consultar la versión oficial de la TG5040. Si hay una tarjeta conectada, también verás el espacio libre.",
            (
                ("Confirma el modelo", "En la consola, abre Ajustes → Información del dispositivo. Marca la casilla solo si tienes una TRIMUI SMART PRO (TG5040)."),
                ("Compara las versiones", "Escribe la versión con tres números separados por puntos, por ejemplo 1.1.1, y pulsa «Consultar versión». Deja el campo vacío para ver solo la última versión oficial."),
                ("Consulta las novedades", "Lee los cambios y comprueba el modelo y los archivos en la página oficial de descargas. La aplicación no instala firmware en la consola."),
            ),
            "La tarjeta por sí sola no indica la versión instalada. Desde la versión 1.1.0 puedes actualizar solo la lista de la plataforma en la que añadiste juegos.",
        ),
    },
    "wifi_transfer": {
        "ko": (
            "Wi-Fi로 파일 전송",
            "같은 Wi-Fi에서 게임과 세이브를 주고받는 실험 기능입니다. 게임기의 SSH 지원과 별개로 SFTP 서비스와 비밀번호 로그인이 필요합니다.",
            (
                ("연결 준비", "게임을 종료하고 USB 저장 모드를 끄세요. ‘관리 도구 → Wi-Fi 전송’에서 게임기의 사설 IPv4 주소와 포트를 입력하고 ‘호스트 키 확인’을 누르세요."),
                ("호스트 키 확인", "게임기 설정이나 신뢰할 수 있는 관리자가 알려 준 SSH 키 지문과 화면의 SHA-256 지문을 비교하세요. 확인할 수 없다면 연결을 끊으세요. 일치할 때만 로그인하세요."),
                ("파일 하나 복사", "폴더를 두 번 클릭하세요. Roms에서 해당 기종을 열거나 세이브 폴더를 선택한 뒤 PC 또는 게임기로 복사하세요. 기존 파일은 덮어쓰지 않습니다."),
                ("세이브 동기화", "세이브 폴더에서 ‘세이브 동기화’를 누르고 PC 폴더를 선택하세요. 목록을 검토하고 누락된 파일만 양쪽에 복사하세요. 내용이 다른 동명 파일과 하위 폴더는 건너뜁니다."),
            ),
            "로그인 정보는 저장되지 않습니다. /mnt/SDCARD에 접근할 수 없거나 여러 파일로 구성된 게임과 전체 백업을 옮길 때는 USB를 이용하세요.",
        ),
        "en": (
            "Transfer over Wi-Fi",
            "This experimental feature connects devices on the same Wi-Fi. The handheld needs SFTP and password login. Support for SSH alone may not include SFTP.",
            (
                ("Prepare to connect", "Exit the game and USB storage mode. In Tools → Wi-Fi transfer, enter the handheld’s private IPv4 address and port. Select Show host key."),
                ("Verify the host key", "Compare the SHA-256 fingerprint with one from the handheld’s SSH settings or a trusted administrator. Disconnect if you cannot verify it. Sign in only if it matches."),
                ("Copy one file", "Double-click folders to open a platform under Roms or a save folder. Copy a file to the PC or handheld. Existing files are never overwritten."),
                ("Sync saves", "In a save folder, select Sync saves and choose a folder on the PC. Review the list and copy missing files in both directions. Subfolders and conflicting saves are skipped."),
            ),
            "Login details are never saved. Use USB for multi-file games, full backups or when /mnt/SDCARD is inaccessible.",
        ),
        "zh": (
            "通过 Wi-Fi 传输",
            "此实验功能需在同一 Wi-Fi 下使用。掌机需支持 SFTP 和密码登录。支持 SSH 并不代表一定能使用 SFTP。",
            (
                ("准备连接", "退出游戏并关闭 USB 存储模式。在「管理工具 → Wi-Fi 传输」中输入掌机的私有 IPv4 地址和端口，点击「查看主机密钥」。"),
                ("核对主机密钥", "将屏幕上的 SHA-256 指纹与掌机 SSH 设置或可信管理员提供的指纹核对。若无法确认，请断开连接。只有一致时才登录。"),
                ("复制单个文件", "双击打开 Roms 下的游戏平台或存档文件夹，再将文件复制到电脑或掌机。已有文件不会被覆盖。"),
                ("同步存档", "在存档文件夹中选择「同步存档」，指定电脑文件夹。核对列表后双向复制缺失文件。子文件夹和同名但内容不同的存档将被跳过。"),
            ),
            "应用不会保存登录信息。多文件游戏、完整备份或无法访问 /mnt/SDCARD 时请使用 USB。",
        ),
        "ja": (
            "Wi-Fi で転送",
            "同じ Wi-Fi 上で使える試験機能です。本体で SFTP とパスワード認証が必要です。SSH 対応でも SFTP が使えない場合があります。",
            (
                ("接続の準備", "ゲームと USB ストレージモードを終了します。「管理ツール → Wi-Fi 転送」で本体のプライベート IPv4 アドレスとポートを入力し、「ホスト鍵を確認」を押します。"),
                ("ホスト鍵を照合", "表示された SHA-256 指紋を本体の SSH 設定や信頼できる管理者から得た指紋と照合します。確認できなければ切断し、一致した場合のみログインしてください。"),
                ("ファイルをコピー", "ダブルクリックで Roms 内の機種やセーブフォルダーを開き、PC または本体へ 1 ファイルずつコピーします。既存のファイルは上書きしません。"),
                ("セーブを同期", "セーブフォルダーで「セーブを同期」を押し、PC のフォルダーを選びます。一覧を確認して不足分だけを双方向にコピーします。競合したセーブやサブフォルダーは除外します。"),
            ),
            "ログイン情報は保存しません。/mnt/SDCARD にアクセスできない場合や、複数ファイルのゲーム、完全バックアップには USB をお使いください。",
        ),
        "es": (
            "Transferir por Wi-Fi",
            "Esta función experimental requiere la misma red Wi-Fi, SFTP e inicio de sesión con contraseña. La compatibilidad con SSH no garantiza que la consola tenga SFTP.",
            (
                ("Prepara la conexión", "Cierra el juego y sal del modo de almacenamiento USB. En Herramientas → Transferencia Wi-Fi, escribe la IPv4 privada y el puerto de la consola. Pulsa «Ver clave del servidor»."),
                ("Verifica la clave", "Compara la huella SHA-256 con la de los ajustes de SSH de la consola o la de un administrador de confianza. Desconecta si no puedes verificarla. Inicia sesión solo si coincide."),
                ("Copia un archivo", "Abre con doble clic una plataforma dentro de Roms o una carpeta de partidas. Copia un archivo al PC o a la consola. Los archivos existentes se conservan."),
                ("Sincroniza partidas", "En una carpeta de partidas, pulsa «Sincronizar partidas» y elige una carpeta del PC. Revisa la lista y copia los archivos que faltan en ambos sentidos. Se omiten los conflictos y las subcarpetas."),
            ),
            "No se guardan tus credenciales. Usa USB para juegos con varios archivos, copias completas o si no puedes acceder a /mnt/SDCARD.",
        ),
    },
}
