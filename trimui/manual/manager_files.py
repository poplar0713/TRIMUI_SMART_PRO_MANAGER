"""Game transfers in the Windows manager, including its backup safeguards."""

TOPICS = {
    "add_game": {
        "ko": (
            "게임 추가",
            "왼쪽에서 남은 용량을 확인하세요. 파일 검사에 통과해도 에뮬레이터와 BIOS에 따라 실행 여부가 달라지므로 게임기에서 직접 확인하세요.",
            (
                ("기종 선택하기", "‘게임 목록 → 게임 추가’에서 기종을 고르세요. ‘게임 파일’ 칸에 사용할 수 있는 확장자가 표시됩니다."),
                ("게임과 표지 고르기", "‘파일 선택’으로 게임을 고르면 선택한 기종에 맞춰 백그라운드에서 자동으로 검사합니다. 아래 칸에서 PNG, JPG, JPEG, WebP 또는 BMP 표지를 추가할 수 있습니다."),
                ("검사 결과 확인하기", "‘복사 불가’가 뜨면 안내에 따라 문제를 해결하고 ‘다시 검사’를 누르세요. ‘주의 필요’일 때는 해당 기종에 맞는 파일임을 확신할 때만 ‘그래도 복사’를 누르세요."),
                ("카드에 복사하기", "‘형식 검사 통과’가 뜨면 화살표 옆의 경로를 확인하고 ‘게임기에 복사’를 누르세요. 전송이 끝날 때까지 연결을 유지하세요."),
            ),
            "기종에서 CUE 형식을 지원한다면 여러 트랙 중 .cue 파일을 선택하세요. 앱이 그 안에 적힌 경로에서 .bin 파일도 찾아 함께 복사합니다.",
        ),
        "en": (
            "Add a game",
            "Check the free space in the sidebar. Even after a file passes, test the game on your handheld. Playability depends on the emulator and BIOS.",
            (
                ("Choose a system", "Open Games → Add game and select the system. The Game file field lists the extensions it accepts."),
                ("Pick the game and cover", "Use Choose file to pick a game. The app automatically checks it against the selected system in the background. You can add a PNG, JPG, JPEG, WebP or BMP cover below."),
                ("Review the result", "If you see “Cannot copy”, fix the issue and select Recheck. For “Needs review”, choose Copy anyway only if you’re sure the file is for this system."),
                ("Copy to the card", "When you see “Format checks passed”, check the path next to the arrow and select Copy to device. Stay connected until the transfer finishes."),
            ),
            "If the system supports CUE files, select the .cue file for a game with multiple tracks. The app also copies the .bin files it references, so keep them at the paths listed in the .cue file.",
        ),
        "zh": (
            "添加游戏",
            "先查看左侧的可用空间。即使文件通过检查，游戏能否运行仍取决于模拟器和 BIOS，请在掌机上实际测试。",
            (
                ("选择平台", "打开「游戏库 → 添加游戏」，选好平台。「游戏文件」一栏会显示支持的扩展名。"),
                ("选择游戏和封面", "点击「选择文件」选好游戏，应用会根据所选平台在后台自动检查。你也可以在下一栏添加 PNG、JPG、JPEG、WebP 或 BMP 封面。"),
                ("查看检查结果", "若显示「无法复制」，请按提示解决问题后点击「重新检查」。若显示「请核对」，请确认文件适用于该平台后再点击「仍要复制」。"),
                ("复制到卡上", "看到「格式检查通过」后，确认箭头旁的路径，点击「复制到游戏机」。传输完成前请保持连接。"),
            ),
            "如果平台支持 CUE 格式，添加多音轨游戏时请选择 .cue 文件。应用会按其中记录的路径找到并一起复制对应的 .bin 文件。",
        ),
        "ja": (
            "ゲームを追加",
            "まず左側で空き容量を確認します。チェックに合格しても、動作はエミュレーターや BIOS によって異なるため、本体でお試しください。",
            (
                ("機種を選ぶ", "「ゲーム一覧 → ゲームを追加」で機種を選びます。「ゲームファイル」欄に対応する拡張子が表示されます。"),
                ("ゲームと画像を選ぶ", "「ファイルを選択」でゲームを選ぶと、機種に応じたチェックがバックグラウンドで自動的に始まります。下の欄で PNG、JPG、JPEG、WebP、BMP のカバー画像を追加できます。"),
                ("結果を確認する", "「コピーできません」と表示されたら、問題を解決して「再確認」を押します。「要確認」の場合は、選んだ機種に対応するファイルだと確信できるときだけ「このままコピー」を押してください。"),
                ("カードにコピーする", "「形式チェックに合格」と表示されたら、矢印の横にある保存先を確認し、「本体にコピー」を押します。転送が終わるまで接続を切らないでください。"),
            ),
            "CUE に対応した機種で複数のトラックがある場合は、.cue ファイルを選びます。そこに記載された場所にある .bin ファイルも一緒にコピーされます。",
        ),
        "es": (
            "Añadir un juego",
            "Comprueba el espacio libre en la barra lateral. Aunque el archivo pase la comprobación, prueba el juego en la consola. Su funcionamiento depende del emulador y la BIOS.",
            (
                ("Elige la plataforma", "Abre Juegos → Añadir juego y elige la plataforma. El campo Archivo del juego muestra las extensiones admitidas."),
                ("Selecciona el juego y la portada", "Pulsa «Elegir archivo» y elige el juego. La aplicación lo comprueba en segundo plano según la plataforma elegida. Debajo puedes añadir una portada PNG, JPG, JPEG, WebP o BMP."),
                ("Revisa el resultado", "Si aparece «No se puede copiar», corrige el problema y pulsa «Volver a comprobar». Si aparece «Requiere revisión», pulsa «Copiar de todos modos» solo si sabes que el archivo es para esa plataforma."),
                ("Copia el juego", "Cuando aparezca «Formato verificado», comprueba la ruta junto a la flecha y pulsa «Copiar a la consola». Mantén la conexión hasta que termine la transferencia."),
            ),
            "Si la plataforma admite el formato CUE y el juego tiene varias pistas, selecciona el archivo .cue. La aplicación también copiará los archivos .bin que encuentre en las rutas indicadas en él.",
        ),
    },
    "backup": {
        "ko": (
            "PC에 백업",
            "게임을 카드에 그대로 두고 PC에도 사본을 만듭니다. 백업할 때마다 새 폴더가 생깁니다.",
            (
                ("백업 폴더 확인하기", "‘PC 백업’에서 경로를 확인하세요. ‘폴더 변경’을 누르면 저장 위치를 바꿀 수 있습니다. 카드와 다른 드라이브를 선택하세요."),
                ("저장 데이터 확인하기", "‘게임 목록’에서 표지를 눌러 포함된 파일을 살펴보세요. 목록에 없는 저장 데이터는 백업에 포함되지 않으므로 따로 보관하세요."),
                ("사본 만들기", "‘PC에 백업’을 누르세요. 작업이 끝나면 ‘PC 백업’에서 게임 이름과 백업 날짜를 확인하세요."),
            ),
            "‘폴더 변경’을 눌러도 기존 백업은 이동하지 않습니다. 예전 백업을 보려면 이전 폴더를 다시 선택하세요.",
        ),
        "en": (
            "Back up to PC",
            "Keep the game on the card and make a copy on your PC. Each backup gets its own folder.",
            (
                ("Check the destination", "Open PC backups to see the current path. Use Change folder to pick a location on a different drive from the card."),
                ("Check the saves", "In Games, click the cover and review the files listed. Only the saves in this list will be copied. Back up any others separately."),
                ("Make a copy", "Click Back up to PC. Once the transfer finishes, check the title and date in PC backups."),
            ),
            "Changing folders leaves existing backups where they are. Select the previous folder again to see those copies.",
        ),
        "zh": (
            "备份到电脑",
            "在电脑上创建一份副本，卡上的游戏会保留。每次备份都会新建一个文件夹。",
            (
                ("确认备份位置", "在「电脑备份」中查看当前路径。点击「更改文件夹」可选择新位置，请选存储卡以外的驱动器。"),
                ("核对存档", "在「游戏库」中点击封面，查看文件列表。只有列出的存档会一起备份，其他存档请另行保存。"),
                ("创建备份", "点击「备份到电脑」。操作完成后，在「电脑备份」中核对游戏名称和备份日期。"),
            ),
            "更改文件夹后，已有备份仍留在原处。重新选择原来的文件夹即可查看。",
        ),
        "ja": (
            "PC にバックアップ",
            "カードにゲームを残したまま、PC にコピーを作ります。バックアップごとに新しいフォルダーが作成されます。",
            (
                ("保存先を確認する", "「PC バックアップ」で現在の保存先を確認します。「保存先を変更」でカードとは別のドライブを選んでください。"),
                ("セーブデータを確認する", "「ゲーム一覧」でカバーをクリックして対象ファイルを確認します。一覧にないセーブデータは含まれないので、別途保存してください。"),
                ("コピーを作る", "「PC にバックアップ」をクリックします。完了したら「PC バックアップ」でゲーム名とバックアップ日時を確認します。"),
            ),
            "保存先を変更しても以前のバックアップは移動しません。元のフォルダーを選び直すと以前のバックアップが表示されます。",
        ),
        "es": (
            "Copia en el PC",
            "Conserva el juego en la tarjeta y guarda una copia en el PC. Cada copia se guarda en una carpeta nueva.",
            (
                ("Comprueba el destino", "Abre Copias en el PC para ver la ruta actual. Pulsa Cambiar carpeta para elegir una unidad distinta de la tarjeta."),
                ("Revisa las partidas", "En Juegos, pulsa la portada y revisa los archivos incluidos. Solo se copiarán las partidas de la lista. Guarda las demás por separado."),
                ("Crea la copia", "Pulsa Crear copia en el PC. Cuando termine la transferencia, comprueba el título y la fecha en Copias en el PC."),
            ),
            "Al cambiar de carpeta, las copias anteriores se quedan donde estaban. Vuelve a elegir la carpeta original para verlas.",
        ),
    },
    "free_space": {
        "ko": (
            "백업 후 공간 확보",
            "새 게임을 넣을 공간이 부족하면 자주 하지 않는 게임을 PC에 보관하세요.",
            (
                ("게임 고르기", "‘게임 목록’에서 ‘큰 용량순’을 선택하고 표지를 누르세요. 필요한 저장 데이터가 목록에 있는지, PC에 백업할 공간이 충분한지 확인하세요."),
                ("제거할 파일 확인하기", "‘백업 후 게임기에서 제거’를 누르세요. 확인 창에서 대상 파일과 백업 폴더를 검토한 뒤 같은 버튼을 다시 누르세요."),
                ("남은 용량 확인하기", "앱이 원본과 PC 사본의 SHA-256 값이 일치하는지 확인한 뒤 카드에서 게임을 제거합니다. 다른 게임과 공유하는 파일은 남습니다. 왼쪽에서 확보한 공간을 확인하세요."),
            ),
            "관련 파일을 모두 확인할 수 없으면 제거 버튼이 비활성화됩니다. 이때도 ‘PC에 백업’을 눌러 목록에 있는 파일을 보관할 수 있습니다.",
        ),
        "en": (
            "Free up space",
            "Make room for a new game by moving one you rarely play to your PC.",
            (
                ("Pick a game", "In Games, sort by Largest first and click a cover. Check that the saves you need are listed and your PC has room for the backup."),
                ("Confirm removal", "Click Back up and remove from device. Review the files and backup folder in the confirmation window, then click the same button again."),
                ("Check free space", "The app compares the SHA-256 hashes of the originals and copies before removing files from the card. Shared files stay on the card. Check the sidebar for the space now available."),
            ),
            "If the app can’t identify all related files, it disables removal. You can still use Back up to PC to keep a copy of the files shown.",
        ),
        "zh": (
            "备份并腾出空间",
            "卡上空间不足时，可以把不常玩的游戏移到电脑，为新游戏腾出空间。",
            (
                ("挑选游戏", "在「游戏库」中按「从大到小」排序，点击游戏封面。确认所需存档都已列出，且电脑有足够的备份空间。"),
                ("确认移除", "点击「备份后从游戏机移除」。在确认窗口中核对文件和备份文件夹，再次点击同一按钮。"),
                ("查看可用空间", "应用会比对原文件和电脑副本的 SHA-256 值，一致后才会从卡上移除文件。共享文件会保留，实际可用空间请看左侧。"),
            ),
            "如果无法识别所有关联文件，移除按钮会变灰。此时仍可点击「备份到电脑」保存列出的文件。",
        ),
        "ja": (
            "空き容量を増やす",
            "新しいゲームを入れる空きがないときは、あまり遊ばないゲームを PC に移しておきましょう。",
            (
                ("ゲームを選ぶ", "「ゲーム一覧」を「容量が大きい順」に並べ、カバーをクリックします。必要なセーブデータが一覧にあり、PC に十分な空きがあるか確かめます。"),
                ("削除するファイルを確認する", "「バックアップして本体から削除」をクリックします。確認画面で対象ファイルと保存先を確認し、同じボタンをもう一度クリックします。"),
                ("空き容量を確認する", "元ファイルと PC のコピーの SHA-256 が一致してから、カード上のファイルが削除されます。共用ファイルは残るので、左側で実際の空き容量を確認してください。"),
            ),
            "関連ファイルをすべて特定できない場合、削除ボタンは無効になります。「PC にバックアップ」で一覧のファイルを保存することはできます。",
        ),
        "es": (
            "Liberar espacio",
            "Para hacer sitio a un juego nuevo, pasa al PC uno al que juegues poco.",
            (
                ("Elige un juego", "En Juegos, ordena por Mayor tamaño y pulsa una portada. Comprueba que figuren las partidas que necesitas y que el PC tenga espacio para la copia."),
                ("Confirma la operación", "Pulsa Copiar al PC y retirar de la consola. Revisa los archivos y la carpeta de destino en la ventana de confirmación y vuelve a pulsar el mismo botón."),
                ("Comprueba el espacio libre", "La aplicación verifica que los valores SHA-256 de los originales y las copias coincidan antes de retirar los archivos. Los compartidos se quedan en la tarjeta. Consulta el espacio libre en la barra lateral."),
            ),
            "Si no se pueden identificar todos los archivos asociados, el botón para retirar el juego se desactiva. Aún puedes usar Crear copia en el PC para guardar los archivos de la lista.",
        ),
    },
    "restore": {
        "ko": (
            "게임 복원",
            "PC에 백업한 게임과 저장 데이터를 카드의 원래 경로에 다시 넣습니다. PC 사본도 그대로 남습니다.",
            (
                ("백업 선택하기", "카드를 연결한 뒤 ‘PC 백업’에서 게임 이름을 검색하세요. 같은 게임이 여러 개라면 날짜를 확인하고 원하는 백업을 여세요."),
                ("저장 데이터 확인하기", "기존 저장 데이터를 교체할 때는 앱이 현재 게임을 먼저 PC에 백업합니다. 카드에 있는 공유 저장 데이터는 그대로 유지합니다."),
                ("복원 범위 확인하기", "‘게임과 저장 데이터 복원’을 누르세요. 파일 목록과 대상 드라이브를 확인한 뒤 같은 버튼을 다시 누르세요."),
            ),
            "같은 경로에 내용이 다른 게임 파일이 있으면 복원이 중단됩니다. 오류에 표시된 경로를 확인하고 카드의 게임도 따로 백업하세요.",
        ),
        "en": (
            "Restore a game",
            "Put a game and its saves back in their original locations on the card. The backup stays on your PC.",
            (
                ("Choose a backup", "Connect the card and search for the title in PC backups. If you see several copies, check the dates and open the one you want."),
                ("Check your saves", "Before replacing a save, the app backs up the current game to your PC. Shared saves already on the card stay as they are."),
                ("Review the files", "Click Restore game and saves. Check the files and destination drive, then click the same button again to confirm."),
            ),
            "Restoration stops if a different game file occupies the same path. Check the path in the error message and make a separate backup of the game on the card.",
        ),
        "zh": (
            "恢复游戏",
            "把备份中的游戏和存档放回卡上原来的位置。电脑上的备份会保留。",
            (
                ("选择备份", "连接存储卡，在「电脑备份」中搜索游戏名称。如果有多个副本，核对日期后打开需要的备份。"),
                ("确认存档处理方式", "替换存档前，应用会先把当前游戏备份到电脑。卡上已有的共享存档会原样保留。"),
                ("核对文件", "点击「恢复游戏和存档」。核对文件列表和目标驱动器，再次点击同一按钮确认。"),
            ),
            "如果同一路径下已有内容不同的游戏文件，恢复会停止。请检查错误提示中的路径，并单独备份卡上的游戏。",
        ),
        "ja": (
            "ゲームを復元",
            "バックアップしたゲームとセーブデータをカードの元の場所に戻します。PC のバックアップも残ります。",
            (
                ("バックアップを選ぶ", "カードを接続し、「PC バックアップ」でゲーム名を検索します。複数の候補がある場合は日時を確認し、戻したいものを開きます。"),
                ("セーブデータの扱いを確認する", "セーブデータを置き換える前に、現在のゲームが PC に自動でバックアップされます。カードにある共用セーブデータはそのまま残ります。"),
                ("対象ファイルを確認する", "「ゲームとセーブを復元」をクリックします。ファイル一覧と復元先のドライブを確認し、同じボタンをもう一度クリックします。"),
            ),
            "同じ場所に内容の異なるゲームファイルがあると復元は中止されます。エラーに表示されたパスを確認し、カード上のゲームも別途バックアップしてください。",
        ),
        "es": (
            "Restaurar un juego",
            "Devuelve el juego y sus partidas a sus ubicaciones originales en la tarjeta. La copia se conserva en el PC.",
            (
                ("Elige una copia", "Conecta la tarjeta y busca el título en Copias en el PC. Si hay varias copias, comprueba las fechas y abre la que quieras recuperar."),
                ("Revisa qué partidas se conservan", "Antes de sustituir una partida, la aplicación guarda una copia del juego actual en el PC. Las partidas compartidas que ya están en la tarjeta se conservan intactas."),
                ("Revisa los archivos", "Pulsa Restaurar juego y partidas. Comprueba la lista de archivos y la unidad de destino y vuelve a pulsar el mismo botón para confirmar."),
            ),
            "La restauración se detiene si ya hay un archivo de juego distinto en la misma ruta. Revisa la ruta del mensaje de error y haz una copia aparte del juego de la tarjeta.",
        ),
    },
}
