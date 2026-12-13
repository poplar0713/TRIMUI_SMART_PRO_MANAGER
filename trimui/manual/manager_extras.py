"""Save transfers, app updates and troubleshooting in the Windows manager."""

TOPICS = {
    "restore_saves": {
        "ko": (
            "저장 데이터만 복원",
            "카드에 설치된 게임은 그대로 두고 PC에 백업한 시점의 진행 상황으로 돌아갈 수 있습니다.",
            (
                ("백업 날짜 고르기", "카드를 연결하고 게임 검색이 끝나면 PC 백업에서 원하는 날짜의 백업을 여세요."),
                ("저장 파일 확인하기", "저장 데이터가 포함된 백업에만 ‘저장 데이터만 복원’이 표시됩니다. 눌러서 파일 목록과 대상 드라이브를 확인하세요."),
                ("복원하기", "‘저장 데이터만 복원’을 한 번 더 누르세요. 기존 세이브와 내용이 다르면 현재 게임을 먼저 PC에 백업합니다. 공유 중인 세이브는 덮어쓸 수 없습니다."),
            ),
            "카드의 원래 경로에 백업과 동일한 게임 파일이 있어야 합니다. 게임을 제거했다면 ‘게임과 저장 데이터 복원’을 선택하세요.",
        ),
        "en": (
            "Restore saves only",
            "Return to an earlier point in a game while keeping the game itself on the card.",
            (
                ("Choose a backup", "Connect the card and wait for the scan to finish. Open PC backups and select a backup by date."),
                ("Review the saves", "If the backup contains saves, you’ll see “Restore saves only”. Select it to check the file list and destination drive."),
                ("Confirm the restore", "Select “Restore saves only” again. Before replacing a different save, the app backs up the current game to your PC. Shared saves cannot be overwritten."),
            ),
            "The card must contain the exact same game file at its original path. If you removed the game, choose Restore game and saves.",
        ),
        "zh": (
            "仅恢复存档",
            "想回到之前的游戏进度时，可以保留卡上的游戏，只恢复电脑备份中的存档。",
            (
                ("按日期选择备份", "连接存储卡，等扫描完成后打开“电脑备份”，选择所需日期的备份。"),
                ("核对存档", "只有包含存档的备份才会显示“仅恢复存档”。点击后，核对文件列表和目标驱动器。"),
                ("确认恢复", "再次点击“仅恢复存档”。如果已有存档的内容不同，应用会先把当前游戏备份到电脑再替换存档。共享存档无法覆盖。"),
            ),
            "卡上原路径中的游戏文件必须与备份完全相同。如果已移除游戏，请选择“恢复游戏和存档”。",
        ),
        "ja": (
            "セーブのみ復元",
            "カードのゲームはそのままに、PC にバックアップした時点から遊び直せます。",
            (
                ("日付で選ぶ", "カードを接続し、ゲームの検索が終わったら「PC バックアップ」で目的の日付のバックアップを開きます。"),
                ("対象を確認する", "セーブデータを含む場合だけ「セーブのみ復元」が表示されます。クリックしてファイル一覧と復元先のドライブを確認します。"),
                ("復元する", "もう一度「セーブのみ復元」を押します。内容が異なる場合は、現在のゲームを PC にバックアップしてからセーブを置き換えます。共用のセーブは上書きできません。"),
            ),
            "バックアップと同一のゲームファイルがカードの元の場所に必要です。ゲームを削除した場合は「ゲームとセーブを復元」を選びます。",
        ),
        "es": (
            "Restaurar solo partidas",
            "Vuelve a un punto anterior de la partida sin cambiar el juego instalado en la tarjeta.",
            (
                ("Elige una copia", "Conecta la tarjeta y espera a que termine la búsqueda de juegos. En Copias en el PC, elige la copia por fecha."),
                ("Revisa las partidas", "La opción «Restaurar solo partidas» aparece si la copia incluye partidas guardadas. Púlsala y verifica los archivos y la unidad de destino."),
                ("Confirma la restauración", "Pulsa de nuevo «Restaurar solo partidas». Antes de sustituir una partida distinta, la aplicación guarda una copia del juego actual en el PC. Las partidas compartidas no se pueden sobrescribir."),
            ),
            "El archivo del juego debe ser idéntico al de la copia y estar en la ruta original. Si retiraste el juego, elige «Restaurar juego y partidas».",
        ),
    },
    "import_save": {
        "ko": (
            "저장 데이터 가져오기",
            "PC에 따로 보관한 세이브 파일 하나를 게임기에 넣을 때 사용합니다.",
            (
                ("게임과 파일 선택하기", "게임 목록에서 게임을 열고 ‘저장 데이터 가져오기’를 누르세요. PC에서 해당 게임과 에뮬레이터에 맞는 파일을 고르세요."),
                ("저장할 위치 고르기", "기존 저장 파일을 선택하거나, RetroArch의 .sav, .srm, .state 파일이라면 ‘파일명으로 자동 선택’을 사용할 수 있습니다. 화살표 옆 경로를 확인하세요."),
                ("가져오기", "‘저장 데이터 가져오기’를 누르세요. 기존 파일의 내용이 다르면 앱이 현재 게임을 PC에 백업한 뒤 세이브를 교체합니다."),
            ),
            "PSP와 NDS는 자동으로 경로를 정하지 않습니다. 선택할 위치가 없으면 게임기에서 먼저 저장한 뒤 다시 연결하세요. 공유 파일은 선택할 수 없습니다.",
        ),
        "en": (
            "Import a save",
            "Use this option for a single save file stored separately on your PC.",
            (
                ("Select the game and file", "Open the game in Games and choose Import a save. Select a file compatible with that game and emulator."),
                ("Choose the destination", "Select an existing save or use Match by filename for RetroArch files such as .sav, .srm and .state. Check the path next to the arrow."),
                ("Import the file", "Select Import a save. If the destination contains a different save, the app backs up the current game to your PC before replacing the save."),
            ),
            "PSP and NDS require an existing save slot. If none appears, save on the handheld first and reconnect. Shared files cannot be selected.",
        ),
        "zh": (
            "导入存档",
            "如果电脑上单独保存了一个存档文件，可以直接导入游戏机。",
            (
                ("选择游戏和文件", "在“游戏库”中打开游戏，点击“导入存档”。从电脑中选择与该游戏和模拟器兼容的文件。"),
                ("选择存档位置", "选择已有存档。对于 RetroArch 的 .sav、.srm 和 .state 等文件，也可以选择“按文件名自动匹配”。核对箭头旁的路径。"),
                ("导入文件", "点击“导入存档”。如果目标位置已有内容不同的存档，应用会先把当前游戏备份到电脑再替换存档。"),
            ),
            "PSP 和 NDS 只能选择已有的存档位置。如果没有可选位置，请先在游戏机上存档，再重新连接。共享文件无法选择。",
        ),
        "ja": (
            "セーブを取り込む",
            "PC に個別に保存してあるセーブファイルを 1 件ずつ本体に取り込めます。",
            (
                ("ゲームとファイルを選ぶ", "「ゲーム一覧」でゲームを開き、「セーブを取り込む」を押します。ゲームとエミュレーターに対応するファイルを PC から選びます。"),
                ("保存先を選ぶ", "既存のセーブを選びます。RetroArch の .sav、.srm、.state などは「ファイル名で自動選択」も使えます。矢印の横のパスを確認します。"),
                ("取り込む", "「セーブを取り込む」を押します。保存先の内容が異なる場合は、現在のゲームを PC にバックアップしてからセーブを置き換えます。"),
            ),
            "PSP と NDS は既存のセーブから保存先を選びます。候補がない場合は、本体で一度セーブしてから再接続してください。共用ファイルは選べません。",
        ),
        "es": (
            "Importar partida",
            "Usa esta opción si tienes un archivo de partida guardado por separado en el PC.",
            (
                ("Elige el juego y el archivo", "Abre el juego en Juegos y pulsa «Importar partida». Elige un archivo compatible con el juego y el emulador."),
                ("Elige el destino", "Selecciona una partida existente. Para archivos de RetroArch como .sav, .srm y .state también puedes usar «Detectar por nombre». Revisa la ruta junto a la flecha."),
                ("Importa la partida", "Pulsa «Importar partida». Si ya hay una partida distinta en esa ruta, la aplicación hace una copia del juego actual en el PC antes de sustituirla."),
            ),
            "En PSP y NDS necesitas una partida existente. Si no aparece ninguna, guarda primero en la consola y vuelve a conectarla. No se pueden elegir archivos compartidos.",
        ),
    },
    "app_update": {
        "ko": (
            "앱 업데이트",
            "Windows용 매니저를 최신 버전으로 업데이트합니다. 게임기 펌웨어는 그대로 유지됩니다.",
            (
                ("새 버전 확인하기", "왼쪽 ‘업데이트’에서 ‘업데이트 확인’을 누르세요. Windows용 EXE는 시작할 때 자동으로 확인하며, 여기서 자동 확인을 끌 수 있습니다."),
                ("업데이트 후 앱 재시작", "게임 파일 전송이 끝나면 ‘업데이트 후 앱 재시작’을 누르세요. 앱이 새 파일의 SHA-256 해시를 검증하고 다시 열립니다. 설정과 백업은 유지됩니다."),
                ("설치에 실패했다면", "인터넷 연결과 PC의 여유 공간을 확인하세요. ‘직접 다운로드’로 GitHub에서 최신 EXE를 받아 PC의 쓰기 가능한 폴더에서 실행할 수도 있습니다."),
            ),
            "소스 코드로 실행할 때는 수동으로 버전만 확인할 수 있습니다. 업데이트하려면 GitHub에서 최신 소스를 받으세요.",
        ),
        "en": (
            "Update the app",
            "Update the Windows manager while leaving the handheld’s firmware unchanged.",
            (
                ("Check for a new version", "Open Updates in the sidebar and select Check for updates. The Windows EXE checks on startup by default. You can turn that off here."),
                ("Update and restart", "Once game transfers finish, select Update and restart. The app verifies the new file’s SHA-256 hash and restarts with your settings and backups intact."),
                ("If installation fails", "Check your internet connection and free disk space. You can also select Download manually to get the latest EXE from GitHub and run it from a writable folder on your PC."),
            ),
            "When running from source, you can only check for updates manually. Get the latest source code from GitHub to update.",
        ),
        "zh": (
            "更新应用",
            "更新 Windows 版管理器时，游戏机的固件会保持不变。",
            (
                ("检查新版本", "打开侧栏的“更新”，点击“检查更新”。Windows 版 EXE 默认在启动时自动检查，也可以在这里关闭。"),
                ("更新并重启应用", "游戏文件传输结束后，点击“更新并重启应用”。应用会校验新文件的 SHA-256 哈希值，然后重启。设置和备份都会保留。"),
                ("安装失败时", "检查网络连接和电脑磁盘的剩余空间。也可以点击“手动下载”，从 GitHub 获取最新的 EXE，放在电脑上有写入权限的文件夹中运行。"),
            ),
            "从源码运行时，只能手动检查新版本。如需更新，请从 GitHub 获取最新源码。",
        ),
        "ja": (
            "アプリの更新",
            "Windows 版の管理アプリを更新します。本体のファームウェアは変わりません。",
            (
                ("新しいバージョンを確認する", "左側の「更新」を開き、「更新を確認」を押します。Windows 版の EXE は起動時にも自動で確認します。ここで自動確認をオフにできます。"),
                ("更新して再起動する", "ゲームの転送が終わったら「更新してアプリを再起動」を押します。新しいファイルの SHA-256 ハッシュを検証してから再起動します。設定とバックアップは残ります。"),
                ("インストールに失敗したら", "ネット接続と PC の空き容量を確認します。「手動でダウンロード」から GitHub で最新の EXE を入手し、PC の書き込み可能なフォルダーで実行することもできます。"),
            ),
            "ソースコードから実行中は、手動で更新の有無を確認できます。更新するには GitHub から最新のソースコードを入手してください。",
        ),
        "es": (
            "Actualizar la aplicación",
            "Actualiza el gestor de Windows sin modificar el firmware de la consola.",
            (
                ("Busca una versión nueva", "En la barra lateral, pulsa «Actualizar» y luego «Buscar actualizaciones». El EXE de Windows las busca al iniciarse. Aquí puedes desactivar la búsqueda automática."),
                ("Actualiza y reinicia", "Cuando terminen las transferencias, pulsa «Actualizar y reiniciar la aplicación». El gestor comprueba el hash SHA-256 del archivo y se reinicia. Tus ajustes y copias se conservan."),
                ("Si falla la instalación", "Comprueba la conexión a Internet y el espacio libre en el PC. También puedes pulsar «Descargar manualmente» para obtener el último EXE de GitHub y ejecutarlo en una carpeta del PC con permiso de escritura."),
            ),
            "Si ejecutas el código fuente, solo puedes buscar actualizaciones de forma manual. Para actualizar, descarga el código más reciente de GitHub.",
        ),
    },
    "troubleshoot": {
        "ko": (
            "앱 문제 해결",
            "연결 상태, 게임 목록, 파일 전송 중 문제가 생긴 부분부터 확인하세요.",
            (
                ("카드를 인식하지 못할 때", "Windows 탐색기에 드라이브가 보이는지 확인하세요. ‘드라이브 선택’에서 Roms와 Emus, 그리고 RetroArch 또는 Imgs 폴더가 있는 카드 최상위 폴더를 고르세요."),
                ("게임이 보이지 않을 때", "게임 목록에서 검색어를 지우고 ‘모든 기종’을 선택한 뒤 F5를 누르세요. 에뮬레이터의 ⓘ에서 게임 폴더와 지원 파일 형식을 확인하세요."),
                ("전송이 실패할 때", "대상 드라이브의 여유 공간과 쓰기 권한을 확인하세요. PC 백업은 카드와 다른 드라이브에 저장해야 합니다. 파일이 변경됐다면 F5로 새로 고치세요."),
            ),
            "전송이 중단되면 오류 창에 표시된 임시 폴더를 보존하세요. 다시 시도하기 전에 PC 백업과 카드의 파일을 모두 확인하세요.",
        ),
        "en": (
            "Troubleshooting",
            "Start with the symptom you see in the manager.",
            (
                ("Card not detected", "Check that the drive appears in Windows File Explorer. Use Select drive to choose the card’s root folder. It must contain Roms, Emus and either RetroArch or Imgs."),
                ("Game missing", "In Games, clear your search, choose All systems and press F5. In Emulators, select ⓘ to check the game folder and supported file types."),
                ("Transfer failed", "Check free space and write access on the destination drive. Store PC backups on a different drive from the card. If files have changed, press F5 to refresh."),
            ),
            "After an interrupted transfer, keep any temporary folder listed in the error message. Check both the PC backup and the files on the card before retrying.",
        ),
        "zh": (
            "应用故障排查",
            "根据管理器中出现的问题，选择相应的检查方法。",
            (
                ("无法识别存储卡", "确认 Windows 文件资源管理器中能看到该驱动器。点击“选择驱动器”，选择存储卡根目录。里面应有 Roms 和 Emus 文件夹，以及 RetroArch 或 Imgs 文件夹。"),
                ("找不到游戏", "在“游戏库”中清空搜索框，选择“全部平台”，再按 F5。到“模拟器”中点击 ⓘ，核对游戏文件夹和支持的文件格式。"),
                ("传输失败", "检查目标驱动器的剩余空间和写入权限。电脑备份应保存在存储卡以外的驱动器上。如果文件已更改，按 F5 刷新。"),
            ),
            "传输中断后，请保留错误提示中列出的临时文件夹。核对电脑备份和卡上的文件后再重试。",
        ),
        "ja": (
            "アプリのトラブル",
            "管理アプリで起きている症状に合わせて確認してください。",
            (
                ("カードを認識しない", "Windows のエクスプローラーにドライブが表示されるか確認します。「ドライブを選択」で、Roms と Emus に加え、RetroArch または Imgs があるカードのルートフォルダーを選びます。"),
                ("ゲームが見つからない", "「ゲーム一覧」で検索欄を空にし、「すべての機種」を選んで F5 を押します。「エミュレーター」の ⓘ でゲームのフォルダーと対応する形式を確認します。"),
                ("転送に失敗する", "転送先の空き容量と書き込み権限を確認します。PC のバックアップ先にはカードと別のドライブを使います。ファイルが変わった場合は F5 で更新します。"),
            ),
            "転送が中断したときは、エラーに表示された一時フォルダーを残してください。再試行の前に PC のバックアップとカード上のファイルの両方を確認します。",
        ),
        "es": (
            "Solución de problemas",
            "Busca el problema que aparece en el gestor y sigue los pasos correspondientes.",
            (
                ("No se detecta la tarjeta", "Comprueba que la unidad aparezca en el Explorador de archivos de Windows. Pulsa «Elegir unidad» y selecciona la raíz de la tarjeta. Debe contener Roms y Emus, además de RetroArch o Imgs."),
                ("Falta un juego", "En Juegos, borra la búsqueda, elige «Todas las plataformas» y pulsa F5. En Emuladores, pulsa ⓘ para comprobar la carpeta del juego y los formatos admitidos."),
                ("Falla la transferencia", "Comprueba el espacio libre y el permiso de escritura en el destino. Guarda las copias del PC en una unidad distinta de la tarjeta. Si los archivos han cambiado, pulsa F5 para actualizar la lista."),
            ),
            "Si se interrumpe una transferencia, conserva la carpeta temporal que indique el mensaje de error. Revisa la copia del PC y los archivos de la tarjeta antes de volver a intentarlo.",
        ),
    },
}
