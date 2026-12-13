"""Connect a card, explore installed games and read activity in the Windows app."""

TOPICS = {
    "connect_card": {
        "ko": (
            "연결과 용량 확인",
            "매니저를 실행하면 PC에 연결된 Smart Pro의 microSD 카드를 자동으로 찾습니다.",
            (
                ("게임기 연결하기", "게임을 저장하고 종료한 뒤 본체에서 App → USB Storage를 열고 데이터 전송용 USB 케이블로 연결하세요. 카드 리더기를 쓰려면 본체의 전원을 끈 뒤 카드를 꺼내세요."),
                ("카드 선택하기", "자동으로 인식되지 않거나 카드가 여러 장이면 왼쪽의 ‘드라이브 선택’을 누르세요. Roms와 Emus 폴더가 함께 보이는 카드의 최상위 폴더를 선택하세요."),
                ("남은 용량 확인하기", "왼쪽에 ‘연결됨’이 표시되면 드라이브 문자와 남은 용량, 전체 용량을 확인하세요. 게임 검색이 끝나면 ‘게임 목록’에 표지가 나타납니다."),
                ("안전하게 분리하기", "전송이 모두 끝난 뒤 Windows에서 해당 드라이브를 안전하게 제거하세요. 분리해도 된다는 안내가 뜨면 케이블이나 카드를 빼세요."),
            ),
            "카드가 인식되려면 최상위 폴더에 Roms와 Emus가 모두 있고, RetroArch와 Imgs 중 하나 이상이 있어야 합니다.",
        ),
        "en": (
            "Connect your card",
            "When you open Manager, it looks for a Smart Pro microSD card connected to your PC.",
            (
                ("Connect the handheld", "Save and exit your game. Open App → USB Storage on the handheld and connect it with a USB data cable. To use a card reader instead, power off the handheld before removing the card."),
                ("Choose the card", "If the app finds several cards or misses yours, click “Select drive” in the sidebar. Choose the root of the card where you see Roms and Emus together."),
                ("Check free space", "Look for “Connected” in the sidebar. Check the drive letter, free space and total capacity. Once the scan finishes, open “Games” to see the covers."),
                ("Disconnect safely", "Wait for all transfers to finish, then eject the drive in Windows. Unplug the cable or remove the card when Windows says it’s safe."),
            ),
            "Manager recognizes cards with Roms and Emus at the top level, plus at least one of the folders RetroArch or Imgs.",
        ),
        "zh": (
            "连接与查看容量",
            "启动管理器后，应用会自动查找已连接到电脑的 Smart Pro microSD 卡。",
            (
                ("连接游戏机", "保存游戏并退出，在游戏机上打开 App → USB Storage，再用 USB 数据线连接电脑。如果使用读卡器，请先关机再取出存储卡。"),
                ("选择存储卡", "如果未自动识别存储卡，或同时连接了多张卡，请点击左侧的“选择驱动器”，选择能同时看到 Roms 和 Emus 文件夹的存储卡根目录。"),
                ("查看可用空间", "左侧显示“已连接”后，核对盘符、可用空间和总容量。扫描结束后，打开“游戏库”即可查看游戏封面。"),
                ("安全移除", "等待所有传输完成，在 Windows 中弹出相应的驱动器。看到可以安全移除的提示后，再拔线或取卡。"),
            ),
            "管理器识别存储卡时，会检查根目录下是否有 Roms 和 Emus 文件夹，以及 RetroArch 和 Imgs 中的至少一个。",
        ),
        "ja": (
            "接続と空き容量の確認",
            "アプリを起動すると、PC に接続された Smart Pro の microSD カードを自動で探します。",
            (
                ("本体を接続する", "ゲームをセーブして終了し、本体の App → USB Storage を開いて、データ転送用の USB ケーブルで PC とつなぎます。カードリーダーを使う場合は、本体の電源を切ってからカードを抜きます。"),
                ("カードを選ぶ", "カードを認識しない場合や複数枚接続している場合は、左の「ドライブを選択」をクリックします。Roms と Emus が並んでいるカードの最上位フォルダーを選びます。"),
                ("空き容量を確認する", "左に「接続済み」と表示されたら、ドライブ文字、空き容量、合計容量を確認します。読み込みが終わると「ゲーム一覧」にパッケージ画像が並びます。"),
                ("安全に取り外す", "転送がすべて終わったら、Windows で該当ドライブを取り出します。安全に取り外せることを確認してから、ケーブルやカードを抜きます。"),
            ),
            "カードの認識には、最上位に Roms と Emus の両方と、RetroArch または Imgs の少なくとも一方が必要です。",
        ),
        "es": (
            "Conectar la tarjeta",
            "Al abrir la aplicación, se busca automáticamente la tarjeta microSD de tu Smart Pro en el PC.",
            (
                ("Conecta la consola", "Guarda la partida y sal del juego. Abre App → USB Storage en la consola y conéctala al PC con un cable USB de datos. Si usas un lector, apaga la consola antes de sacar la tarjeta."),
                ("Elige la tarjeta", "Si la aplicación no detecta la tarjeta o hay varias conectadas, pulsa «Elegir unidad» en la barra lateral. Selecciona la raíz de la tarjeta, donde aparecen juntas las carpetas Roms y Emus."),
                ("Comprueba el espacio", "Cuando veas «Conectada», comprueba la letra de la unidad, el espacio libre y la capacidad total. Al terminar la lectura, abre «Juegos» para ver las carátulas."),
                ("Desconecta la consola", "Espera a que terminen todas las transferencias y expulsa la unidad en Windows. Cuando el sistema indique que es seguro, desconecta el cable o retira la tarjeta."),
            ),
            "Comprueba que Roms y Emus estén en la raíz de la tarjeta. También debe estar allí al menos una de las carpetas RetroArch o Imgs.",
        ),
    },
    "find_game": {
        "ko": (
            "게임 찾기",
            "‘게임 목록’에서 제목의 일부만 입력하거나 용량이 큰 게임부터 살펴보세요.",
            (
                ("이름으로 검색하기", "Ctrl+F를 누르고 게임 제목이나 파일명의 일부를 입력하세요. 화면 위 숫자는 조건에 맞는 게임 수입니다."),
                ("기종과 정렬 순서 고르기", "‘모든 기종’에서 원하는 기종을 고르세요. ‘이름순’을 ‘큰 용량순’으로 바꾸면 공간을 많이 차지하는 게임이 먼저 나옵니다."),
                ("상세 정보 열기", "표지를 눌러 기종과 용량, 연결된 저장 데이터와 파일 목록을 확인하세요. 파일명에 마우스를 올리면 카드 안의 경로가 표시됩니다."),
            ),
            "검색 결과가 없으면 ‘검색 조건 초기화’를 누르세요. 검색어와 기종 필터가 함께 해제됩니다.",
        ),
        "en": (
            "Find a game",
            "Open “Games” to look up a title or find out which games take up the most space.",
            (
                ("Search by name", "Press Ctrl+F and type part of the title or filename. The number at the top shows how many games match."),
                ("Filter and sort", "Choose a system from “All systems”. Switch “By name” to “Largest first” to see the biggest games at the top."),
                ("Check the files", "Click a cover to see the system, size, detected saves and file list. Hover over a filename to see its path on the card."),
            ),
            "If nothing matches, click “Clear filters” to clear the search and show all systems again.",
        ),
        "zh": (
            "查找游戏",
            "在“游戏库”中可以按名称查找游戏，也可以先看哪些游戏最占空间。",
            (
                ("按名称搜索", "按 Ctrl+F，输入游戏名或文件名的一部分。顶部的数字表示符合条件的游戏数量。"),
                ("筛选平台并排序", "在“全部平台”中选择目标平台。将“按名称”切换为“从大到小”，占用空间最多的游戏会排在前面。"),
                ("查看文件", "点击封面，查看平台、游戏大小、识别到的存档和文件列表。将鼠标悬停在文件名上即可查看文件在卡上的路径。"),
            ),
            "没有匹配结果时，点击“清除筛选条件”即可清空搜索框并重新显示全部平台的游戏。",
        ),
        "ja": (
            "ゲームを探す",
            "「ゲーム一覧」でタイトルを検索したり、容量の大きなゲームから順に確認したりできます。",
            (
                ("名前で検索する", "Ctrl+F を押し、タイトルかファイル名の一部を入力します。上部の数字は条件に一致したゲームの本数です。"),
                ("機種と並び順を選ぶ", "「すべての機種」から目的の機種を選びます。「名前順」を「容量が大きい順」に変えると、容量の大きなゲームから順に並びます。"),
                ("ファイルを確認する", "画像をクリックすると、機種や容量、検出されたセーブデータ、ファイル一覧が表示されます。ファイル名にマウスを合わせるとカード上のパスを確認できます。"),
            ),
            "該当するゲームがない場合は「絞り込みを解除」をクリックすると、検索語と機種の指定を両方クリアできます。",
        ),
        "es": (
            "Buscar un juego",
            "Abre «Juegos» para buscar un título o ver qué juegos ocupan más espacio.",
            (
                ("Busca por nombre", "Pulsa Ctrl+F y escribe parte del título o del nombre del archivo. El número de arriba indica cuántos juegos coinciden."),
                ("Filtra y ordena", "Elige una plataforma en «Todas las plataformas». Cambia «Nombre» por «Mayor tamaño» para ver primero los juegos que más ocupan."),
                ("Revisa los archivos", "Pulsa la carátula para ver la plataforma, el tamaño, las partidas detectadas y la lista de archivos. Pasa el puntero sobre un nombre para ver la ruta del archivo en la tarjeta."),
            ),
            "Si no hay coincidencias, pulsa «Quitar filtros» para borrar la búsqueda y volver a ver todas las plataformas.",
        ),
    },
    "by_emulator": {
        "ko": (
            "에뮬레이터별로 보기",
            "‘에뮬레이터’에서 각 에뮬레이터가 어떤 기종의 게임을 실행하는지 확인할 수 있습니다.",
            (
                ("에뮬레이터로 찾기", "‘에뮬레이터별’을 선택하고 이름을 검색하세요. 항목을 누르면 해당 에뮬레이터를 기본으로 사용하는 게임이 표시됩니다."),
                ("기종별로 나누기", "왼쪽 위의 뒤로 가기 화살표를 누르고 ‘기종별’을 선택하세요. 같은 에뮬레이터를 쓰는 기종도 각각 살펴볼 수 있습니다."),
                ("ⓘ로 설명 보기", "항목 오른쪽의 ⓘ를 누르세요. 기종 설명과 게임 폴더, 카드에서 확인한 실행 옵션과 파일 형식을 볼 수 있습니다."),
            ),
            "분류는 카드의 기본 설정을 따릅니다. 게임기에서 특정 게임에 따로 지정한 에뮬레이터와 다를 수 있습니다.",
        ),
        "en": (
            "Browse by emulator",
            "Open “Emulators” to see which systems each emulator supports and find their games.",
            (
                ("Find an emulator", "Select “By emulator” and search by name. Click a tile to see the games that use that emulator by default."),
                ("Separate the systems", "Use the back arrow at the top left, then choose “By system”. This separates systems even when they share an emulator."),
                ("Open the ⓘ panel", "Click ⓘ on a tile for a description of the system, its game folder and any launch options and file types the app found on the card."),
            ),
            "Groups follow the card’s default settings. You may have chosen a different emulator for a specific game on the handheld.",
        ),
        "zh": (
            "按模拟器浏览",
            "打开“模拟器”，了解每个模拟器支持哪些平台，并查看对应的游戏。",
            (
                ("查找模拟器", "选择“按模拟器”，输入名称进行搜索。点击相应条目，即可看到默认使用该模拟器的游戏。"),
                ("按平台区分", "点击左上角的返回箭头，再选择“按平台”。即使多个平台共用一个模拟器，也能分别查看各平台的游戏。"),
                ("点击 ⓘ 查看详情", "点击条目右侧的 ⓘ，查看平台介绍、游戏文件夹，以及从存储卡中读取到的启动选项和文件格式。"),
            ),
            "应用按存储卡上的默认设置分类。如果你在游戏机上为某款游戏单独指定了模拟器，实际使用的模拟器可能与这里显示的不同。",
        ),
        "ja": (
            "エミュレーター別に見る",
            "「エミュレーター」で、各エミュレーターの対応機種とゲームを確認できます。",
            (
                ("エミュレーターを探す", "「エミュレーター別」を選び、名前を検索します。項目をクリックすると、そのエミュレーターが標準で使われるゲームが表示されます。"),
                ("機種ごとに分ける", "左上の戻る矢印をクリックし、「機種別」を選びます。同じエミュレーターを使う機種も個別に確認できます。"),
                ("ⓘ で詳細を見る", "各項目の右側にある ⓘ をクリックします。機種の説明やゲームフォルダーのほか、カードから読み取れた起動方法やファイル形式が表示されます。"),
            ),
            "分類にはカードの標準設定を使います。本体でゲームごとに指定したエミュレーターとは異なる場合があります。",
        ),
        "es": (
            "Buscar por emulador",
            "Abre «Emuladores» para ver qué plataformas admite cada emulador y encontrar sus juegos.",
            (
                ("Busca un emulador", "Selecciona «Por emulador» y busca por nombre. Pulsa una ficha para ver los juegos que usan ese emulador de forma predeterminada."),
                ("Separa las plataformas", "Pulsa la flecha de regreso de arriba a la izquierda y elige «Por plataforma». Así puedes consultar cada plataforma por separado aunque varias usen el mismo emulador."),
                ("Consulta los detalles", "Pulsa ⓘ en la ficha para ver la descripción de la plataforma, la carpeta de juegos y las opciones de inicio y formatos que la aplicación haya detectado en la tarjeta."),
            ),
            "La agrupación sigue los ajustes predeterminados de la tarjeta. Puede que hayas elegido otro emulador para un juego concreto en la consola.",
        ),
    },
    "history": {
        "ko": (
            "플레이 기록 읽기",
            "‘대시보드’에서 현재 카드에 설치된 게임의 기록을 살펴보세요. 목록에서 게임을 누르면 상세 정보가 열립니다.",
            (
                ("플레이 시간", "RetroArch가 시간을 기록한 게임만 표시합니다. 일시 정지한 시간도 포함될 수 있습니다."),
                ("실행 횟수", "카드와 이 PC에서 확인한 최소 횟수입니다. 두 번의 연결 사이에 여러 번 실행해도 한 번으로 집계될 수 있습니다."),
                ("최근 실행", "게임기의 최근 목록이 먼저 나오고, 나머지 게임은 에뮬레이터별로 표시됩니다."),
                ("최근 추가", "카드에 게임 파일이 생성된 날짜를 기준으로 정렬합니다. 복원하거나 다시 복사한 게임도 포함됩니다."),
            ),
            "다시 연결하거나 F5를 눌러 기록을 갱신하세요. 기록이 예상과 다르면 ‘집계 기준’을 확인하세요.",
        ),
        "en": (
            "Read your play history",
            "Open “Dashboard” for records of games currently on the card. Click any game in a list to open its details.",
            (
                ("Play time", "Only games with time logged by RetroArch appear here. The total may include time spent on pause."),
                ("Launches", "These are minimum counts confirmed on the card and this PC. Several sessions between scans may count as one."),
                ("Recently played", "The handheld’s recent list comes first. The remaining games are grouped by emulator."),
                ("Recently added", "Games are sorted by the date their files were created on the card. Restored or recopied games can appear here too."),
            ),
            "Reconnect the card or press F5 to refresh. If the numbers look unexpected, open “How it works” for details.",
        ),
        "zh": (
            "查看游玩记录",
            "打开“数据看板”，查看当前卡上已安装游戏的记录。点击列表中的游戏可查看详情。",
            (
                ("游玩时长", "这里只显示 RetroArch 记录了时长的游戏。累计时长可能包含暂停时间。"),
                ("启动次数", "这里显示的是根据存储卡和本机记录能确认的最低次数。两次扫描之间多次启动同一游戏，可能只计为一次。"),
                ("最近游玩", "先显示游戏机上的最近游玩列表，其余游戏按模拟器分组显示。"),
                ("最近添加", "按游戏文件在存储卡上的创建日期排序。恢复或重新复制的游戏也可能出现在这里。"),
            ),
            "重新连接存储卡或按 F5 可刷新记录。如果数据与预期不符，请查看“统计说明”。",
        ),
        "ja": (
            "プレイ履歴を見る",
            "「ダッシュボード」では、現在カードに入っているゲームの記録を確認できます。一覧のゲームをクリックすると詳細が開きます。",
            (
                ("プレイ時間", "RetroArch が時間を記録したゲームのみ表示されます。一時停止中の時間も含まれる場合があります。"),
                ("起動回数", "カードとこの PC で確認できた最少回数です。前回の読み込みから何度か起動していても、1 回と数えることがあります。"),
                ("最近プレイ", "本体の履歴を先に表示し、残りのゲームはエミュレーター別に表示します。"),
                ("最近追加", "カード上でゲームファイルが作成された日時順に並びます。復元したゲームやコピーし直したゲームも含まれます。"),
            ),
            "再接続するか F5 を押すと記録が更新されます。数値が予想と違う場合は「集計方法」を確認してください。",
        ),
        "es": (
            "Historial de juego",
            "Abre «Panel de actividad» para ver el historial de los juegos que siguen en la tarjeta. Pulsa un juego de la lista para ver sus detalles.",
            (
                ("Tiempo de juego", "Solo aparecen juegos con tiempos registrados por RetroArch. El total puede incluir las pausas."),
                ("Inicios", "Se muestra el mínimo de inicios comprobados en la tarjeta y en este PC. Varias sesiones entre dos lecturas pueden contar como una sola."),
                ("Recientes", "Primero aparece el historial de la consola. Los demás juegos se agrupan por emulador."),
                ("Añadidos", "Los juegos se ordenan por la fecha de creación del archivo en la tarjeta. También pueden aparecer juegos restaurados o copiados de nuevo."),
            ),
            "Vuelve a conectar la tarjeta o pulsa F5 para actualizar los datos. Si las cifras te sorprenden, consulta «Cómo se calcula».",
        ),
    },
}
