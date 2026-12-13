"""Offline guides for PC folders and sync. Braced keys use the buttons in the current UI."""
from ..i18n import LANGUAGES
from ..library_text import language
from ..translations import chapters


_FOLDERS = {
    "ko": (
        "{pc_library} · {manage_folders}",
        "‘{pc_library}’ 상단에서 현재 백업 경로를 확인하세요. ‘{open}’로 탐색기를 열거나 ‘{manage_folders}’에서 두 종류의 경로를 설정할 수 있습니다.",
        (
            ("{folder}", "‘{change}’으로 백업을 저장할 PC 폴더를 고르세요. ‘{default_vault}’ 버튼은 사용자 폴더 아래의 TRIMUI Backups를 다시 지정합니다."),
            ("{pc_games}", "기종을 고르거나 자동 감지를 그대로 두세요. ‘{add_files}’나 ‘{add_folder}’로 게임을 등록하거나 끌어 놓으세요. 등록만으로 백업이 만들어지지는 않습니다."),
            ("{unlink}", "원본 목록에서 경로를 선택하고 이 버튼을 누르면 등록이 해제됩니다. PC의 실제 파일은 그대로 남습니다."),
            ("{save_folders}", "이 버튼을 누르면 두 설정이 함께 적용되고 목록이 갱신됩니다. ‘{cancel}’를 누르면 변경 전 설정을 유지합니다."),
        ),
        "게임 원본과 백업은 SD 카드 밖의 서로 분리된 폴더에 두세요. 백업 경로를 바꿔도 이전 사본과 세이브 이력은 이동하지 않습니다. 다시 보려면 이전 경로를 선택하고 저장하세요.",
    ),
    "en": (
        "{pc_library} · {manage_folders}",
        "Check the backup path at the top of “{pc_library}”. Select “{open}” to view it in File Explorer or “{manage_folders}” to set up backups and game files.",
        (
            ("{folder}", "Select “{change}” to choose where to save backups. To go back to TRIMUI Backups in your user folder, select “{default_vault}”."),
            ("{pc_games}", "Choose a system or let the app detect it. Select “{add_files}” or “{add_folder}”, or drag files and folders into the list. Adding a path does not create a backup."),
            ("{unlink}", "Select a path and use this button to stop listing those games. The original files stay on your PC."),
            ("{save_folders}", "Apply both settings and refresh the list. Choose {cancel} to keep the previous settings."),
        ),
        "Keep sources and backups in separate folders outside the SD card. Changing the destination leaves previous backups and save history in place. To see them again, select the old folder and save.",
    ),
    "zh": (
        "{pc_library} · {manage_folders}",
        "在“{pc_library}”顶部查看当前备份路径。点击“{open}”可在资源管理器中查看，点击“{manage_folders}”可设置两类路径。",
        (
            ("{folder}", "点击“{change}”选择电脑上的备份位置。“{default_vault}”会将路径重置为用户文件夹下的 TRIMUI Backups。"),
            ("{pc_games}", "选择平台或保留自动检测。点击“{add_files}”或“{add_folder}”，也可以直接拖入。添加路径不会创建备份。"),
            ("{unlink}", "选中路径后点击此按钮，即可从列表移除对应游戏。电脑上的原文件会保留。"),
            ("{save_folders}", "点击此按钮可同时应用两项设置并刷新列表。点击“{cancel}”可保留原设置。"),
        ),
        "请将原文件和备份分别存放在 SD 卡以外的两个独立文件夹中。更改路径不会移动旧备份或存档历史。要再次查看，请选回原文件夹并保存设置。",
    ),
    "ja": (
        "{pc_library} · {manage_folders}",
        "「{pc_library}」の上部に現在のバックアップ先が表示されます。「{open}」でエクスプローラーを開き、「{manage_folders}」で保存先とゲームの場所を設定できます。",
        (
            ("{folder}", "「{change}」で PC 上の保存先を選びます。「{default_vault}」を押すと、ユーザーフォルダー内の TRIMUI Backups に戻ります。"),
            ("{pc_games}", "機種を指定するか、自動判定のままにします。「{add_files}」「{add_folder}」またはドラッグ＆ドロップで登録します。登録だけではバックアップは作成されません。"),
            ("{unlink}", "一覧でパスを選んでこのボタンを押すと、登録を解除できます。元のファイルは PC に残ります。"),
            ("{save_folders}", "両方の設定を適用して一覧を更新します。「{cancel}」を選ぶと変更は破棄されます。"),
        ),
        "原本とバックアップは SD カードの外にある別々のフォルダーに置いてください。保存先を変更しても以前のバックアップとセーブ履歴は移動しません。再表示するには以前のフォルダーを選んで設定を保存します。",
    ),
    "es": (
        "{pc_library} · {manage_folders}",
        "En la parte superior de «{pc_library}» verás la ruta de las copias. Usa «{open}» para verla en el Explorador o «{manage_folders}» para configurar las dos ubicaciones.",
        (
            ("{folder}", "Pulsa «{change}» y elige una carpeta del PC. «{default_vault}» vuelve a TRIMUI Backups, dentro de tu carpeta de usuario."),
            ("{pc_games}", "Elige la plataforma o deja la detección automática. Pulsa «{add_files}» o «{add_folder}», o arrastra los elementos. Añadir una ruta no crea una copia de seguridad."),
            ("{unlink}", "Selecciona una ruta y pulsa este botón para quitarla de la biblioteca. Los archivos originales siguen en el PC."),
            ("{save_folders}", "Aplica los dos ajustes y actualiza la lista. Pulsa «{cancel}» para conservar los ajustes anteriores."),
        ),
        "Guarda los originales y las copias en carpetas independientes fuera de la tarjeta SD. Las copias anteriores y el historial de partidas no se mueven. Para verlos, vuelve a elegir la carpeta anterior y guarda los ajustes.",
    ),
}

