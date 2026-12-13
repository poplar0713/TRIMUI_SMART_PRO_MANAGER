"""First steps on the TG5040 with stock firmware. Button labels match the device."""

TOPICS = {
    "start": {
        "ko": (
            "첫 게임 시작하기",
            "순정 펌웨어 기준입니다. 게임이 들어 있는 microSD 카드와 본체를 준비하세요.",
            (
                ("전원 켜기", "전원이 꺼진 상태에서 카드를 TF 슬롯에 넣으세요. 윗면의 POWER를 약 3초간 누르고 로고가 뜨면 손을 떼세요."),
                ("기종과 게임 고르기", "홈에서 L1 또는 R1으로 Game 탭을 여세요. 십자키로 기종을 골라 A를 누르고, 게임 제목을 고른 뒤 다시 A를 누르세요."),
                ("게임 시작하기", "타이틀 화면에서 START 또는 화면에 표시된 버튼을 누르세요."),
                ("홈으로 돌아가기", "게임 안에서 진행 상황을 저장하세요. MENU를 누르고 Exit 또는 Quit을 선택하면 게임 목록으로 돌아갑니다."),
            ),
            "기종이 보이지 않으면 Game 탭에서 MENU → Edit를 여세요. 표시할 기종을 A로 체크하고 B를 누른 뒤 OK로 저장하세요.",
        ),
        "en": (
            "Your first game",
            "These steps use the stock firmware. Have your Smart Pro and a microSD card with games ready.",
            (
                ("Power on", "With the handheld off, insert the card into the TF slot. Hold POWER on the top edge for about three seconds and release it when the logo appears."),
                ("Choose a system and game", "Use L1 or R1 to reach the Game tab. Highlight a system with the D-pad and press A, then choose a game and press A again."),
                ("Start playing", "At the title screen, press START or the button shown on screen."),
                ("Return to the game list", "Save your progress in the game. Press MENU and choose Exit or Quit."),
            ),
            "Missing a system? On the Game tab, open MENU → Edit. Check the system with A, press B, then choose OK to save.",
        ),
        "zh": (
            "开始第一款游戏",
            "以下步骤以原厂固件为准。请准备好掌机和一张已装有游戏的 microSD 卡。",
            (
                ("开机", "关机时把卡插入 TF 卡槽。按住机身顶部的 POWER 键约 3 秒，看到标志后松开。"),
                ("选择平台和游戏", "在主界面按 L1 或 R1 切换到游戏（Game）页。用方向键选中平台，按 A 进入，再选中游戏并按 A。"),
                ("开始游戏", "在标题画面按 START，或按画面提示操作。"),
                ("返回游戏列表", "先在游戏内存档，再按 MENU，选择退出（Exit 或 Quit）。"),
            ),
            "找不到平台时，在游戏页按 MENU，选择编辑（Edit）。用 A 勾选要显示的平台，按 B 后选 OK 保存。",
        ),
        "ja": (
            "初めて遊ぶ",
            "純正ファームウェアでの手順です。本体とゲームが入った microSD カードを用意します。",
            (
                ("電源を入れる", "電源を切った状態でカードを TF スロットに入れます。上部の POWER を約 3 秒長押しし、ロゴが出たら指を離します。"),
                ("機種とゲームを選ぶ", "ホームで L1 または R1 を押して Game タブに移動します。十字キーで機種を選び、A を押します。ゲームを選んでもう一度 A を押します。"),
                ("ゲームを始める", "タイトル画面で START か、画面に表示されたボタンを押します。"),
                ("ゲーム一覧に戻る", "ゲーム内でセーブしてから MENU を押し、Exit または Quit を選びます。"),
            ),
            "機種が見当たらないときは Game タブで MENU → Edit を開きます。A で機種にチェックを入れ、B を押して OK で保存します。",
        ),
        "es": (
            "Tu primera partida",
            "Estos pasos se aplican al firmware original. Prepara la consola y una tarjeta microSD con juegos.",
            (
                ("Enciende la consola", "Con la consola apagada, inserta la tarjeta en la ranura TF. Mantén pulsado POWER en el borde superior unos tres segundos y suéltalo cuando aparezca el logotipo."),
                ("Elige la plataforma y el juego", "Ve a la pestaña Game con L1 o R1. Elige la plataforma con la cruceta y pulsa A. Selecciona el juego y vuelve a pulsar A."),
                ("Empieza a jugar", "En la pantalla de título, pulsa START o el botón que indique el juego."),
                ("Vuelve a la lista", "Guarda la partida desde el propio juego. Pulsa MENU y elige Exit o Quit."),
            ),
            "Si falta una plataforma, abre MENU → Edit en la pestaña Game. Márcala con A, pulsa B y elige OK para guardar.",
        ),
    },
    "keys": {
        "ko": (
            "버튼과 단자",
            "홈 화면에서는 메뉴를 조작합니다. 게임 중에는 버튼의 기능이 달라질 수 있습니다.",
            (
                ("앞면 버튼", "홈에서 십자키로 이동하고 A로 선택하며 B로 돌아갑니다. MENU는 현재 화면에 맞는 메뉴를 엽니다."),
                ("윗면 버튼", "L1과 R1은 홈의 탭을 바꿉니다. VOL −와 VOL +로 음량을 조절하세요."),
                ("USB-C 단자 두 곳", "충전하거나 PC와 파일을 주고받을 때는 아래쪽 DC를 쓰세요. 위쪽 HOST에는 호환되는 USB 게임패드 같은 주변기기를 연결합니다."),
                ("카드와 이어폰", "아래쪽 TF는 microSD 카드 슬롯입니다. 옆의 3.5 mm 단자에는 유선 이어폰을 연결합니다."),
            ),
            "순정 펌웨어 1.1.0부터 기본 단축키 MENU + SELECT로 빠른 설정 창을 열 수 있습니다.",
        ),
        "en": (
            "Buttons and ports",
            "Buttons navigate the home screen and take on different roles in each game.",
            (
                ("Front controls", "Use the D-pad to move, A to select and B to go back. MENU opens options for the current screen."),
                ("Top controls", "L1 and R1 switch tabs on the home screen. Use VOL − and VOL + to adjust the volume."),
                ("Two USB-C ports", "Use DC on the bottom for charging and PC file transfers. HOST on the top accepts accessories such as compatible USB controllers."),
                ("Card and headphones", "The TF slot on the bottom takes a microSD card. Plug wired headphones into the nearby 3.5 mm jack."),
            ),
            "On stock firmware 1.1.0 and later, MENU + SELECT is the default shortcut for quick settings.",
        ),
        "zh": (
            "按键与接口",
            "在主界面用按键操作菜单，进入游戏后各按键的作用因游戏而异。",
            (
                ("正面按键", "用方向键移动，按 A 确认，按 B 返回。按 MENU 可查看当前画面的可用选项。"),
                ("顶部按键", "在主界面用 L1 和 R1 切换标签页。按 VOL − 和 VOL + 调节音量。"),
                ("两个 USB-C 接口", "充电或连接电脑传输文件时用底部的 DC 接口。顶部的 HOST 接口可连接兼容的 USB 手柄等外设。"),
                ("存储卡和耳机", "底部的 TF 卡槽用于插入 microSD 卡。旁边的 3.5 mm 接口可连接有线耳机。"),
            ),
            "从原厂固件 1.1.0 起，默认同时按 MENU + SELECT 可打开快捷设置面板。",
        ),
        "ja": (
            "ボタンと端子",
            "ホームではボタンでメニューを操作します。ゲーム中の操作はタイトルによって異なります。",
            (
                ("前面のボタン", "十字キーで移動し、A で決定、B で戻ります。MENU を押すと、今の画面で使えるメニューが開きます。"),
                ("上部のボタン", "ホームでは L1 と R1 でタブを切り替えます。音量は VOL − と VOL + で調節します。"),
                ("2 つの USB-C 端子", "充電や PC とのファイル転送には下部の DC 端子を使います。上部の HOST 端子には対応する USB コントローラーなどを接続できます。"),
                ("カードとイヤホン", "下部の TF スロットには microSD カードを入れます。隣の 3.5 mm 端子には有線イヤホンを接続できます。"),
            ),
            "純正ファームウェア 1.1.0 以降では、初期設定で MENU + SELECT を同時に押すとクイック設定が開きます。",
        ),
        "es": (
            "Botones y puertos",
            "Los botones sirven para navegar por los menús y su función cambia según el juego.",
            (
                ("Botones frontales", "Muévete con la cruceta, confirma con A y vuelve con B. Pulsa MENU para ver las opciones de la pantalla actual."),
                ("Botones superiores", "En la pantalla de inicio, cambia de pestaña con L1 y R1. Ajusta el volumen con VOL − y VOL +."),
                ("Dos puertos USB-C", "Usa el puerto DC inferior para cargar la consola o transferir archivos al PC. El puerto HOST superior admite accesorios como mandos USB compatibles."),
                ("Tarjeta y auriculares", "La ranura TF inferior admite tarjetas microSD. La toma de 3,5 mm situada al lado sirve para auriculares con cable."),
            ),
            "A partir de la versión 1.1.0 del firmware oficial, el atajo predeterminado para los ajustes rápidos es MENU + SELECT.",
        ),
    },
    "language": {
        "ko": (
            "홈 화면과 언어",
            "본체 메뉴의 언어는 설정 탭에서 바꿀 수 있습니다. 순정 펌웨어는 1.0.2부터 한국어를 지원합니다.",
            (
                ("설정 탭 찾기", "홈에서 L1 또는 R1을 눌러 Settings로 이동하세요. 중국어 화면에서는 设置 또는 設定으로 표시됩니다."),
                ("언어 바꾸기", "System → Language에서 한국어를 선택하세요. 중국어 메뉴에서는 系统 → 语言 → 韩语 순서입니다."),
                ("홈으로 돌아가기", "B로 돌아와 L1 또는 R1으로 Game 탭을 찾으세요. 순정 1.1.0 이상에서 탭이 숨겨졌다면 Settings의 Homepage 설정에서 다시 표시하세요."),
            ),
            "순정 1.1.0부터 A와 B의 역할을 바꿀 수 있습니다. 확인과 취소가 반대로 작동하면 화면 하단의 버튼 안내를 따르세요.",
        ),
        "en": (
            "Home and language",
            "You can change the handheld’s menus even if they start in an unfamiliar language.",
            (
                ("Find Settings", "From the home screen, use L1 or R1 to reach Settings. In Chinese, look for 设置 or 設定."),
                ("Choose a language", "Open System → Language and select English or another language. In Chinese, follow 系统 → 语言 and look for 英语 for English."),
                ("Go back to Game", "Press B to return and use L1 or R1 to find Game. If the tab is hidden on stock firmware 1.1.0 or later, enable it in the Homepage settings."),
            ),
            "Stock firmware 1.1.0 and later lets you swap A and B. If they seem reversed, follow the button prompts at the bottom of the screen.",
        ),
        "zh": (
            "主界面与语言",
            "即使开机后显示的是外语菜单，也可以在设置中切换掌机的界面语言。",
            (
                ("找到设置", "在主界面按 L1 或 R1 切换到设置页。英文界面中这一页叫 Settings。"),
                ("选择语言", "依次打开系统 → 语言，选择简体中文。英文菜单中的路径是 System → Language → Simplified Chinese。"),
                ("返回游戏页", "按 B 返回，再用 L1 或 R1 找到游戏（Game）页。若使用原厂固件 1.1.0 或更新版本，可在主页设置（Homepage）中重新显示被隐藏的标签页。"),
            ),
            "从原厂固件 1.1.0 起，可以互换 A 和 B 的功能。如果确认和返回的按键相反，请以屏幕下方的提示为准。",
        ),
        "ja": (
            "ホームと言語",
            "起動時のメニューが外国語でも、本体の設定から表示言語を変更できます。",
            (
                ("設定を探す", "ホームで L1 または R1 を押して Settings に移動します。中国語表示では「设置」または「設定」です。"),
                ("言語を選ぶ", "System → Language で日本語を選びます。中国語表示では「系统 → 语言 → 日语」の順に進みます。"),
                ("ゲームに戻る", "B で戻り、L1 または R1 で Game タブを探します。純正ファームウェア 1.1.0 以降でタブが非表示の場合は、Homepage の設定で表示を有効にします。"),
            ),
            "純正ファームウェア 1.1.0 以降では A と B の役割を入れ替えられます。操作が逆のときは画面下のボタン表示に従ってください。",
        ),
        "es": (
            "Inicio e idioma",
            "Puedes cambiar el idioma de los menús aunque la consola se inicie en otro idioma.",
            (
                ("Busca los ajustes", "En la pantalla de inicio, usa L1 o R1 hasta llegar a Settings. Si el menú está en chino, busca 设置 o 設定."),
                ("Elige el idioma", "Abre System → Language y elige Español si aparece en la lista. En chino, sigue la ruta 系统 → 语言 y busca 西班牙语."),
                ("Vuelve a los juegos", "Pulsa B para volver y busca Game con L1 o R1. Si la pestaña está oculta, puedes mostrarla desde Homepage en el firmware oficial 1.1.0 o posterior."),
            ),
            "Desde la versión 1.1.0 del firmware oficial puedes intercambiar A y B. Si funcionan al revés, fíjate en las indicaciones al pie de la pantalla.",
        ),
    },
    "favorites": {
        "ko": (
            "검색과 즐겨찾기",
            "Game 탭에서 기종을 고를 때와 게임 제목을 고를 때 쓸 수 있는 기능이 다릅니다.",
            (
                ("모든 기종에서 검색", "기종 아이콘이 보일 때 SELECT를 누르거나 MENU → Search를 여세요. 제목의 일부만 입력해도 됩니다."),
                ("화면 배치 바꾸기", "기종 선택 화면에서 START를 누르면 한 줄 보기와 격자 보기가 전환됩니다."),
                ("자주 하는 게임 등록", "실행할 제목에 커서를 놓고 MENU → Add to Favorites를 선택하세요. 직접 등록한 게임은 Favorites에서, 최근에 실행한 게임은 Recent에서 찾을 수 있습니다."),
                ("실행기 선택", "목록에서 게임을 고른 뒤 X를 누르세요. 여러 실행기를 지원하는 게임이라면 원하는 항목을 선택할 수 있습니다."),
            ),
            "즐겨찾기에서만 빼려면 즐겨찾기 해제 항목을 찾으세요. 게임 목록의 Delete는 게임 파일을 삭제할 수 있습니다.",
        ),
        "en": (
            "Search and favorites",
            "The Game tab offers different options depending on whether you highlight a system or a game.",
            (
                ("Search all systems", "With the system icons visible, press SELECT or open MENU → Search. Try entering part of the title."),
                ("Switch views", "On the system selection screen, press START to switch between a single row and a grid."),
                ("Keep a game handy", "Highlight the game and choose MENU → Add to Favorites. Favorites lists your picks, while Recent lists games you’ve played lately."),
                ("Choose a launcher", "Highlight a game and press X. If the card offers several launchers for that game, choose one from the list."),
            ),
            "To remove a favorite, look for the option to remove it from Favorites. Delete in the game list can erase the game file.",
        ),
        "zh": (
            "搜索与收藏",
            "在游戏页，选中平台和选中游戏时可以使用的功能不同。",
            (
                ("跨平台搜索", "看到平台图标时，按 SELECT，或按 MENU 选择搜索（Search）。可以只输入游戏名的一部分。"),
                ("切换视图", "在平台选择画面按 START，可在单行和网格视图之间切换。"),
                ("收藏常玩的游戏", "选中游戏，按 MENU，选择添加到收藏（Add to Favorites）。手动收藏的游戏在 Favorites 中，最近玩过的游戏在 Recent 中。"),
                ("选择启动方式", "选中游戏后按 X。如果卡上为这款游戏配置了多种启动方式，就可以从列表中选择。"),
            ),
            "只想移出收藏夹时，请选择取消收藏。游戏列表里的删除（Delete）可能会删掉游戏文件。",
        ),
        "ja": (
            "検索とお気に入り",
            "Game タブでは、機種を選んでいるときとゲームを選んでいるときで使える機能が変わります。",
            (
                ("全機種から検索", "機種のアイコンが並ぶ画面で SELECT を押すか、MENU → Search を開きます。タイトルの一部だけでも検索できます。"),
                ("表示を切り替える", "機種選択画面で START を押すと、横一列の表示とグリッド表示が切り替わります。"),
                ("お気に入りに登録", "ゲームにカーソルを合わせて MENU → Add to Favorites を選びます。登録したゲームは Favorites、最近遊んだゲームは Recent に並びます。"),
                ("起動方法を選ぶ", "ゲームにカーソルを合わせて X を押します。複数の起動方法が用意されていれば一覧から選べます。"),
            ),
            "お気に入りから外すときは、登録を解除する項目を選んでください。ゲーム一覧の Delete はゲームファイル自体を削除する場合があります。",
        ),
        "es": (
            "Buscar y favoritos",
            "Las opciones de la pestaña Game cambian según selecciones una plataforma o un juego.",
            (
                ("Busca en todas las plataformas", "Cuando veas los iconos de las plataformas, pulsa SELECT o abre MENU → Search. Prueba a escribir parte del título."),
                ("Cambia la vista", "En la selección de plataformas, pulsa START para alternar entre una fila y una cuadrícula."),
                ("Añade un favorito", "Sitúate sobre un juego y elige MENU → Add to Favorites. En Favorites verás tus favoritos y en Recent los últimos juegos que abriste."),
                ("Elige cómo iniciar el juego", "Sitúate sobre el título y pulsa X. Si hay varias opciones de inicio, elige la que prefieras."),
            ),
            "Para quitar un favorito, busca la opción de eliminarlo de Favorites. La opción Delete de la lista de juegos puede borrar el archivo del juego.",
        ),
    },
    "saves": {
        "ko": (
            "저장과 이어하기",
            "게임 자체 저장은 진행 상황을 남기고, 에뮬레이터의 상태 저장은 지금 이 순간을 그대로 기록합니다.",
            (
                ("게임 안에서 저장", "게임의 Save 메뉴나 세이브 지점을 이용하세요. 나중에 같은 게임을 실행하고 Continue 또는 Load Game으로 이어갑니다."),
                ("현재 장면을 슬롯에 저장", "게임 중 MENU를 눌러 Save 또는 Save State를 여세요. 빈 슬롯을 선택해 저장하고 번호를 기억하세요."),
                ("저장한 장면 불러오기", "같은 게임과 실행기에서 MENU → Load 또는 Load State를 여세요. 슬롯 번호와 미리보기를 확인한 뒤 선택하세요."),
                ("잠시 멈춘 게임 계속하기", "메뉴를 닫고 바로 이어서 하려면 Resume을 누르세요. Restart는 게임을 처음부터 다시 시작합니다."),
            ),
            "상태를 불러오면 현재 진행 상황이 바뀝니다. 먼저 다른 슬롯에 저장해 두세요. 실행기나 버전이 달라지면 상태 저장을 읽지 못할 수 있습니다.",
        ),
        "en": (
            "Save and resume",
            "An in-game save records your progress, while a save state captures a precise moment in the game.",
            (
                ("Save in the game", "Use the game’s Save menu or a save point. Next time you launch it, choose Continue or Load Game."),
                ("Capture a moment", "While playing, press MENU and look for Save or Save State. Choose an empty slot and remember its number."),
                ("Load a state", "Open the same game with the same emulator. In MENU → Load or Load State, check the slot number and preview before confirming."),
                ("Continue after a pause", "Choose Resume to return to the current game. Restart takes you back to the beginning."),
            ),
            "Loading a state replaces your current progress. Save to another slot first. States may not work across different emulators or versions.",
        ),
        "zh": (
            "存档与读档",
            "游戏内存档会记录进度，模拟器的即时存档则能保存当前这一刻的游戏状态。",
            (
                ("游戏内存档", "通过游戏的保存（Save）菜单或存档点保存。下次进入同一游戏时，选择继续（Continue）或读档（Load Game）。"),
                ("保存当前状态", "游戏中按 MENU，找到 Save 或 Save State。选一个空槽位保存，记住槽位编号。"),
                ("读取即时存档", "用同一模拟器打开同一游戏。按 MENU，选择 Load 或 Load State，核对槽位编号和预览图后再确认。"),
                ("暂停后继续", "选择 Resume 可继续当前游戏。Restart 会从头开始。"),
            ),
            "读档会改变当前进度，请先把当前状态保存到另一个槽位。不同模拟器或版本的即时存档可能不兼容。",
        ),
        "ja": (
            "セーブと再開",
            "ゲーム内セーブでは進み具合を、ステートセーブではプレイ中の一瞬を丸ごと記録できます。",
            (
                ("ゲーム内でセーブ", "ゲームのセーブ機能やセーブポイントを使います。次に起動したときは Continue や Load Game で再開します。"),
                ("今の場面を保存", "ゲーム中に MENU を押し、Save または Save State を開きます。空きスロットに保存し、番号を覚えておきます。"),
                ("場面を読み込む", "同じエミュレーターで同じゲームを開きます。MENU から Load または Load State を選び、番号とプレビューを確認して読み込みます。"),
                ("一時停止から戻る", "Resume でそのまま続けられます。Restart を選ぶとゲームが最初から始まります。"),
            ),
            "読み込むと今の状態が置き換わります。先に別のスロットに保存しておきましょう。エミュレーターやバージョンが違うと読み込めないことがあります。",
        ),
        "es": (
            "Guardar y continuar",
            "El guardado del juego conserva tu progreso. Un estado del emulador captura el instante exacto de la partida.",
            (
                ("Guarda la partida", "Usa la opción Save o un punto de guardado del juego. La próxima vez, elige Continue o Load Game."),
                ("Guarda un estado", "Mientras juegas, pulsa MENU y busca Save o Save State. Elige una ranura libre y recuerda su número."),
                ("Carga un estado", "Abre el mismo juego con el mismo emulador. Pulsa MENU, elige Load o Load State y comprueba la ranura y la vista previa antes de confirmar."),
                ("Reanuda tras una pausa", "Elige Resume para seguir jugando. Restart vuelve a iniciar el juego desde el principio."),
            ),
            "Al cargar un estado se reemplaza el progreso actual. Guárdalo antes en otra ranura. Los estados pueden ser incompatibles con otras versiones o emuladores.",
        ),
    },
    "power": {
        "ko": (
            "전원과 FN 스위치",
            "잠깐 쉴 때는 대기 모드를 쓰고, 오래 보관하거나 카드를 뺄 때는 전원을 완전히 끄세요.",
            (
                ("잠시 멈추기", "POWER를 짧게 한 번 누르면 대기 모드로 들어갑니다. 다시 짧게 누르면 깨어납니다. 대기 중에도 배터리는 소모됩니다."),
                ("전원 끄기", "진행 상황을 저장하고 게임을 종료하세요. 홈에서 POWER를 길게 누르다가 종료 창이 뜨면 손을 떼고 OK를 선택하세요."),
                ("화면 밝기와 음량", "순정 단축키를 지원하면 START를 누른 채 L1으로 어둡게, R1으로 밝게 조절할 수 있습니다. 음량은 본체 윗면의 VOL −와 VOL +로 조절하세요."),
                ("FN 스위치 설정", "순정 1.0.3 이상에서는 App → Fnkey Setting에서 음소거, LED 끄기, 연사 등을 선택할 수 있습니다. 설정을 나와 아래쪽 FN 스위치를 밀어 확인하세요."),
            ),
            "FN은 여러 기능을 동시에 바꿀 수 있습니다. 갑자기 소리가 나지 않거나 연사가 켜졌다면 스위치 위치를 확인하세요.",
        ),
        "en": (
            "Power and FN",
            "Use sleep for a short break and shut down fully before storing the handheld or removing the card.",
            (
                ("Take a break", "Tap POWER once to sleep and again to wake up. The battery still drains in sleep mode."),
                ("Shut down", "Save your progress and exit the game. On the home screen, hold POWER until the shutdown prompt appears, then release it and choose OK."),
                ("Brightness and volume", "If the stock shortcuts are enabled, hold START and press L1 to dim the screen or R1 to brighten it. Use VOL − and VOL + on the top edge for volume."),
                ("Set up the FN switch", "On stock firmware 1.0.3 or later, go to App → Fnkey Setting to assign mute, LEDs off or rapid fire. Leave the settings and slide FN on the bottom to test it."),
            ),
            "FN can toggle several features at once. If sound cuts out or rapid fire starts unexpectedly, check the switch position.",
        ),
        "zh": (
            "电源与 FN 开关",
            "短暂休息时可以让掌机休眠。准备长期存放或取出存储卡时，请先彻底关机。",
            (
                ("休眠与唤醒", "短按一次 POWER 进入休眠，再短按一次即可唤醒。休眠时仍会耗电。"),
                ("关机", "存档并退出游戏。在主界面按住 POWER，出现关机提示后松开，选择 OK。"),
                ("亮度与音量", "如果支持原厂快捷键，按住 START，再按 L1 降低亮度或按 R1 提高亮度。用机身顶部的 VOL − 和 VOL + 调节音量。"),
                ("设置 FN 开关", "使用原厂固件 1.0.3 或更新版本时，打开 App → Fnkey Setting，可选择静音、关闭 LED、连发等功能。退出设置后，拨动底部的 FN 开关试试看。"),
            ),
            "FN 可以同时控制多项功能。如果突然没有声音或出现连发，请检查开关位置。",
        ),
        "ja": (
            "電源と FN スイッチ",
            "短い休憩にはスリープを使い、長期間保管するときやカードを抜くときは電源を切ります。",
            (
                ("スリープと復帰", "POWER を短く押すとスリープに入り、もう一度短く押すと復帰します。スリープ中もバッテリーは消費されます。"),
                ("電源を切る", "セーブしてゲームを終了します。ホームで POWER を長押しし、電源を切るかどうかの確認画面が出たら指を離して OK を選びます。"),
                ("明るさと音量", "純正のショートカットが有効なら、START を押しながら L1 で画面を暗く、R1 で明るくできます。音量は本体上部の VOL − と VOL + で調節します。"),
                ("FN スイッチを設定する", "純正ファームウェア 1.0.3 以降では、App → Fnkey Setting で消音、LED 消灯、連射などを選べます。設定を閉じて本体下部の FN スイッチを動かし、動作を確認します。"),
            ),
            "FN では複数の機能を一度に切り替えられます。突然音が消えたり連射になったりしたら、スイッチの位置を確認してください。",
        ),
        "es": (
            "Encendido y FN",
            "Usa el modo de suspensión para una pausa breve y apaga la consola antes de guardarla o extraer la tarjeta.",
            (
                ("Haz una pausa", "Pulsa brevemente POWER para suspender la consola y otra vez para activarla. La batería sigue gastándose durante la suspensión."),
                ("Apaga la consola", "Guarda la partida y sal del juego. En la pantalla de inicio, mantén pulsado POWER hasta que aparezca el aviso de apagado, suéltalo y elige OK."),
                ("Brillo y volumen", "Si están activos los atajos originales, mantén pulsado START y pulsa L1 para bajar el brillo o R1 para subirlo. Usa VOL − y VOL + en el borde superior para ajustar el volumen."),
                ("Configura el interruptor FN", "Con el firmware oficial 1.0.3 o posterior, abre App → Fnkey Setting y elige opciones como silenciar el sonido, apagar los LED o activar el disparo rápido. Sal de los ajustes y desliza el interruptor FN de la parte inferior para probarlo."),
            ),
            "FN puede activar varias funciones a la vez. Si se corta el sonido o se activa el disparo rápido de repente, revisa la posición del interruptor.",
        ),
    },
}
