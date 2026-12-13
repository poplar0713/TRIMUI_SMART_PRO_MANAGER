"""Offline walkthroughs for the manager's library, storage and save tools."""

TOPICS = {
    "tools_overview": {
        "ko": (
            "관리 도구 둘러보기",
            "왼쪽의 ‘관리 도구’를 열어 보세요. 카드 읽기가 끝나면 게임과 저장 데이터를 관리할 수 있습니다.",
            (
                ("게임 정리", "‘내 컬렉션’에서 여러 게임을 한 목록에 모으세요. 빈 표지를 채우려면 ‘표지 찾기’를 여세요."),
                ("공간과 세이브 관리", "‘저장 공간 관리’에서 중복 게임을 찾거나 새 카드로 옮길 수 있습니다. 이전 세이브를 찾으려면 ‘세이브 이력’을 여세요."),
                ("기기 연결", "‘기기와 펌웨어’에서 버전을 비교하세요. 게임기에서 SFTP를 사용할 수 있다면 ‘Wi-Fi 전송’으로 파일을 주고받을 수 있습니다."),
            ),
            "일부 도구가 비활성화되어 있다면 화면 아래의 연결 상태와 안내를 확인하세요.",
        ),
        "en": (
            "A tour of Tools",
            "Open Tools on the left. Once the card scan finishes, you can manage games and saves.",
            (
                ("Organize games", "Group several games in My collections. Open Find artwork to fill gaps in the cover grid."),
                ("Manage space and saves", "Use Storage to check for duplicates or move to a new card. Open Save history to find earlier versions of a save."),
                ("Connect your handheld", "Compare versions in Device & firmware. If your handheld supports SFTP, use Wi-Fi transfer to exchange files."),
            ),
            "If a tool is unavailable, check the connection status and the message at the bottom of the screen.",
        ),
        "zh": (
            "认识管理工具",
            "在左侧打开「管理工具」。存储卡扫描完成后，就可以管理游戏和存档。",
            (
                ("整理游戏", "用「我的合集」把多款游戏放进同一个列表。要补齐缺失的封面，请打开「查找封面」。"),
                ("管理空间和存档", "在「存储管理」中查找重复游戏或迁移到新卡。要找回以前的存档，请打开「存档历史」。"),
                ("连接掌机", "在「设备与固件」中比较版本。如果掌机支持 SFTP，还可以用「Wi-Fi 传输」收发文件。"),
            ),
            "如果某个工具不可用，请查看连接状态和页面底部的提示。",
        ),
        "ja": (
            "管理ツールの使い方",
            "左側の「管理ツール」を開きます。カードの読み込みが終わると、ゲームやセーブデータを管理できます。",
            (
                ("ゲームの整理", "「マイコレクション」で複数のゲームをまとめます。画像がないときは「カバーを探す」を開きます。"),
                ("容量とセーブの管理", "「ストレージ管理」で重複を調べたり、新しいカードに移行したりできます。以前のセーブは「セーブ履歴」で探せます。"),
                ("本体との接続", "「本体とファームウェア」でバージョンを比べます。本体で SFTP が使える場合は「Wi-Fi 転送」でファイルをやり取りできます。"),
            ),
            "使えないツールがあるときは、接続状態と画面下部の案内を確認してください。",
        ),
        "es": (
            "Herramientas",
            "Abre Herramientas a la izquierda. Cuando termine la lectura de la tarjeta, podrás gestionar los juegos y las partidas.",
            (
                ("Organiza tus juegos", "Agrupa varios juegos en Mis colecciones. Usa Buscar portadas para completar las que faltan."),
                ("Gestiona el espacio y las partidas", "Abre Almacenamiento para buscar duplicados o cambiar de tarjeta. En Historial de partidas puedes recuperar versiones anteriores."),
                ("Conecta la consola", "Compara versiones en Consola y firmware. Si la consola admite SFTP, usa Transferencia Wi-Fi para enviar o recibir archivos."),
            ),
            "Si una herramienta no está disponible, comprueba la conexión y lee el aviso al pie de la pantalla.",
        ),
    },
    "game_notes": {
        "ko": (
            "즐겨찾기와 게임 메모",
            "‘게임 목록’에서 ‘전체 게임’을 눌러 즐겨찾기, 최근 플레이한 게임, 클리어한 게임이나 컬렉션을 골라 보세요.",
            (
                ("기록 남기기", "게임을 눌러 ‘게임 메모’를 여세요. 표시 이름, 별점, 클리어 여부와 진도를 입력한 뒤 ‘PC에 저장’을 누르세요."),
                ("즐겨찾기 구분하기", "목록에는 게임기와 PC에서 별을 표시한 게임이 함께 나옵니다. 메모에서 PC의 별을 해제해도 게임기의 즐겨찾기는 유지됩니다."),
                ("컬렉션 만들기", "‘관리 도구’의 ‘내 컬렉션’에서 ‘새 컬렉션’을 누르세요. 이름을 정하고 게임을 여러 개 선택한 뒤 ‘PC에 저장’을 누르세요."),
                ("플레이 변화 보기", "‘대시보드’의 ‘기간별 통계’에서 기간을 선택하세요. 이 PC에서 처음 집계한 이후 플레이 시간과 실행 횟수가 얼마나 늘었는지 보여 줍니다."),
            ),
            "통계의 날짜는 PC에서 변화를 확인한 날입니다. 실제로 게임을 한 날과 다를 수 있습니다. 표시 이름을 바꿔도 원본 파일명은 유지됩니다.",
        ),
        "en": (
            "Favorites and notes",
            "In Games, open All games to filter by favorites, recent activity, completed games or a collection.",
            (
                ("Keep notes", "Select a game and open Game notes. Enter a display name, rating, completion status or progress notes, then choose Save on PC."),
                ("Check your stars", "Favorites includes stars from both the handheld and this PC. Clearing a PC star in Game notes leaves the handheld’s favorites intact."),
                ("Make a collection", "In Tools, open My collections and select New collection. Name the list, check several games and choose Save on PC."),
                ("Review your progress", "Open Trends in Dashboard and choose a period. It shows increases in play time and launches since the first scan on this PC."),
            ),
            "Dates show when the PC detected changes. You may have played earlier. A display name leaves the original filename intact.",
        ),
        "zh": (
            "收藏和游戏笔记",
            "在「游戏库」中打开「全部游戏」菜单，筛选收藏、最近玩过的游戏、已通关的游戏或自建合集。",
            (
                ("记录进度", "选择游戏并打开「游戏笔记」。填写显示名称、评分、通关状态或游戏进度，再点「保存到电脑」。"),
                ("区分收藏来源", "「收藏」会同时显示掌机和电脑上标星的游戏。在笔记中取消电脑上的星标，掌机上的收藏仍会保留。"),
                ("创建合集", "在「管理工具」的「我的合集」中点「新建合集」。输入名称，勾选多款游戏，再点「保存到电脑」。"),
                ("查看游玩变化", "在「数据看板」的「时段统计」中选择时间范围，查看这台电脑首次扫描后检测到的游玩时长和启动次数增量。"),
            ),
            "统计日期是电脑检测到变化的日期，实际游玩时间可能更早。更改显示名称不会改变原文件名。",
        ),
        "ja": (
            "お気に入りとメモ",
            "「ゲーム一覧」の「すべてのゲーム」から、お気に入り、最近遊んだゲーム、クリア済み、コレクションなどで絞り込めます。",
            (
                ("進み具合を記録する", "ゲームを選び「ゲームメモ」を開きます。表示名、評価、クリア状況や進み具合を入力し、「PC に保存」を押します。"),
                ("星印の意味を確認する", "「お気に入り」には本体と PC の両方の登録が表示されます。メモで PC の星を外しても本体の登録は残ります。"),
                ("コレクションを作る", "「管理ツール」の「マイコレクション」で「新規作成」を選びます。名前を付け、複数のゲームを選んで「PC に保存」を押します。"),
                ("プレイの変化を見る", "「ダッシュボード」の「期間別」で期間を選ぶと、この PC での初回集計後に増えたプレイ時間と起動回数がわかります。"),
            ),
            "集計日は PC が変化を検出した日で、実際に遊んだ日とは異なる場合があります。表示名を変えても元のファイル名は変わりません。",
        ),
        "es": (
            "Favoritos y notas",
            "En Juegos, abre Todos los juegos para filtrar por favoritos, actividad reciente, juegos completados o una colección.",
            (
                ("Anota tus avances", "Elige un juego y abre Notas del juego. Cambia el nombre visible, puntúa el juego, márcalo como completado o añade una nota. Pulsa Guardar en el PC."),
                ("Distingue los favoritos", "Favoritos reúne las estrellas de la consola y las del PC. Si quitas la estrella del PC en las notas, se conserva la de la consola."),
                ("Crea una colección", "En Herramientas, abre Mis colecciones y pulsa Nueva colección. Ponle nombre, marca varios juegos y pulsa Guardar en el PC."),
                ("Consulta tus avances", "En Panel de actividad, abre Por periodo y elige un intervalo. Verás cuánto han aumentado el tiempo de juego y las ejecuciones desde el primer análisis en este PC."),
            ),
            "La fecha indica cuándo detectó el PC los cambios. Es posible que jugaras antes. El nombre visible conserva el nombre original del archivo.",
        ),
    },
    "find_art": {
        "ko": (
            "빠진 표지 채우기",
            "‘관리 도구’의 ‘표지 찾기’를 열면 카드에서 이름이 비슷한 이미지를 먼저 찾습니다. 게임 상세 화면에서도 시작할 수 있습니다.",
            (
                ("후보 확인", "게임을 눌러 미리보기를 확인하세요. ‘PC에서 선택’으로 직접 고른 이미지도 사용할 수 있습니다."),
                ("인터넷 검색", "기종과 이미지 종류를 고르고 ‘Libretro 검색’을 누르세요. GitHub에서 목록을 받아 비교하고 미리 보거나 저장할 때 이미지를 내려받습니다."),
                ("버전과 표지 선택", "후보가 여러 장이면 미리보기 아래에서 고르세요. 게임의 지역과 버전을 확인하고 개별 항목이나 표시된 후보 전체를 선택하세요."),
                ("카드에 저장", "‘선택한 표지 저장’을 누르고 파일 목록을 확인하세요. 기존 파일은 보존하고 새 표지를 PNG로 추가합니다."),
            ),
            "이미지는 최대 12 MiB, 3,200만 화소까지 열 수 있습니다. 저장할 때 원본 비율을 유지하며 최대 540 × 400으로 줄입니다.",
        ),
        "en": (
            "Fill in missing covers",
            "Open Find artwork in Tools to look for similar filenames on the card first. You can also start from a game’s details.",
            (
                ("Preview a match", "Select a game to see its suggested cover. Choose from PC lets you pick your own image."),
                ("Search online", "Choose a system and image type, then select Search Libretro. The app fetches an index from GitHub and downloads images when you preview or save them."),
                ("Check the edition", "If you have several options, use the menu below the preview. Check the region and edition, then select individual covers or all visible matches."),
                ("Add covers to the card", "Choose Save selected and review the files. The app adds PNG images and keeps existing files intact."),
            ),
            "Images can be up to 12 MiB and 32 megapixels. Saved covers fit within 540 × 400 pixels and keep their proportions.",
        ),
        "zh": (
            "补齐游戏封面",
            "在「管理工具」中打开「查找封面」，先查找卡上文件名相似的图片。也可以从游戏详情进入。",
            (
                ("预览候选图片", "选择游戏查看推荐封面。也可以用「从电脑选择」指定自己的图片。"),
                ("在线搜索", "选择平台和图片类型，点击「搜索 Libretro」。应用会从 GitHub 获取目录，在预览或保存时下载对应图片。"),
                ("确认版本", "如果有多个候选项，可在预览图下方切换。核对游戏地区和版本，再逐个勾选或全选当前匹配项。"),
                ("保存到卡上", "点击「保存所选封面」，核对文件列表。新封面将以 PNG 格式添加，已有文件会保留。"),
            ),
            "图片不能超过 12 MiB 或 3200 万像素。保存时会保持比例，尺寸最大为 540 × 400 像素。",
        ),
        "ja": (
            "カバーを追加する",
            "「管理ツール」で「カバーを探す」を開くと、まずカード内で名前の似た画像を探します。ゲームの詳細からも開けます。",
            (
                ("候補を確認する", "ゲームを選ぶと候補の画像が表示されます。「PC から選択」で手持ちの画像も指定できます。"),
                ("オンラインで探す", "機種と画像の種類を選び、「Libretro で検索」を押します。GitHub から一覧を取得し、プレビュー時や保存時に画像をダウンロードします。"),
                ("版を確かめる", "候補が複数あれば画像下のメニューで切り替えます。地域やバージョンを確認し、個別に選ぶか表示中の候補をすべて選びます。"),
                ("カードに追加する", "「選択したカバーを保存」を押して一覧を確認します。既存のファイルを残し、新しい画像を PNG で追加します。"),
            ),
            "画像の上限は 12 MiB、3,200 万画素です。縦横比を保ったまま最大 540 × 400 ピクセルに収めて保存します。",
        ),
        "es": (
            "Completar portadas",
            "Abre Buscar portadas en Herramientas para buscar primero nombres similares en la tarjeta. También puedes empezar desde la ficha del juego.",
            (
                ("Revisa la sugerencia", "Selecciona un juego para ver la portada propuesta. Con Elegir del PC puedes usar tu propia imagen."),
                ("Busca en línea", "Elige la plataforma y el tipo de imagen y pulsa Buscar en Libretro. La aplicación obtiene el catálogo de GitHub y descarga las imágenes al verlas o guardarlas."),
                ("Comprueba la edición", "Si hay varias opciones, usa el menú bajo la imagen. Comprueba la región y la edición, y marca una a una las portadas o todas las sugerencias visibles."),
                ("Guarda las portadas", "Pulsa Guardar selección y revisa los archivos. Se añaden imágenes PNG y se conservan los archivos existentes."),
            ),
            "El límite es de 12 MiB y 32 megapíxeles por imagen. Las portadas se ajustan a un máximo de 540 × 400 píxeles sin cambiar las proporciones.",
        ),
    },
    "manage_card": {
        "ko": (
            "저장 공간과 카드 이전",
            "‘관리 도구’에서 ‘저장 공간 관리’를 여세요. 용량을 확보하거나 파일을 점검하고, 더 큰 SD 카드로 옮길 수 있습니다.",
            (
                ("공간 확보", "게임을 선택해 확보 예상 용량을 보고 ‘백업 목록 확인’을 누르세요. 승인하면 PC 백업을 검증한 뒤 기기에서 제거합니다. 즐겨찾기는 후보에서 제외하며 공유 파일은 남겨 둡니다."),
                ("라이브러리 진단", "‘검사 시작’을 누르면 중복 파일, ZIP 손상, 디스크 연결 오류와 빠진 표지 등을 확인합니다. 같은 게임이라도 세이브가 다를 수 있으니 결과를 살펴보세요."),
                ("SD 카드 이전", "새 카드의 비어 있는 최상위 폴더나 PC의 빈 폴더를 선택하세요. 출발지와 목적지를 확인하고 ‘복사 및 검증’을 누르세요."),
            ),
            "카드 이전은 숨김 파일과 설정을 포함한 파일 복사입니다. 원본을 보존하며 포맷이나 파티션 복제는 하지 않습니다. 새 카드를 게임기에서 확인할 때까지 원본을 보관하세요.",
        ),
        "en": (
            "Space and card copies",
            "Open Storage in Tools to free up space, inspect files or move to a larger SD card.",
            (
                ("Free up space", "Select games, check the estimated gain and choose Review selection. Once approved, PC backups are verified before removal from the handheld. Favorites stay off the list and shared files stay on the card."),
                ("Check the library", "In Library check, select Run check to find duplicates, damaged ZIP files, broken disc links and missing covers. Check the results carefully. Identical games may have different saves."),
                ("Copy the SD card", "Choose the empty root of a new card or an empty folder on your PC. Check the source and destination, then select Copy and verify."),
            ),
            "The copy includes hidden files and settings. It preserves the source, skips formatting and leaves partitions unchanged. Keep the original until you have tested the new card on the handheld.",
        ),
        "zh": (
            "管理空间和迁移卡",
            "从「管理工具」打开「存储管理」，腾出空间、检查文件或换用容量更大的 SD 卡。",
            (
                ("腾出空间", "勾选游戏，查看预计释放的空间，再点「核对所选游戏」。确认后，应用会先校验电脑备份，再从掌机移除游戏。收藏的游戏不会列入候选，共享文件会保留。"),
                ("检查游戏库", "在「游戏库检查」中点「开始检查」，查找重复文件、损坏的 ZIP、失效的光盘引用和缺失的封面。相同游戏的存档可能不同，请仔细核对。"),
                ("迁移 SD 卡", "选择新卡的空白根目录或电脑上的空文件夹，确认来源和目标，再点「复制并校验」。"),
            ),
            "复制包括隐藏文件和设置，会保留原卡内容，不会格式化或克隆分区。在掌机上测试新卡之前，请保管好原卡。",
        ),
        "ja": (
            "空き容量とカード移行",
            "「管理ツール」の「ストレージ管理」で、空き容量の確保やファイルの点検、大容量の SD カードへの移行ができます。",
            (
                ("空きを増やす", "ゲームを選び、増える容量を見て「選択内容を確認」を押します。承認すると PC のバックアップを検証してから本体のゲームを削除します。お気に入りは候補から外れ、共用ファイルは本体に残ります。"),
                ("ライブラリを点検する", "「ライブラリの点検」で「点検を開始」を押すと、重複や ZIP の破損、ディスクの参照切れ、カバーの不足などがわかります。同じゲームでもセーブは異なる場合があります。"),
                ("SD カードを移行する", "空の新しいカードのルートか PC の空フォルダーを指定します。コピー元と保存先を確認し、「コピーして検証」を押します。"),
            ),
            "隠しファイルや設定もコピーします。元のカードはそのまま残し、フォーマットやパーティションの複製は行いません。新しいカードを本体で試すまで元のカードを保管してください。",
        ),
        "es": (
            "Espacio y tarjetas",
            "Abre Almacenamiento en Herramientas para liberar espacio, revisar los archivos o cambiar a una tarjeta SD de mayor capacidad.",
            (
                ("Libera espacio", "Marca juegos, consulta el espacio estimado y pulsa Revisar selección. Al confirmar, se verifican las copias del PC antes de retirar los juegos. Se excluyen los favoritos y se conservan los archivos compartidos."),
                ("Revisa la biblioteca", "En Revisar biblioteca, pulsa Iniciar revisión para buscar duplicados, ZIP dañados, referencias de disco rotas y portadas que faltan. Dos juegos idénticos pueden tener partidas distintas."),
                ("Copia la tarjeta SD", "Elige la raíz de una tarjeta nueva y vacía o una carpeta vacía del PC. Comprueba el origen y el destino y pulsa Copiar y verificar."),
            ),
            "La copia incluye los archivos ocultos y los ajustes. Se conserva el original sin formatear ni clonar particiones. Guarda la tarjeta original hasta probar la nueva en la consola.",
        ),
    },
    "save_history": {
        "ko": (
            "세이브 이력과 복원",
            "‘관리 도구’의 ‘세이브 이력’에서는 게임과 연결된 저장 파일을 PC에 버전별로 보관할 수 있습니다.",
            (
                ("카드별 자동 백업", "이 카드를 연결할 때 변경된 세이브를 백업하도록 설정하세요. 지금 상태도 남기려면 ‘지금 백업’을 누르세요. 다른 카드는 따로 설정해야 합니다."),
                ("이전 버전 복원", "게임이나 파일 이름으로 검색하고 날짜와 슬롯을 확인하세요. ‘저장 데이터만 복원’은 설치된 게임 파일의 해시가 같고 기존 슬롯도 일치할 때 사용할 수 있습니다."),
                ("PC에 따로 보관", "공유 세이브는 ‘파일로 내보내기’로만 꺼낼 수 있습니다. 기존 파일과 겹치지 않도록 PC에서 새 이름을 지정하세요."),
            ),
            "게임 파일도 보관하려면 게임 상세 화면에서 ‘PC에 백업’을 사용하세요. 백업 폴더를 바꾼 경우 원래 폴더를 다시 선택하면 이전 이력을 볼 수 있습니다.",
        ),
        "en": (
            "Save history",
            "Open Save history in Tools to keep versions of files linked to your games in the PC backup folder.",
            (
                ("Enable backups for this card", "Turn on backups of changed saves when this card connects. Use Back up now to capture your current saves. Enable the setting separately for each card."),
                ("Restore an earlier version", "Search by game or filename and check the date and slot. To use “Restore saves only”, the installed game file must have the same hash and the original slot must still exist."),
                ("Keep a separate PC copy", "Shared saves are available through Export file only. Choose a new filename on your PC to keep existing files intact."),
            ),
            "To keep the game itself, choose Back up to PC in the game details. If you change the backup folder, select the old folder again to see its history.",
        ),
        "zh": (
            "存档历史与恢复",
            "打开「管理工具」中的「存档历史」，将与游戏关联的存档按版本保存在电脑的备份文件夹中。",
            (
                ("为这张卡开启自动备份", "勾选连接此卡时备份有变化的存档。要保留当前进度，可点「立即备份」。每张卡需单独设置。"),
                ("恢复旧版本", "按游戏名或文件名搜索，核对日期和槽位。只有已安装的游戏文件哈希值一致且原槽位仍在时，才能使用「仅恢复存档」。"),
                ("另存到电脑", "共享存档只能通过「导出文件」另存。请在电脑上使用新文件名，避免与现有文件冲突。"),
            ),
            "要保留游戏文件本身，请在游戏详情中点「备份到电脑」。如果更改了备份文件夹，重新选择原文件夹即可查看以前的记录。",
        ),
        "ja": (
            "セーブ履歴と復元",
            "「管理ツール」の「セーブ履歴」で、ゲームに紐づくセーブを PC のバックアップ先に世代別に保管できます。",
            (
                ("カードごとに設定する", "このカードの接続時に変更されたセーブをバックアップする設定を有効にします。現在の状態も残すには「今すぐバックアップ」を押します。別のカードは個別に設定します。"),
                ("以前のセーブに戻す", "ゲーム名やファイル名で検索し、日時とスロットを確認します。「セーブのみ復元」は、本体のゲームファイルのハッシュが一致し、元のスロットが残っている場合に使えます。"),
                ("PC に別途保管する", "共用セーブは「書き出す」でのみ取り出せます。PC で既存のファイルと重ならない名前を指定します。"),
            ),
            "ゲーム本体も保管するには詳細画面で「PC にバックアップ」を選びます。バックアップ先を変えた場合は、元のフォルダーを選び直すと以前の履歴が見られます。",
        ),
        "es": (
            "Historial de partidas",
            "Abre Historial de partidas en Herramientas para guardar versiones de las partidas asociadas a tus juegos en la carpeta de copias del PC.",
            (
                ("Activa las copias para esta tarjeta", "Marca la opción de copiar partidas modificadas al conectar esta tarjeta. Pulsa Copiar ahora para guardar el progreso actual. Configura cada tarjeta por separado."),
                ("Recupera una versión anterior", "Busca por juego o archivo y comprueba la fecha y la ranura. Para usar Restaurar solo partidas, el archivo del juego instalado debe tener el mismo hash y debe existir la ranura original."),
                ("Guarda otra copia en el PC", "Las partidas compartidas solo se pueden recuperar con Exportar archivo. Elige un nombre nuevo en el PC para conservar los archivos existentes."),
            ),
            "Para guardar también el juego, pulsa Crear copia en el PC en su ficha. Si cambias la carpeta de copias, vuelve a elegir la anterior para ver su historial.",
        ),
    },
}