_SYNC = {
    "ko": (
        "게임과 세이브 동기화",
        "카드를 연결하고 왼쪽 ‘{sync}’를 열면 PC와 카드의 게임을 비교합니다. 한 게임만 옮기려면 해당 행의 체크박스를 선택하세요.",
        (
            ("{select_safe}", "현재 목록에서 ‘{pc}’ 또는 ‘{card}’ 표시가 붙은 게임을 추가로 선택합니다. 이때는 아직 전송이 시작되지 않습니다. 필터를 바꿔도 이전 선택은 유지됩니다. 처음부터 고르려면 ‘{clear_all}’를 누르세요."),
            ("SD → PC", "백업 후 게임기에서 더 플레이했다면 해당 게임을 누르고 목록 아래에서 ‘{backup}’을 고르세요. 게임과 감지된 세이브를 새로 백업하고 카드 원본은 유지합니다."),
            ("PC → SD", "PC 원본은 ‘{install}’로 추가하고, 백업은 ‘{restore}’으로 되돌립니다. 이전 날짜의 사본을 고르려면 ‘{pc_library}’에서 해당 백업을 여세요."),
            ("{different}", "앱이 최신 세이브를 자동으로 고르지 않습니다. 어느 쪽을 남길지 확실하지 않다면 ‘{skip}’를 선택하세요. 앱은 카드의 세이브를 교체하기 전에 현재 게임과 감지된 세이브를 PC에 백업합니다. 다른 게임과 공유하는 세이브는 교체하지 않습니다."),
            ("{confirm_jobs}", "전송 방향과 양쪽의 필요 용량을 확인하세요. 같은 경로에 쓸 작업은 하나만 남기세요. 확인 창에서 모든 작업과 대상 경로를 검토한 뒤 ‘{proceed}’을 누르세요."),
        ),
        "동기화로 게임을 삭제하지 않습니다. 취소해도 이미 끝난 전송은 유지됩니다. 현재 게임의 작업이 끝날 때까지 연결을 유지하세요.",
    ),
    "en": (
        "Sync games and saves",
        "Connect the card and open {sync} in the sidebar to compare the two libraries. For one game, tick its box.",
        (
            ("{select_safe}", "Adds visible games marked “{pc}” or “{card}” to your selection. Nothing transfers yet. Changing filters keeps earlier selections. Use {clear_all} to start over."),
            ("SD → PC", "To keep your progress from the card, select a game and choose {backup} below the list. This creates a new copy of the game and detected saves, leaving the originals on the card."),
            ("PC → SD", "Select “{install}” for a linked PC file or “{restore}” for a backup. To restore an earlier backup, open the copy with the date you want in “{pc_library}”."),
            ("{different}", "The app cannot tell which save is newer. Choose {skip} if unsure. Before replacing a save, the app backs up the current game to the PC. Shared saves on the card are preserved."),
            ("{confirm_jobs}", "Check the space on both drives. If two jobs would write to the same file, keep only one. Review all actions and paths in the confirmation window, then choose “{proceed}”."),
        ),
        "Sync never removes games. Canceling leaves completed transfers in place. Keep the card connected until the current game finishes.",
    ),
    "zh": (
        "同步游戏和存档",
        "连接存储卡，打开左侧的“{sync}”比较电脑和卡上的游戏。只想传一个游戏时，勾选对应行即可。",
        (
            ("{select_safe}", "将当前列表中标为“{pc}”或“{card}”的游戏加入已选项，此时不会传输。更改筛选条件会保留原来的选择，点击“{clear_all}”可重新选择。"),
            ("SD → PC", "要保留卡上的进度，请选中游戏并在下方选择“{backup}”。游戏和检测到的存档会备份到电脑，卡上的原文件会保留。"),
            ("PC → SD", "对电脑原文件选择“{install}”，对备份选择“{restore}”。要恢复较早的版本，请在“{pc_library}”中按日期打开备份。"),
            ("{different}", "应用无法判断哪份存档更新。不确定时请选择“{skip}”。替换存档前会先将当前游戏备份到电脑，并保留卡上的共享存档。"),
            ("{confirm_jobs}", "检查电脑和 SD 卡的可用空间。如果多个任务将写入同一文件，请只保留一个。在确认窗口中核对所有操作和目标路径，再点击“{proceed}”。"),
        ),
        "同步不会删除游戏。取消后已完成的传输仍然有效。当前游戏传输完成前，请保持连接。",
    ),
    "ja": (
        "ゲームとセーブの同期",
        "カードを接続し、左側の「{sync}」で PC とカードのゲームを比較します。1 本だけ転送する場合は、その行にチェックを入れます。",
        (
            ("{select_safe}", "表示中の「{pc}」「{card}」のゲームを選択に追加します。まだ転送は始まりません。絞り込みを変えても選択は残るので、選び直すには「{clear_all}」を押します。"),
            ("SD → PC", "カード上の進行状況を残すには、ゲームを選び、一覧の下で「{backup}」を選択します。ゲームと検出されたセーブのコピーが作られ、元のファイルはカードに残ります。"),
            ("PC → SD", "PC に登録したファイルには「{install}」、バックアップには「{restore}」を使います。以前の版に戻すには「{pc_library}」で日付を確認して開きます。"),
            ("{different}", "どちらのセーブが新しいかは自動判定されません。迷ったら「{skip}」を選びます。上書き前に現在のゲームが PC にバックアップされ、カード上の共有セーブは維持されます。"),
            ("{confirm_jobs}", "PC と SD カードの空き容量を確認します。同じファイルに書き込む操作は 1 つだけにしてください。確認画面ですべての操作と転送先を確認してから「{proceed}」を押します。"),
        ),
        "同期でゲームが削除されることはありません。キャンセルしても完了した転送は取り消されません。処理中のゲームの転送が終わるまで接続を保ってください。",
    ),
    "es": (
        "Sincronizar juegos y partidas",
        "Conecta la tarjeta y abre «{sync}» en el menú lateral para comparar los juegos. Si solo quieres transferir uno, marca su casilla.",
        (
            ("{select_safe}", "Añade a la selección los juegos visibles marcados como «{pc}» o «{card}». La transferencia aún no empieza. Los filtros conservan la selección. Pulsa «{clear_all}» para empezar de nuevo."),
            ("SD → PC", "Para conservar tu progreso en la consola, selecciona el juego y elige «{backup}» debajo de la lista. Se crea una copia del juego y las partidas detectadas sin borrar los originales."),
            ("PC → SD", "Para un archivo del PC elige «{install}». Para una copia de seguridad usa «{restore}». Si prefieres una copia anterior, búscala por fecha en «{pc_library}»."),
            ("{different}", "La aplicación no sabe qué partida es más reciente. Si tienes dudas, elige «{skip}». Antes de sustituir una partida, se copia el juego actual al PC. Las partidas compartidas se conservan en la tarjeta."),
            ("{confirm_jobs}", "Comprueba el espacio en el PC y en la tarjeta. Si dos tareas escriben en el mismo archivo, elige solo una. En la ventana de confirmación, revisa las acciones y las rutas de destino antes de pulsar «{proceed}»."),
        ),
        "La sincronización no borra juegos. Al cancelar se conservan las transferencias terminadas. Deja la tarjeta conectada hasta que termine el juego en curso.",
    ),
}


def _localize():
    topics = chapters("manager", {"library_folders": _FOLDERS, "sync_games": _SYNC})
    for lang in LANGUAGES:
        t = language(lang)
        labels = {key: t(key) for key in (
            "pc_library", "manage_folders", "open", "folder", "change", "default_vault", "pc_games",
            "add_files", "add_folder", "unlink", "save_folders", "cancel", "sync", "select_safe",
            "pc", "card", "clear_all", "backup", "install", "restore", "different", "skip",
            "confirm_jobs", "proceed",
        )}
        for versions in topics.values():
            title, intro, steps, tip = versions[lang]
            versions[lang] = (
                title.format_map(labels), intro.format_map(labels),
                tuple((name.format_map(labels), body.format_map(labels)) for name, body in steps),
                tip.format_map(labels),
            )
    return topics


TOPICS = _localize()
