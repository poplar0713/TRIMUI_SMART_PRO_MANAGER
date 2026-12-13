"""Connectivity, optional software and troubleshooting for the TG5040."""

TOPICS = {
    "wireless": {
        "ko": (
            "무선 연결과 시계",
            "게임기에서 무선 네트워크에 연결하고 현지 시간에 맞춰 시계를 설정하세요.",
            (
                ("Wi-Fi 연결", "Settings → Wi-Fi에서 Wi-Fi를 켜고 네트워크 이름을 고릅니다. 암호를 입력하고 연결 표시가 뜨는지 확인하세요. 순정 1.1.0부터는 Settings → Device Information에서 연결된 게임기의 IP 주소를 확인할 수 있습니다."),
                ("날짜와 시간", "설정에서 날짜와 시간 항목을 엽니다. 현재 위치의 시간대를 고르고 날짜와 시각이 맞는지 확인하세요."),
                ("블루투스 연결", "Settings에 Bluetooth가 있으면 이어폰이나 호환 패드를 페어링 모드로 두세요. Bluetooth를 켜고 목록에서 기기 이름을 고릅니다."),
            ),
            "시계가 몇 시간씩 어긋나면 시간대부터 확인하세요. 한국은 서울 또는 UTC+9입니다.",
        ),
        "en": (
            "Wi-Fi and time",
            "Connect your handheld to Wi-Fi and set the clock to your local time.",
            (
                ("Join a network", "Open Settings → Wi-Fi and turn Wi-Fi on. Choose your network, enter its password and check that the connection icon appears. On stock firmware 1.1.0 or later, find the connected handheld’s IP address under Settings → Device Information."),
                ("Set the clock", "Find the date and time settings. Select your time zone, then check the date and local time."),
                ("Pair a Bluetooth device", "If Bluetooth appears in Settings, put your headphones or compatible controller in pairing mode. Turn on Bluetooth and choose the device from the list."),
            ),
            "If the clock is off by several hours, check the time zone before changing the time.",
        ),
        "zh": (
            "无线连接与时间",
            "将掌机连上无线网络，再把时钟调到当地时间。",
            (
                ("连接 Wi-Fi", "在设置（Settings）→ Wi-Fi 中开启无线网络。选择网络名称并输入密码，确认连接图标已出现。从原厂固件 1.1.0 起，连接后可在设置（Settings）→ 设备信息（Device Information）中查看掌机的 IP 地址。"),
                ("设置日期和时间", "在设置里找到日期和时间选项。选择所在地的时区，再核对日期和时间。"),
                ("配对蓝牙设备", "如果设置中有蓝牙（Bluetooth）选项，先让耳机或兼容的手柄进入配对模式。开启蓝牙，在列表里选择设备名称。"),
            ),
            "如果时钟相差好几个小时，请先检查时区，再调整时间。",
        ),
        "ja": (
            "無線接続と時計",
            "本体を Wi-Fi に接続し、時計を現地の時刻に合わせます。",
            (
                ("Wi-Fi に接続する", "設定（Settings）→ Wi-Fi で Wi-Fi をオンにします。接続先を選んでパスワードを入力し、接続アイコンが表示されることを確認します。純正ファームウェア 1.1.0 以降では、接続後に Settings → Device Information で本体の IP アドレスを確認できます。"),
                ("日時を合わせる", "設定で日付と時刻の項目を開きます。現在地のタイムゾーンを選び、日付と時刻を確認します。"),
                ("Bluetooth でつなぐ", "設定に Bluetooth がある場合は、イヤホンや対応コントローラーをペアリングモードにします。Bluetooth をオンにして、一覧から機器名を選びます。"),
            ),
            "時計が数時間ずれているときは、まずタイムゾーンを確認してください。日本は東京または UTC+9 です。",
        ),
        "es": (
            "Wi-Fi y hora",
            "Conecta la consola a una red Wi-Fi y ajusta el reloj a la hora local.",
            (
                ("Conéctate a la red", "Activa la conexión en Ajustes (Settings) → Wi-Fi. Elige tu red, introduce la contraseña y comprueba que aparezca el icono de conexión. A partir del firmware oficial 1.1.0, puedes ver la dirección IP de la consola conectada en Settings → Device Information."),
                ("Ajusta el reloj", "Busca la opción de fecha y hora en los ajustes. Selecciona tu zona horaria y comprueba la fecha y la hora."),
                ("Vincula un dispositivo", "Si ves Bluetooth en Ajustes, pon los auriculares o un mando compatible en modo de emparejamiento. Activa Bluetooth y elige el dispositivo en la lista."),
            ),
            "Si el reloj se adelanta o se atrasa varias horas, revisa primero la zona horaria.",
        ),
    },
    "multiplayer": {
        "ko": (
            "두 대로 함께 하기",
            "Netplay를 지원하는 게임이라면 가까이 있는 두 게임기로 함께 즐길 수 있습니다.",
            (
                ("두 게임기 준비", "두 대를 같은 Wi-Fi에 연결하고 각각 Settings → System에서 Netplay를 켜세요. 두 기기에서 같은 게임 파일과 같은 에뮬레이터 코어를 사용합니다."),
                ("방 만들기", "한 사람이 먼저 게임을 실행하고 실제 플레이 화면까지 들어갑니다. 이 게임기가 방장 역할을 합니다."),
                ("참가하기", "다른 게임기의 Netplay 목록에서 열린 방을 고르고 A를 누르세요. 연결되면 게임에서 2인 모드를 선택합니다."),
            ),
            "방이 보이지 않으면 게스트 Wi-Fi를 쓰고 있는지 확인하세요. 게스트 네트워크는 기기 간 통신을 막을 수 있습니다. 공유기가 없다면 방장 게임기에서 핫스팟을 켜고 다른 게임기를 그 핫스팟에 연결할 수도 있습니다.",
        ),
        "en": (
            "Play together",
            "For games that support Netplay, two nearby handhelds can share a game over Wi-Fi.",
            (
                ("Set up both handhelds", "Join the same Wi-Fi network and enable Netplay under Settings → System on both devices. Use identical copies of the game and the same emulator core."),
                ("Host a game", "One player starts the game and goes past the title screen into gameplay. This handheld hosts the session."),
                ("Join the session", "On the second handheld, choose the host’s room in the Netplay list and press A. Once connected, select the game’s two-player mode."),
            ),
            "If the room is missing, check whether you’re on guest Wi-Fi. Guest networks may block connections between devices. Without a router, turn on the host handheld’s hotspot and connect the other handheld to it.",
        ),
        "zh": (
            "双机联机",
            "游戏支持 Netplay 时，两台掌机可以通过同一个无线网络一起玩。",
            (
                ("准备两台掌机", "两台掌机连接同一个 Wi-Fi，在各自的设置（Settings）→ 系统（System）中开启 Netplay。确保双方的游戏文件和模拟器核心相同。"),
                ("创建房间", "一方先启动游戏，进入实际游玩画面。这台掌机就是主机。"),
                ("加入房间", "在另一台掌机的 Netplay 列表里选中对方的房间，按 A 加入。连接成功后，在游戏里选择双人模式。"),
            ),
            "找不到房间时，请确认两台设备是否连到访客网络。访客网络可能会限制设备之间的通信。没有路由器时，可在房主的掌机上开启热点，让另一台掌机连接该热点。",
        ),
        "ja": (
            "2 台で遊ぶ",
            "Netplay 対応ゲームなら、近くにある本体 2 台を同じ Wi-Fi につないで遊べます。",
            (
                ("両方の本体を準備する", "2 台を同じ Wi-Fi に接続し、それぞれ設定（Settings）→ システム（System）で Netplay を有効にします。同じゲームファイルとエミュレーターのコアを使ってください。"),
                ("部屋を作る", "片方の本体で先にゲームを起動し、タイトル画面から実際のプレイ画面まで進めます。この本体がホストになります。"),
                ("部屋に参加する", "もう一方の本体の Netplay 一覧で相手の部屋を選び、A を押します。接続後、ゲーム内で 2 人用モードを選びます。"),
            ),
            "部屋が見つからないときは、ゲスト用 Wi-Fi に接続していないか確認してください。機器同士の通信が制限されることがあります。ルーターがない場合は、ホスト側の本体でホットスポットを有効にし、もう一方の本体をそこに接続します。",
        ),
        "es": (
            "Jugar en pareja",
            "Si el juego admite Netplay, podéis jugar con dos consolas conectadas a la misma red Wi-Fi.",
            (
                ("Preparar las dos consolas", "Conecta ambas a la misma red Wi-Fi y activa Netplay en Ajustes (Settings) → Sistema (System) en las dos. Usa el mismo archivo de juego y el mismo núcleo del emulador."),
                ("Crear la sala", "En la primera consola, inicia el juego y avanza hasta la pantalla de juego. Esta consola será la anfitriona."),
                ("Unirse a la partida", "En la segunda consola, elige la sala en la lista de Netplay y pulsa A. Cuando se establezca la conexión, selecciona el modo para dos jugadores en el juego."),
            ),
            "Si no aparece la sala, comprueba si estás usando una red de invitados. Estas redes pueden impedir que las consolas se comuniquen. Si no tienes router, activa el punto de acceso de la consola anfitriona y conecta la otra consola a esa red.",
        ),
    },
    "streaming": {
        "ko": (
            "스트리밍과 미디어",
            "Moonlight를 사용하면 PC에서 실행 중인 게임을 게임기 화면으로 보며 조작할 수 있습니다.",
            (
                ("PC 준비", "PC에 Sunshine을 설치하고 실행합니다. 게임기와 PC를 같은 홈 네트워크에 연결하세요."),
                ("처음 연결하기", "게임기의 App → Moonlight에서 내 PC를 선택합니다. 게임기에 뜬 PIN을 PC의 Sunshine 관리 화면에 입력하고 게임이나 Desktop을 고르세요."),
                ("스트리밍 종료", "PC 게임에서 먼저 저장하세요. 순정 Moonlight에서는 SELECT와 START를 동시에 누르면 스트리밍이 종료됩니다."),
                ("카드의 음악과 사진", "App에 Music이나 Picture가 있으면 앱을 열고 카드의 음악이나 사진을 선택하세요. 이때는 PC가 필요 없습니다."),
            ),
            "화면이 자주 끊기면 게임기의 Bluetooth를 잠시 끄고 비교해 보세요.",
        ),
        "en": (
            "Streaming and media",
            "Moonlight lets you play a game on your handheld while it runs on your PC.",
            (
                ("Prepare the PC", "Install and start Sunshine on the PC. Connect the PC and handheld to the same home network."),
                ("Pair the devices", "Open App → Moonlight on the handheld and select your PC. Enter the PIN shown on the handheld in the Sunshine web interface on the PC, then choose a game or Desktop."),
                ("End a stream", "Save your progress in the PC game first. In the stock Moonlight app, press SELECT and START together to end the stream."),
                ("Play local media", "If you see Music or Picture under App, open it and select a track or photo on the card. No PC is needed for this."),
            ),
            "If the stream keeps stuttering, try turning Bluetooth off on the handheld for a moment.",
        ),
        "zh": (
            "串流与媒体",
            "通过 Moonlight，你可以在掌机上查看画面并操作电脑上运行的游戏。",
            (
                ("准备电脑", "在电脑上安装并启动 Sunshine。让电脑和掌机连接到同一个家庭网络。"),
                ("首次配对", "在掌机的应用（App）→ Moonlight 里选择自己的电脑。在电脑上打开 Sunshine 管理页面，输入掌机显示的 PIN 码，再选择游戏或桌面（Desktop）。"),
                ("结束串流", "先在电脑游戏里存档。使用原厂 Moonlight 时，同时按 SELECT 和 START 即可结束串流。"),
                ("播放本地媒体", "如果应用中有音乐（Music）或图片（Picture），打开对应应用后选择卡上的歌曲或照片即可，无需连接电脑。"),
            ),
            "如果串流画面经常卡顿，可以暂时关闭掌机的蓝牙再试。",
        ),
        "ja": (
            "配信とメディア",
            "Moonlight を使うと、PC で動いているゲームの映像を本体に映して操作できます。",
            (
                ("PC を準備する", "PC に Sunshine をインストールして起動します。PC と本体を同じ家庭内ネットワークに接続します。"),
                ("初回の接続", "本体の App → Moonlight で自分の PC を選びます。本体に表示された PIN を PC の Sunshine 管理画面に入力し、ゲームまたは Desktop を選びます。"),
                ("配信を終了する", "まず PC ゲーム内でセーブします。標準の Moonlight では SELECT と START を同時に押すと配信が終了します。"),
                ("音楽や写真を楽しむ", "App に Music や Picture があれば、対応するアプリを開いてカード内の曲や写真を選びます。PC は不要です。"),
            ),
            "映像が頻繁に途切れるときは、本体の Bluetooth を一時的にオフにして試してください。",
        ),
        "es": (
            "Juegos de PC y medios",
            "Con Moonlight puedes controlar desde la consola un juego que se ejecuta en tu PC.",
            (
                ("Prepara el PC", "Instala y abre Sunshine en el PC. Conecta el PC y la consola a la misma red doméstica."),
                ("Vincula la consola", "En la consola, abre App → Moonlight y elige tu PC. Introduce el PIN que aparece en la consola en el panel web de Sunshine del PC y elige un juego o el escritorio (Desktop)."),
                ("Finaliza la transmisión", "Guarda primero la partida en el juego de PC. En la versión de Moonlight incluida de fábrica, pulsa SELECT y START a la vez para terminar la transmisión."),
                ("Música y fotos", "Si ves Music o Picture en App, abre la aplicación y elige una canción o una foto de la tarjeta. Para esto no necesitas el PC."),
            ),
            "Si la imagen se entrecorta, prueba a desactivar temporalmente el Bluetooth de la consola.",
        ),
    },
    "crossmix": {
        "ko": (
            "CrossMix 단축키",
            "CrossMix-OS 1.3.0을 따로 설치한 경우에만 해당하는 RetroArch 기본 단축키입니다.",
            (
                ("버전 확인", "App에 System Tools가 있다면 PC에서 카드의 System/usr/trimui/crossmix-version.txt 파일을 열어 버전을 확인하세요."),
                ("빈 슬롯에 저장", "MENU를 누른 채 십자키 좌우로 저장 슬롯을 고르세요. 빈 슬롯을 확인하고 MENU + R2를 누르면 현재 장면이 저장됩니다."),
                ("저장한 장면 불러오기", "같은 슬롯을 선택한 뒤 MENU + L2를 누르세요. 현재 진행 중인 화면이 저장했던 장면으로 바뀝니다."),
            ),
            "순정 펌웨어나 PPSSPP, DraStic에서는 단축키가 다를 수 있습니다. 확실하지 않으면 화면의 메뉴를 사용하세요.",
        ),
        "en": (
            "CrossMix shortcuts",
            "These RetroArch defaults apply only if you installed the optional CrossMix-OS 1.3.0.",
            (
                ("Check the version", "If you see System Tools under App, open System/usr/trimui/crossmix-version.txt on the card using a PC to check the CrossMix version."),
                ("Save to an empty slot", "Hold MENU and press left or right on the D-pad to choose a slot. Make sure it’s empty, then press MENU + R2 to save the current state."),
                ("Load a state", "Select the same slot and press MENU + L2. The saved state replaces the current scene."),
            ),
            "Stock firmware, PPSSPP and DraStic may use different shortcuts. Use the on-screen menu if you’re unsure.",
        ),
        "zh": (
            "CrossMix 快捷键",
            "以下是 RetroArch 的默认快捷键，仅适用于另行安装了 CrossMix-OS 1.3.0 的掌机。",
            (
                ("确认版本", "如果应用（App）中有 System Tools，可以用电脑打开卡上的 System/usr/trimui/crossmix-version.txt 文件，确认 CrossMix 版本。"),
                ("保存到空槽位", "按住 MENU，按十字键的左或右选择槽位。确认槽位为空后，按 MENU + R2 保存当前状态。"),
                ("读取即时存档", "选择同一个槽位，按 MENU + L2。游戏会回到存档时的画面，当前进度会被替换。"),
            ),
            "原厂系统、PPSSPP 和 DraStic 的快捷键可能不同。不确定时，请使用屏幕上的菜单。",
        ),
        "ja": (
            "CrossMix の操作",
            "ここで紹介する RetroArch の初期設定は、別途 CrossMix-OS 1.3.0 を導入した場合に限ります。",
            (
                ("バージョンの確認", "App に System Tools があれば、PC でカード内の System/usr/trimui/crossmix-version.txt を開き、CrossMix のバージョンを確認します。"),
                ("空きスロットに保存する", "MENU を押しながら十字キーの左右でスロットを選びます。空きスロットを確認し、MENU + R2 で現在の状態を保存します。"),
                ("保存した状態を読み込む", "同じスロットを選び、MENU + L2 を押します。現在のプレイ状況が保存時の状態に置き換わります。"),
            ),
            "標準ファームウェアや PPSSPP、DraStic では操作が異なる場合があります。迷ったら画面のメニューを使ってください。",
        ),
        "es": (
            "Atajos de CrossMix",
            "Estos atajos predeterminados de RetroArch solo se aplican si instalaste CrossMix-OS 1.3.0 por tu cuenta.",
            (
                ("Comprueba la versión", "Si ves System Tools en App, abre en el PC el archivo System/usr/trimui/crossmix-version.txt de la tarjeta para consultar la versión de CrossMix."),
                ("Guarda en una ranura libre", "Mantén pulsado MENU y usa la izquierda o la derecha de la cruceta para elegir una ranura. Comprueba que esté vacía y pulsa MENU + R2 para guardar el estado."),
                ("Carga el estado", "Selecciona la misma ranura y pulsa MENU + L2. Volverás al punto guardado y perderás el progreso actual que no hayas guardado."),
            ),
            "Los atajos pueden ser distintos en el sistema original, PPSSPP o DraStic. Si tienes dudas, usa el menú en pantalla.",
        ),
    },
    "update": {
        "ko": (
            "펌웨어 확인",
            "업데이트하기 전에 본체 모델과 현재 버전을 확인하고 변경 사항을 읽어 보세요.",
            (
                ("본체 정보 찾기", "Settings → Device Information에서 펌웨어 버전을 확인하세요. 이 안내는 Smart Pro 모델 TG5040용입니다."),
                ("공식 배포 파일 구분", "GitHub의 trimui/firmware_smartpro에서 Releases를 열어 TG5040용 안내를 읽습니다. trimui/assets_smartpro는 카드에 넣는 앱과 실행기 패키지입니다."),
                ("업데이트 전 준비", "카드 전체를 PC에 백업하고 본체를 충분히 충전한 뒤 해당 버전의 공식 절차를 따르세요. CrossMix를 쓴다면 호환 여부도 먼저 확인하세요."),
            ),
            "순정 펌웨어 업데이트에는 FAT32 카드가 필요합니다. 게임 카드가 다른 형식이라면 원본은 그대로 두고 별도의 빈 FAT32 카드를 준비하세요. 업데이트가 시작되면 재부팅이 끝날 때까지 전원을 끄거나 카드를 빼지 마세요.",
        ),
        "en": (
            "Firmware version",
            "Check your model, current version and the release notes before deciding whether to update.",
            (
                ("Find your version", "Open Settings → Device Information to check the firmware version. This guide covers the Smart Pro model TG5040."),
                ("Identify the right package", "On GitHub, open Releases in trimui/firmware_smartpro and read the TG5040 instructions. The separate trimui/assets_smartpro package contains apps and launchers for the card."),
                ("Prepare for an update", "Back up the entire card to your PC and charge the handheld before following the official steps for that release. If you use CrossMix, check compatibility first."),
            ),
            "Stock firmware updates require a FAT32 card. If your game card uses another format, keep it intact and use a separate empty FAT32 card. Once the update starts, leave the handheld on and the card inserted until the restart finishes.",
        ),
        "zh": (
            "查看固件版本",
            "更新前请先核对机型和当前版本，阅读更新说明后再决定是否升级。",
            (
                ("查看设备信息", "打开设置（Settings）→ 设备信息（Device Information）查看固件版本。本指南适用于 Smart Pro 型号 TG5040。"),
                ("区分官方安装包", "在 GitHub 上打开 trimui/firmware_smartpro 的 Releases 页面，阅读 TG5040 的说明。另一个项目 trimui/assets_smartpro 提供卡上的应用和启动程序。"),
                ("更新前的准备", "把整张卡备份到电脑，给掌机充足电，再按对应版本的官方说明操作。使用 CrossMix 时，请先确认兼容性。"),
            ),
            "更新原厂固件需要 FAT32 卡。如果游戏卡使用其他格式，请保留原卡，另备一张空白 FAT32 卡。更新开始后，请等到掌机重启完成。期间请勿关机或拔卡。",
        ),
        "ja": (
            "ファームウェア",
            "更新する前に、本体の型番と現在のバージョン、変更内容を確認します。",
            (
                ("バージョンを確認する", "設定（Settings）→ 本体情報（Device Information）でファームウェアのバージョンを確認します。このガイドの対象は Smart Pro の TG5040 です。"),
                ("公式の配布物を見分ける", "GitHub の trimui/firmware_smartpro で Releases を開き、TG5040 向けの説明を読みます。trimui/assets_smartpro はカード用のアプリやランチャーの配布先です。"),
                ("更新の準備", "カード全体を PC にバックアップし、十分に充電してから、そのバージョンの公式手順に従います。CrossMix を使っている場合は先に互換性を確認してください。"),
            ),
            "純正ファームウェアの更新には FAT32 カードが必要です。ゲーム用カードの形式が異なる場合は、そのまま保管し、別の空の FAT32 カードを用意してください。更新が始まったら、再起動が完了するまで電源を切ったりカードを抜いたりしないでください。",
        ),
        "es": (
            "Versión del firmware",
            "Antes de actualizar, comprueba el modelo, la versión instalada y los cambios que incluye la nueva versión.",
            (
                ("Consulta la versión", "Abre Ajustes (Settings) → Información del dispositivo (Device Information) para ver la versión del firmware. Esta guía corresponde al modelo Smart Pro TG5040."),
                ("Elige el paquete correcto", "En GitHub, abre la sección Releases de trimui/firmware_smartpro y lee las instrucciones para el TG5040. El paquete de trimui/assets_smartpro contiene aplicaciones y lanzadores para la tarjeta."),
                ("Prepara la actualización", "Copia toda la tarjeta al PC y carga bien la consola antes de seguir las instrucciones oficiales de esa versión. Si usas CrossMix, comprueba primero la compatibilidad."),
            ),
            "Para actualizar el firmware oficial necesitas una tarjeta FAT32. Si tu tarjeta de juegos tiene otro formato, consérvala intacta y usa otra tarjeta FAT32 vacía. Una vez iniciada la actualización, no apagues la consola ni retires la tarjeta hasta que termine de reiniciarse.",
        ),
    },
    "trouble": {
        "ko": (
            "문제 해결",
            "한 게임에서만 문제가 생기는지, 본체 전체에 문제가 있는지부터 확인하세요.",
            (
                ("게임이나 기종이 안 보일 때", "게임이 빠졌다면 MENU → Refresh Roms로 목록을 갱신합니다. 기종이 빠졌다면 기종 아이콘 화면에서 MENU → Edit를 열고 A로 해당 기종을 체크한 뒤 B를 누르고 OK에서 A로 저장하세요."),
                ("한 게임만 화면이 검을 때", "같은 기종의 다른 게임을 실행해 보세요. 다른 게임은 된다면 문제가 있는 게임의 파일 형식과 필요한 BIOS를 확인하고, 목록에서 X를 눌러 다른 실행기가 있는지 보세요."),
                ("저장 파일이 안 보일 때", "새로 저장하기 전에 카드를 백업하세요. 원래 게임 파일명과 실행기가 맞는지 확인하고 게임 내 저장은 Continue에서, 상태 저장은 기존 슬롯에서 찾으세요."),
                ("본체가 켜지지 않을 때", "업데이트 중이 아닌지 확인한 후 POWER를 짧게 눌러 대기 모드인지 확인하세요. 꺼진 상태라면 하단 DC 단자로 충분히 충전하고 다시 켜 보세요."),
            ),
            "원본 카드를 포맷하거나 초기화하기 전에 별도 사본을 확보하세요. 충전 후에도 반응이 없으면 판매처나 제조사에 문의하세요.",
        ),
        "en": (
            "Troubleshooting",
            "First check whether the problem affects one game or the entire handheld.",
            (
                ("Missing games or systems", "For missing games, use MENU → Refresh Roms. For a missing system, open MENU → Edit on the system icons screen, tick it with A, press B, then confirm OK with A."),
                ("One game shows a black screen", "Try another game for the same system. If it works, check the first game’s format and any required BIOS, then press X in the game list to look for another launcher."),
                ("Missing progress", "Back up the card before saving again. Check the original game filename and emulator, then look under Continue for in-game saves or in the original slot for save states."),
                ("The handheld won’t start", "Check that no update is running, then tap POWER to see if the handheld is asleep. If it’s off, charge it through the bottom DC port before trying again."),
            ),
            "Keep a separate backup before formatting or resetting anything. If charging doesn’t help, contact the seller or manufacturer.",
        ),
        "zh": (
            "故障排查",
            "先判断问题只出现在某个游戏里，还是影响了整台掌机。",
            (
                ("游戏或平台不见了", "缺少游戏时，选择 MENU → Refresh Roms 刷新列表。缺少平台时，在平台图标界面打开 MENU → Edit，按 A 勾选该平台，按 B 返回，再选中 OK 并按 A 保存。"),
                ("只有一个游戏黑屏", "试试同一平台的其他游戏。如果其他游戏正常，请检查原游戏的文件格式和所需的 BIOS，然后在游戏列表中按 X 查看其他启动选项。"),
                ("找不到存档", "先备份存储卡，避免新存档覆盖原进度。核对原来的游戏文件名和模拟器，普通存档从游戏内的 Continue 读取，即时存档则在原槽位查找。"),
                ("掌机无法开机", "确认没有正在更新后，短按 POWER，看看掌机是否处于待机状态。如果已关机，用底部的 DC 接口充分充电后再开机。"),
            ),
            "格式化或重置前请另存一份备份。充电后仍无反应，请联系卖家或厂商。",
        ),
        "ja": (
            "困ったときは",
            "特定のゲームだけで起きる問題か、本体全体の問題かを切り分けます。",
            (
                ("ゲームや機種が見つからない", "ゲームが表示されないときは MENU → Refresh Roms で一覧を更新します。機種が見当たらない場合は機種アイコン画面の MENU → Edit で A を押してチェックを入れ、B で戻り、OK を選んで A で保存します。"),
                ("特定のゲームだけ画面が暗い", "同じ機種の別のゲームを試します。ほかのゲームが動く場合はファイル形式や必要な BIOS を確認し、ゲーム一覧で X を押して別の起動方法があるか確認します。"),
                ("セーブが見つからない", "新しく保存する前にカードをバックアップし、元のゲームファイル名とエミュレーターを確認します。通常のセーブはゲーム内の Continue、ステートセーブは元のスロットを探します。"),
                ("電源が入らない", "更新中でないことを確認し、POWER を短く押してスリープ中か確かめます。電源が切れていたら、底面の DC 端子から十分に充電し、再度起動します。"),
            ),
            "初期化やフォーマットの前に別の場所にバックアップを残してください。充電後も反応しないときは販売店かメーカーに相談してください。",
        ),
        "es": (
            "Resolver problemas",
            "Comprueba primero si el problema afecta a un solo juego o a toda la consola.",
            (
                ("Faltan juegos o plataformas", "Si faltan juegos, usa MENU → Refresh Roms. Si falta una plataforma, abre MENU → Edit en la pantalla de iconos de plataformas, márcala con A, pulsa B y confirma con A en OK."),
                ("Un juego se queda en negro", "Prueba otro juego de la misma plataforma. Si funciona, revisa el formato y la BIOS que requiere el primero y pulsa X en la lista para ver si hay otras opciones de inicio."),
                ("No aparece la partida", "Haz una copia de la tarjeta antes de volver a guardar. Comprueba el nombre original del archivo y el emulador, luego busca la partida en Continue o el estado guardado en su ranura original."),
                ("La consola no se enciende", "Comprueba que no haya una actualización en curso y pulsa brevemente POWER por si está en reposo. Si está apagada, cárgala bien por el puerto DC inferior y vuelve a encenderla."),
            ),
            "Conserva una copia aparte antes de formatear o restablecer el sistema. Si sigue sin responder tras cargarla, consulta al vendedor o al fabricante.",
        ),
    },
}
