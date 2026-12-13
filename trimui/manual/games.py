"""Offline Smart Pro instructions for the stock card layout and popular emulators."""

TOPICS = {
    "usb": {
        "ko": (
            "PC와 연결하기",
            "게임을 저장하고 종료한 뒤, USB 케이블과 카드 리더기 중 한 가지 방법을 선택하세요.",
            (
                ("본체를 USB로 연결", "카드를 꽂고 본체를 켠 상태에서 App → USB Storage를 여세요. 아래쪽 DC 단자와 PC를 데이터 전송용 USB-C 케이블로 연결하세요."),
                ("카드 리더기로 연결", "본체 전원을 완전히 끈 뒤 TF 슬롯에서 microSD 카드를 빼서 리더기에 넣으세요. PC에서 포맷하라는 창이 뜨면 취소하세요."),
                ("안전하게 분리", "파일 복사가 끝나면 PC에서 해당 드라이브를 꺼내세요. 분리해도 된다는 안내가 뜨면 USB 모드를 종료하고 케이블을 빼거나, 전원이 꺼진 본체에 카드를 다시 넣으세요."),
            ),
            "충전만 된다면 케이블의 데이터 전송 지원 여부를 확인하세요. USB Storage가 USB Card Reader Mode로 표시되기도 합니다.",
        ),
        "en": (
            "Connect to a PC",
            "Save and exit your game, then choose either a USB cable or a card reader.",
            (
                ("Use a USB cable", "With the card inserted and the console on, open App → USB Storage. Connect the bottom DC port to the PC with a USB-C data cable."),
                ("Use a card reader", "Power off the console completely. Take the microSD card out of the TF slot, insert it into the reader and cancel any prompt to format it."),
                ("Eject safely", "When copying is complete, eject the drive on the PC. Once it is safe to disconnect, leave USB mode and unplug the cable, or put the card back in the powered-off console."),
            ),
            "If the device only charges, check that the cable carries data. USB Storage may be called USB Card Reader Mode.",
        ),
        "zh": (
            "连接电脑",
            "先保存游戏并退出，再选择用 USB 数据线或读卡器连接电脑。",
            (
                ("用 USB 数据线连接", "插好存储卡并开机，打开 App → USB Storage。用支持数据传输的 USB-C 线将机身底部的 DC 接口连接到电脑。"),
                ("用读卡器连接", "完全关机后，从 TF 卡槽取出 microSD 卡，插入读卡器。如果电脑提示格式化，请取消。"),
                ("安全断开连接", "复制完成后，先在电脑上弹出对应的驱动器。确认可以安全移除后，退出 USB 模式并拔线，或将卡插回已关机的游戏机。"),
            ),
            "如果只能充电，请确认线缆支持数据传输。部分版本的 USB Storage 叫作 USB Card Reader Mode。",
        ),
        "ja": (
            "PC に接続する",
            "ゲームをセーブして終了し、USB ケーブルかカードリーダーを使って接続します。",
            (
                ("USB ケーブルを使う", "カードを入れたまま本体の電源を入れ、App → USB Storage を開きます。データ転送用の USB-C ケーブルで底面の DC 端子と PC をつなぎます。"),
                ("カードリーダーを使う", "本体の電源を完全に切り、TF スロットから microSD カードを取り出してリーダーに挿します。フォーマットを求められたらキャンセルしてください。"),
                ("安全に取り外す", "コピーが終わったら、PC でドライブの取り出し操作をします。安全に取り外せることを確認し、USB モードを終了してケーブルを抜くか、電源を切った本体にカードを戻します。"),
            ),
            "充電しかできない場合は、ケーブルがデータ転送に対応しているか確認してください。USB Storage は USB Card Reader Mode と表示されることもあります。",
        ),
        "es": (
            "Conexión al PC",
            "Guarda la partida y sal del juego. Puedes usar un cable USB o un lector de tarjetas.",
            (
                ("Con un cable USB", "Con la tarjeta insertada y la consola encendida, abre App → USB Storage. Conecta el puerto DC de la parte inferior al PC con un cable USB-C de datos."),
                ("Con un lector", "Apaga la consola por completo. Saca la microSD de la ranura TF e insértala en el lector. Si el PC te pide que la formatees, cancela la operación."),
                ("Desconexión segura", "Cuando termine la copia, expulsa la unidad desde el PC y espera la confirmación. Sal del modo USB y desconecta el cable o vuelve a insertar la tarjeta con la consola apagada."),
            ),
            "Si la consola solo se carga, comprueba que el cable transfiera datos. USB Storage también puede aparecer como USB Card Reader Mode.",
        ),
    },
    "library": {
        "ko": (
            "게임과 표지 추가",
            "게임 파일을 카드의 기종별 폴더에 복사한 다음 본체에서 목록을 갱신하세요.",
            (
                ("게임 파일 복사", "예를 들어 GBA 게임을 Roms/GBA/Sky.gba로 복사하세요. 일반적으로 .nds는 Roms/NDS, PSP의 .iso와 .cso는 Roms/PSP에 넣습니다."),
                ("표지 연결", "표지도 넣으려면 파일 이름을 게임과 맞추세요. 위 예시의 표지 경로는 Imgs/GBA/Sky.png입니다."),
                ("본체에서 목록 갱신", "카드를 안전하게 분리하고 본체에서 기종 아이콘이 보이는 Game 탭을 여세요. MENU → Refresh Roms를 선택한 뒤 GBA에서 Sky를 찾아 실행하세요."),
            ),
            "폴더가 다르다면 Emus 아래 해당 기종의 config.json을 열어 rompath(게임), imgpath(표지), extlist(확장자)를 확인하세요.",
        ),
        "en": (
            "Games and covers",
            "Copy the game to its system folder on the card, then refresh the list on the console.",
            (
                ("Copy a game", "For example, copy a GBA game to Roms/GBA/Sky.gba. Typical folders are Roms/NDS for .nds files and Roms/PSP for PSP games in .iso or .cso format."),
                ("Add a cover", "Give the PNG image the same base name as the game. For this example, put it at Imgs/GBA/Sky.png."),
                ("Refresh the list", "Eject the card safely and return to the console. On the Game tab, with the system icons in view, choose MENU → Refresh Roms, then open GBA and launch Sky."),
            ),
            "If your folders differ, check the system’s config.json under Emus. Look for rompath (games), imgpath (covers) and extlist (file extensions).",
        ),
        "zh": (
            "添加游戏和封面",
            "把游戏文件复制到卡上对应平台的文件夹，再在游戏机上刷新列表。",
            (
                ("复制游戏", "例如，将 GBA 游戏复制到 Roms/GBA/Sky.gba。通常 .nds 文件放在 Roms/NDS，PSP 的 .iso 和 .cso 文件放在 Roms/PSP。"),
                ("添加封面", "给 PNG 封面和游戏取相同的文件名，只保留不同的扩展名。这个例子的封面放在 Imgs/GBA/Sky.png。"),
                ("刷新游戏列表", "安全弹出存储卡后，回到游戏机的 Game 选项卡。在显示平台图标的页面选择 MENU → Refresh Roms，再进入 GBA 找到并启动 Sky。"),
            ),
            "如果文件夹不同，请查看 Emus 下对应平台的 config.json，核对 rompath（游戏）、imgpath（封面）和 extlist（扩展名）。",
        ),
        "ja": (
            "ゲームと表紙の追加",
            "カードの機種別フォルダーにゲームをコピーし、本体で一覧を更新します。",
            (
                ("ゲームをコピーする", "例えば GBA のゲームを Roms/GBA/Sky.gba としてコピーします。通常、.nds は Roms/NDS、PSP の .iso と .cso は Roms/PSP に入れます。"),
                ("表紙を付ける", "PNG 画像の名前を拡張子以外はゲームと同じにします。この例では Imgs/GBA/Sky.png に保存します。"),
                ("ゲーム一覧を更新する", "カードを安全に取り外し、本体の Game タブを開きます。機種アイコンが並ぶ画面で MENU → Refresh Roms を選び、GBA から Sky を起動します。"),
            ),
            "フォルダーが異なる場合は、Emus 内の機種別の config.json で rompath（ゲーム）、imgpath（表紙）、extlist（拡張子）を確認してください。",
        ),
        "es": (
            "Juegos y carátulas",
            "Copia el juego a la carpeta de su plataforma en la tarjeta y actualiza la lista en la consola.",
            (
                ("Copia el juego", "Por ejemplo, guarda un juego de GBA en Roms/GBA/Sky.gba. Los archivos .nds suelen ir en Roms/NDS y los juegos de PSP en formato .iso o .cso, en Roms/PSP."),
                ("Añade una carátula", "Usa el mismo nombre que el juego, con la extensión .png. En este ejemplo, guarda la imagen en Imgs/GBA/Sky.png."),
                ("Actualiza la lista", "Expulsa la tarjeta de forma segura y vuelve a la consola. En la pestaña Game, con los iconos de las plataformas a la vista, elige MENU → Refresh Roms. Abre GBA e inicia Sky."),
            ),
            "Si las carpetas son distintas, consulta el archivo config.json de la plataforma en Emus. Busca rompath (juegos), imgpath (carátulas) y extlist (extensiones).",
        ),
    },
    "card": {
        "ko": (
            "microSD 옮기기",
            "원본 카드를 보관하고 PC에 만든 전체 백업으로 새 카드를 준비하세요.",
            (
                ("숨긴 파일까지 복사", "파일 탐색기에서 숨긴 항목 표시를 켜세요. 카드 안의 모든 파일과 폴더를 PC의 빈 폴더에 복사하고 오류가 없는지 확인하세요."),
                ("저장 데이터 확인", "RetroArch는 RetroArch/.retroarch/ 아래의 saves와 states, DraStic은 Emus/NDS/drastic/ 아래의 backup과 savestates, PPSSPP는 .config/ppsspp/PSP/ 아래의 SAVEDATA와 PPSSPP_STATE를 확인하세요. Roms 안에 저장하는 게임도 있습니다."),
                ("새 카드 준비", "원본을 분리하고 충분한 용량의 빈 FAT32 카드에 백업 폴더 안의 내용물을 복사하세요. 카드를 열었을 때 Roms, Emus, RetroArch가 바로 보여야 합니다. FAT32는 파일 하나의 크기가 4 GiB 미만이어야 합니다."),
                ("이어 하기 확인", "새 카드를 안전하게 꺼내 전원이 꺼진 본체에 넣으세요. 게임을 실행해 Continue로 기존 진행 상황이 열리는지 확인하세요."),
            ),
            "포맷하면 해당 카드의 데이터가 지워집니다. 새 카드에서 저장이 보이지 않으면 덮어쓰지 말고 원본과 경로를 비교하세요.",
        ),
        "en": (
            "Move to a new card",
            "Keep the original microSD intact and use a full backup on your PC to set up the new card.",
            (
                ("Include hidden files", "Enable hidden items in File Explorer. Copy everything on the card to an empty folder on the PC and check for errors."),
                ("Check your saves", "Check saves and states under RetroArch/.retroarch/, backup and savestates under Emus/NDS/drastic/, and SAVEDATA and PPSSPP_STATE under .config/ppsspp/PSP/. Some games also save under Roms."),
                ("Prepare the new card", "Disconnect the original card. Copy the contents of the backup folder to an empty FAT32 card with enough space. Roms, Emus and RetroArch should appear at the top level. On FAT32, each file must be smaller than 4 GiB."),
                ("Test your progress", "Eject the new card and insert it with the console powered off. Start a game and use Continue to check your progress."),
            ),
            "Formatting erases the card. If progress is missing, compare the paths with the original before writing any new saves.",
        ),
        "zh": (
            "更换 microSD 卡",
            "保留原卡，先在电脑上完整备份，再用备份准备新卡。",
            (
                ("复制隐藏文件", "在文件资源管理器中显示隐藏的项目。将卡上的全部内容复制到电脑的空文件夹中，确认复制时没有报错。"),
                ("检查存档", "检查 RetroArch/.retroarch/ 下的 saves 和 states、Emus/NDS/drastic/ 下的 backup 和 savestates，以及 .config/ppsspp/PSP/ 下的 SAVEDATA 和 PPSSPP_STATE。部分游戏也会在 Roms 中存档。"),
                ("准备新卡", "断开原卡，将备份文件夹里的内容复制到空间足够的 FAT32 空卡。打开卡的根目录就应能看到 Roms、Emus 和 RetroArch。FAT32 卡上的每个文件都必须小于 4 GiB。"),
                ("验证进度", "安全弹出新卡，关机后插入游戏机。开机启动游戏，选择 Continue 检查进度。"),
            ),
            "格式化会清除卡上的数据。如果看不到存档，请先对照原卡检查路径，避免覆盖原有进度。",
        ),
        "ja": (
            "microSD の移行",
            "元のカードはそのまま残し、PC に作ったバックアップから新しいカードに移行します。",
            (
                ("隠しファイルもコピーする", "エクスプローラーで隠しファイルを表示します。カードの中身をすべて PC の空のフォルダーにコピーし、エラーがないか確認します。"),
                ("セーブデータを確認する", "RetroArch/.retroarch/ 内の saves と states、Emus/NDS/drastic/ 内の backup と savestates、.config/ppsspp/PSP/ 内の SAVEDATA と PPSSPP_STATE を確認します。Roms 内に保存するゲームもあります。"),
                ("新しいカードにコピーする", "元のカードを取り外し、容量に余裕のある空の FAT32 カードにバックアップフォルダーの中身をコピーします。カードの直下に Roms、Emus、RetroArch が並ぶようにします。FAT32 では各ファイルのサイズが 4 GiB 未満である必要があります。"),
                ("続きから遊べるか試す", "新しいカードを安全に取り外し、電源を切った本体に挿します。ゲームを起動し、Continue で進み具合を確認します。"),
            ),
            "フォーマットするとカードのデータは消えます。セーブが見つからない場合は、上書きする前に元のカードと保存先を比べてください。",
        ),
        "es": (
            "Cambiar la microSD",
            "Conserva intacta la tarjeta original y prepara la nueva a partir de una copia completa en el PC.",
            (
                ("Incluye los archivos ocultos", "Activa la vista de elementos ocultos en el Explorador de archivos. Copia todo el contenido de la tarjeta a una carpeta vacía del PC y comprueba que no haya errores."),
                ("Comprueba las partidas", "Revisa saves y states en RetroArch/.retroarch/, backup y savestates en Emus/NDS/drastic/ y SAVEDATA y PPSSPP_STATE en .config/ppsspp/PSP/. Algunos juegos también guardan partidas en Roms."),
                ("Prepara la nueva tarjeta", "Retira la original y copia el contenido de la carpeta de respaldo a una tarjeta FAT32 vacía con espacio suficiente. Al abrirla deberías ver Roms, Emus y RetroArch en la raíz. En FAT32, cada archivo debe ocupar menos de 4 GiB."),
                ("Prueba una partida", "Expulsa la nueva tarjeta e insértala con la consola apagada. Abre un juego y elige Continue para comprobar tu progreso."),
            ),
            "Formatear borra los datos de la tarjeta. Si falta alguna partida, compara las rutas con las de la original antes de volver a guardar.",
        ),
    },
    "retroarch": {
        "ko": (
            "RetroArch 설정",
            "RetroArch로 실행한 게임에서 화면 비율과 버튼 배치를 조정할 수 있습니다.",
            (
                ("빠른 메뉴 열기", "게임 중 MENU를 누르고 Advanced Menu가 보이면 선택하세요. RetroArch 화면에서 Quick Menu를 찾으세요."),
                ("화면 비율 맞추기", "Quick Menu에서 한 단계 나와 Settings → Video → Scaling → Aspect Ratio를 여세요. 화면이 좌우로 늘어나 보이면 Core Provided를 선택해 보세요."),
                ("이 게임의 버튼 바꾸기", "Quick Menu → Controls → Port 1 Controls에서 버튼을 바꾸세요. Controls로 돌아가 Manage Remap Files가 있으면 열고 Save Game Remap File을 선택하세요."),
            ),
            "20250430 순정 SD 기본팩에서는 B를 누른 채 MENU를 눌러도 RetroArch 메뉴가 열립니다.",
        ),
        "en": (
            "RetroArch settings",
            "Adjust the picture and button layout in games that run through RetroArch.",
            (
                ("Open the quick menu", "During play, press MENU and choose Advanced Menu if available. Look for Quick Menu in RetroArch."),
                ("Correct a stretched picture", "Back out of Quick Menu and open Settings → Video → Scaling → Aspect Ratio. Try Core Provided to use the emulator core’s preferred proportions."),
                ("Change buttons for this game", "Edit the assignments under Quick Menu → Controls → Port 1 Controls. Return to Controls, open Manage Remap Files if shown, then choose Save Game Remap File."),
            ),
            "With the 20250430 stock SD base package, you can also hold B and press MENU to open RetroArch’s own menu.",
        ),
        "zh": (
            "RetroArch 设置",
            "使用 RetroArch 运行游戏时，可以调整画面比例和按键布局。",
            (
                ("打开快捷菜单", "游戏中按 MENU，看到 Advanced Menu 时选择它。进入 RetroArch 后找到 Quick Menu。"),
                ("调整画面比例", "从 Quick Menu 返回上一级，打开 Settings → Video → Scaling → Aspect Ratio。画面被横向拉伸时，可以试试 Core Provided。"),
                ("单独修改本游戏的按键", "在 Quick Menu → Controls → Port 1 Controls 中调整按键。返回 Controls，如果有 Manage Remap Files，先打开它，再选择 Save Game Remap File。"),
            ),
            "使用 20250430 版官方 SD 卡基础包时，也可以按住 B 再按 MENU 打开 RetroArch 原生菜单。",
        ),
        "ja": (
            "RetroArch の設定",
            "RetroArch で起動したゲームでは、画面の比率やボタン配置を調整できます。",
            (
                ("クイックメニューを開く", "プレイ中に MENU を押し、Advanced Menu があれば選びます。RetroArch の画面で Quick Menu を探します。"),
                ("画面の比率を調整する", "Quick Menu から一つ戻り、Settings → Video → Scaling → Aspect Ratio を開きます。横に伸びて見える場合は Core Provided を試してください。"),
                ("このゲームのボタンを変える", "Quick Menu → Controls → Port 1 Controls で割り当てを変更します。Controls に戻り、Manage Remap Files があれば開いて Save Game Remap File を選びます。"),
            ),
            "公式 SD カード基本パックの 20250430 版では、B を押しながら MENU を押しても RetroArch のメニューを開けます。",
        ),
        "es": (
            "Ajustes de RetroArch",
            "En los juegos que usan RetroArch puedes ajustar la imagen y la distribución de los botones.",
            (
                ("Abre el menú rápido", "Durante la partida, pulsa MENU y elige Advanced Menu si aparece. Busca Quick Menu en RetroArch."),
                ("Corrige la proporción de la imagen", "Retrocede un nivel desde Quick Menu y abre Settings → Video → Scaling → Aspect Ratio. Si la imagen se ve estirada, prueba Core Provided."),
                ("Cambia los botones de este juego", "Ajusta los botones en Quick Menu → Controls → Port 1 Controls. Vuelve a Controls, abre Manage Remap Files si aparece y elige Save Game Remap File."),
            ),
            "Con el paquete oficial de la tarjeta SD de 20250430 también puedes mantener pulsado B y pulsar MENU para abrir el menú de RetroArch.",
        ),
    },
    "psp": {
        "ko": (
            "PSP가 느릴 때",
            "PPSSPP에서 한 번에 한 가지 설정만 바꾸고 같은 장면을 다시 플레이해 보세요.",
            (
                ("게임별 설정 만들기", "게임 중 MENU로 PPSSPP 일시 정지 화면을 열고 Create game config를 선택하세요. 이미 설정이 있으면 게임을 종료하지 말고 Settings를 여세요."),
                ("해상도 낮추기", "Settings → Graphics → Rendering resolution에서 1× PSP를 선택하세요. 게임으로 돌아가 움직임과 소리가 자연스러운지 확인하세요."),
                ("여전히 느리다면", "Graphics에서 Frame skipping을 1로 시험해 보세요. 움직임이 더 끊겨 보이면 Off로 되돌리세요."),
            ),
            "1배에서 부드럽게 움직인다면 2배로 높여 비교해 보세요. 소리가 끊기면 1배로 되돌리세요.",
        ),
        "en": (
            "Slow PSP games",
            "Change one PPSSPP setting at a time and replay the same scene to compare.",
            (
                ("Create a game profile", "Press MENU during play to open the PPSSPP pause screen. Choose Create game config if needed, then open Settings without exiting the game."),
                ("Lower the resolution", "In Settings → Graphics → Rendering resolution, choose 1× PSP. Resume and check the motion and sound."),
                ("If it still runs slowly", "Under Graphics, try setting Frame skipping to 1. Switch it back to Off if movement looks too choppy."),
            ),
            "If the game runs smoothly at 1×, try 2× for a sharper picture. Go back to 1× if the sound starts to break up.",
        ),
        "zh": (
            "PSP 游戏卡顿",
            "每次只改一项 PPSSPP 设置，再回到同一场景比较效果。",
            (
                ("创建单独的游戏配置", "游戏中按 MENU 打开 PPSSPP 暂停画面。若尚无单独配置，选择 Create game config，然后直接进入 Settings，保持游戏运行。"),
                ("降低分辨率", "进入 Settings → Graphics → Rendering resolution，选择 1× PSP。返回游戏检查画面和声音是否流畅。"),
                ("仍然卡顿时", "在 Graphics 中尝试将 Frame skipping 设为 1。如果动作看起来更不连贯，请调回 Off。"),
            ),
            "如果 1 倍分辨率下运行流畅，可以尝试 2 倍，让画面更清晰。如果声音断断续续，请调回 1 倍。",
        ),
        "ja": (
            "PSP の動作が重い",
            "PPSSPP の設定を一つずつ変え、同じ場面で違いを比べます。",
            (
                ("ゲーム別の設定を作る", "プレイ中に MENU を押し、PPSSPP の一時停止画面を開きます。個別設定がなければ Create game config を選び、ゲームを終了せずに Settings を開きます。"),
                ("解像度を下げる", "Settings → Graphics → Rendering resolution で 1× PSP を選びます。ゲームに戻り、動きと音を確認します。"),
                ("まだ重い場合", "Graphics の Frame skipping を 1 にしてみます。動きがぎこちなくなったら Off に戻してください。"),
            ),
            "1 倍で滑らかに動くなら、2 倍にして画質を比べてみましょう。音が途切れる場合は 1 倍に戻してください。",
        ),
        "es": (
            "PSP va lenta",
            "Cambia un solo ajuste de PPSSPP cada vez y compara el resultado en la misma escena.",
            (
                ("Crea un perfil para el juego", "Pulsa MENU para abrir la pausa de PPSSPP. Si aún no tienes un perfil, elige Create game config. Abre Settings sin salir del juego."),
                ("Baja la resolución", "Ve a Settings → Graphics → Rendering resolution y elige 1× PSP. Reanuda la partida y comprueba la fluidez de la imagen y el sonido."),
                ("Si sigue yendo lento", "En Graphics, prueba a poner Frame skipping en 1. Si el movimiento se ve a saltos, vuelve a ponerlo en Off."),
            ),
            "Si el juego va fluido a 1×, prueba con 2× para mejorar la nitidez. Vuelve a 1× si el sonido se entrecorta.",
        ),
    },
    "ds": {
        "ko": (
            "닌텐도 DS와 오락실",
            "DS는 두 화면의 배치를, 오락실 게임은 동전 투입 버튼을 먼저 확인하세요.",
            (
                ("DS 화면 배치", "MENU로 DraStic을 열고 Change Options → Video options를 찾으세요. Screen orientation은 화면 배치를, Screen swap은 두 화면의 순서를 바꿉니다."),
                ("화면 전환 버튼", "Configure Controls → Extra Controls → Swap Screens에서 어떤 버튼이 지정됐는지 확인하세요. Return to game으로 돌아가 시험해 보세요."),
                ("오락실 게임 시작", "MAME나 FBNeo에서 INSERT COIN이 보이면 SELECT를 누르고 CREDIT가 늘어나면 START를 누르세요. 반응이 없으면 Quick Menu → Controls에서 Coin과 Start 배정을 확인하세요."),
            ),
            "오락실 게임이 열리지 않으면 ZIP 파일의 이름과 압축 상태를 유지한 채 실행기에 맞는 롬 세트인지 확인하세요.",
        ),
        "en": (
            "DS and arcade",
            "For DS games, set up the two screens. For arcade games, check the coin button.",
            (
                ("Arrange the DS screens", "Press MENU in DraStic and look under Change Options → Video options. Screen orientation changes the layout and Screen swap reverses the two screens."),
                ("Find the swap button", "Check the button assigned to Configure Controls → Extra Controls → Swap Screens. Choose Return to game to try it."),
                ("Start an arcade game", "When MAME or FBNeo shows INSERT COIN, press SELECT. Once CREDIT increases, press START. If nothing happens, check Coin and Start under Quick Menu → Controls."),
            ),
            "If an arcade game will not open, keep the ZIP intact with its original name and check that the ROM set matches the emulator.",
        ),
        "zh": (
            "任天堂 DS 与街机",
            "玩 DS 游戏时先调整双屏布局，玩街机游戏时先确认投币键。",
            (
                ("调整 DS 双屏布局", "在 DraStic 中按 MENU，打开 Change Options → Video options。用 Screen orientation 调整布局，用 Screen swap 对调两个画面。"),
                ("查看切屏按键", "在 Configure Controls → Extra Controls → Swap Screens 中查看对应按键。选择 Return to game 回到游戏试一下。"),
                ("开始街机游戏", "在 MAME 或 FBNeo 中看到 INSERT COIN 时按 SELECT。等 CREDIT 增加后按 START。如果没有反应，请在 Quick Menu → Controls 中核对 Coin 和 Start 的按键。"),
            ),
            "如果街机游戏无法启动，请保留原始 ZIP 文件及其名称，检查 ROM 集是否与模拟器匹配。",
        ),
        "ja": (
            "DS とアーケード",
            "DS では上下の画面配置を、アーケードではコイン投入ボタンを確認します。",
            (
                ("DS の画面配置", "DraStic で MENU を押し、Change Options → Video options を開きます。Screen orientation で配置を変え、Screen swap で画面を入れ替えます。"),
                ("切り替えボタンの確認", "Configure Controls → Extra Controls → Swap Screens で割り当てを確認します。Return to game でゲームに戻って試してください。"),
                ("アーケードゲームの開始", "MAME や FBNeo で INSERT COIN と出たら SELECT を押し、CREDIT が増えたら START を押します。反応しないときは Quick Menu → Controls で Coin と Start の割り当てを確認します。"),
            ),
            "アーケードゲームが起動しない場合は、ZIP の名前や中身を変えずに、対応する ROM セットか確認してください。",
        ),
        "es": (
            "DS y recreativas",
            "En DS, ajusta la disposición de las pantallas. En las recreativas, localiza el botón para insertar monedas.",
            (
                ("Coloca las pantallas de DS", "En DraStic, pulsa MENU y busca Change Options → Video options. Screen orientation cambia la disposición y Screen swap intercambia las pantallas."),
                ("Busca el botón de cambio", "Consulta la asignación en Configure Controls → Extra Controls → Swap Screens. Elige Return to game para probarla."),
                ("Inicia una partida de recreativa", "Cuando veas INSERT COIN en MAME o FBNeo, pulsa SELECT. Cuando aumente el contador CREDIT, pulsa START. Si no responde, revisa Coin y Start en Quick Menu → Controls."),
            ),
            "Si el juego de recreativa no arranca, conserva el ZIP sin modificar su nombre ni su contenido y comprueba que el conjunto de ROM sea compatible con el emulador.",
        ),
    },
    "discs": {
        "ko": (
            "PS1 디스크 교체",
            "여러 장짜리 게임을 PCSX ReARMed로 시작할 때는 디스크 목록을 만들어 두면 편리합니다.",
            (
                ("CUE와 BIN 모으기", "디스크별 .cue와 각 파일이 참조하는 모든 .bin을 같은 폴더에 두세요. 한 장짜리 게임은 .cue를 실행하세요."),
                ("여러 장을 한 목록으로", "같은 폴더에 Sky.m3u를 만들고 실제 .cue 파일명을 디스크 순서대로 한 줄에 하나씩 적으세요. 파일명 끝에 .txt가 붙지 않았는지 확인하세요. 목록에 안 뜨면 PS1 실행기의 extlist에 m3u가 있는지 확인한 뒤 지원하는 실행기에서 Sky.m3u를 여세요."),
                ("다음 디스크 넣기", "게임에서 교체를 요청하면 Quick Menu → Disc Control → Eject Disc를 선택하세요. Current Disc Index에서 다음 디스크를 고르고 Insert Disc를 누른 뒤 게임으로 돌아가세요."),
            ),
            "기존에 .cue로 시작했다면 실행 파일 이름이 바뀌면서 저장을 찾지 못할 수 있습니다. .m3u로 전환하기 전에 저장 데이터를 백업하세요.",
        ),
        "en": (
            "Change PS1 discs",
            "For a multi-disc game in PCSX ReARMed, prepare a playlist before starting.",
            (
                ("Keep CUE and BIN together", "Put each .cue file and every .bin file it references in the same folder. For a single disc, launch the .cue file."),
                ("Make a playlist", "Create Sky.m3u in that folder with one exact .cue filename per line in disc order. Check that the name does not end in .txt. Open Sky.m3u with a compatible launcher. If it is missing from the list, check for m3u in the PS1 launcher’s extlist."),
                ("Insert the next disc", "When the game asks, choose Quick Menu → Disc Control → Eject Disc. Pick the next disc under Current Disc Index, choose Insert Disc and resume play."),
            ),
            "If you previously launched a .cue file, changing the launch filename may hide your existing saves. Back them up before switching to .m3u.",
        ),
        "zh": (
            "PS1 换盘",
            "在 PCSX ReARMed 中玩多碟游戏时，建议先创建播放列表。",
            (
                ("放好 CUE 和 BIN 文件", "将每张光盘的 .cue 文件及其引用的全部 .bin 文件放在同一文件夹内。单碟游戏直接启动 .cue 文件即可。"),
                ("创建多碟列表", "在同一文件夹创建 Sky.m3u，按光盘顺序逐行写入完整的 .cue 文件名。确保文件名末尾没有 .txt。用支持该格式的启动器打开 Sky.m3u。如果列表中找不到它，请查看 PS1 启动器的 extlist 是否包含 m3u。"),
                ("插入下一张光盘", "游戏提示换盘时，选择 Quick Menu → Disc Control → Eject Disc。在 Current Disc Index 中选择下一张光盘，再选 Insert Disc 并返回游戏。"),
            ),
            "如果之前通过 .cue 启动，改用不同的文件名可能会导致游戏找不到原存档。切换到 .m3u 前请先备份存档。",
        ),
        "ja": (
            "PS1 のディスク交換",
            "PCSX ReARMed で複数枚組のゲームを始めるときは、先にプレイリストを作っておくと便利です。",
            (
                ("CUE と BIN をまとめる", "各ディスクの .cue と、そこから参照するすべての .bin を同じフォルダーに置きます。1 枚だけなら .cue を起動します。"),
                ("プレイリストを作る", "同じフォルダーに Sky.m3u を作り、各 .cue の正確なファイル名をディスク順に 1 行ずつ書きます。末尾に .txt が付いていないことを確認し、対応するランチャーで開きます。一覧にない場合は PS1 の extlist に m3u があるか確認します。"),
                ("次のディスクに交換する", "交換を求められたら Quick Menu → Disc Control → Eject Disc を選びます。Current Disc Index で次のディスクを選び、Insert Disc で挿入してゲームに戻ります。"),
            ),
            "これまで .cue から起動していた場合、起動ファイル名が変わるとセーブが見つからないことがあります。.m3u に切り替える前にバックアップしてください。",
        ),
        "es": (
            "Cambiar disco de PS1",
            "Si el juego tiene varios discos, prepara una lista antes de empezar a jugar en PCSX ReARMed.",
            (
                ("Reúne los archivos CUE y BIN", "Coloca cada archivo .cue y todos los .bin a los que hace referencia en la misma carpeta. Si solo hay un disco, abre el .cue."),
                ("Crea una lista", "Crea Sky.m3u en esa carpeta con los nombres exactos de los archivos .cue en orden, uno por línea. Comprueba que el nombre no termine en .txt. Abre Sky.m3u con un lanzador compatible. Si no aparece, busca m3u en el campo extlist del lanzador de PS1."),
                ("Inserta el siguiente disco", "Cuando el juego lo pida, elige Quick Menu → Disc Control → Eject Disc. Selecciona el siguiente disco en Current Disc Index, elige Insert Disc y vuelve al juego."),
            ),
            "Si antes usabas un archivo .cue, al cambiar el nombre del archivo de inicio el juego podría dejar de encontrar las partidas. Haz una copia antes de pasar a .m3u.",
        ),
    },
}
