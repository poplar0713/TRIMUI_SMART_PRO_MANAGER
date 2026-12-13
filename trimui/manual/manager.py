"""Offline guide to the Windows manager. Topic IDs are independent of the UI language."""
from ..translations import chapters
from .manager_basics import TOPICS as BASICS
from .manager_files import TOPICS as FILES
from .manager_extras import TOPICS as EXTRAS
from .manager_tools import TOPICS as TOOLS
from .manager_wireless import TOPICS as CONNECTIONS
from .manager_exchange import TOPICS as PC_LIBRARY
from .manager_library import revise


WORKSPACE = {
    "ko": (
        "앱 둘러보기",
        "게임기에 남은 공간을 확인하고, 자주 하지 않는 게임을 PC로 옮겨 보세요. 게임과 저장 데이터를 다시 넣는 방법도 이 가이드에서 찾을 수 있습니다.",
        (
            ("화면 언어 선택", "왼쪽 아래에서 언어를 바꾸면 앱과 두 가이드에 함께 적용됩니다. 게임기의 언어 설정은 그대로 유지됩니다."),
            ("게임 관리하기", "‘게임 목록’에서 표지를 누르면 백업할 파일을 확인할 수 있습니다. PC에 옮겨 둔 게임을 다시 넣으려면 ‘PC 백업’을 여세요."),
            ("필요한 설명 찾기", "게임 목록, 에뮬레이터, 대시보드, PC 백업 화면에서 F1을 누르면 해당 화면의 사용법이 열립니다. 가이드에서 Ctrl+F를 눌러 현재 탭의 내용을 검색하세요."),
        ),
        "공간이 부족하다면 ‘백업 후 공간 확보’를 먼저 읽어 보세요. 본체의 버튼과 설정은 위쪽 ‘게임기’ 탭에서 확인할 수 있습니다.",
    ),
    "en": (
        "A tour of the app",
        "Check how much space is left on your handheld, move games to your PC and bring them back with your saves when you want to play again.",
        (
            ("Choose a language", "Use the menu at the bottom left to change the language of the app and both guides. The handheld keeps its own language setting."),
            ("Manage your games", "In Games, select a cover to see which files you can back up. To put a game back on your handheld, open PC backups."),
            ("Find help as you work", "Press F1 in Games, Emulators, Dashboard or PC backups to open the instructions for that screen. In the guide, press Ctrl+F to search the current tab."),
        ),
        "Short on space? Start with the topic on freeing up space. For buttons and settings on the Smart Pro itself, switch to the Handheld tab.",
    ),
    "zh": (
        "认识这款应用",
        "你可以查看掌机的剩余空间，把暂时不玩的游戏备份到电脑，想再玩时连同存档一起恢复。",
        (
            ("选择界面语言", "从左下角的菜单切换语言，应用和两份指南会一起切换。掌机的语言设置保持不变。"),
            ("管理游戏", "在「游戏库」中点击封面，查看可以备份的文件。要把游戏恢复到掌机，请打开「电脑备份」。"),
            ("查找使用说明", "在游戏库、模拟器、数据看板或电脑备份页面按 F1，即可打开当前页面的使用说明。在指南中按 Ctrl+F 可搜索当前标签页的内容。"),
        ),
        "存储空间不足时，可以先了解如何通过备份腾出空间。要查看 Smart Pro 的按键和设置，请切换到上方的「掌机」标签页。",
    ),
    "ja": (
        "アプリの使い方",
        "本体の空き容量を確認し、しばらく遊ばないゲームを PC に保管できます。また遊びたくなったら、セーブデータと一緒に本体に戻せます。",
        (
            ("表示言語を選ぶ", "左下のメニューで言語を選ぶと、アプリと両方のガイドの表示が切り替わります。本体の言語設定は変わりません。"),
            ("ゲームを管理する", "「ゲーム一覧」で表紙を選ぶと、バックアップの対象ファイルを確認できます。本体に戻すときは「PC バックアップ」を開きます。"),
            ("画面に合った説明を開く", "ゲーム一覧、エミュレーター、ダッシュボード、PC バックアップの各画面で F1 を押すと、その画面の説明が開きます。ガイド内では Ctrl+F で現在のタブを検索できます。"),
        ),
        "空き容量が足りないときは、バックアップして空きを増やす手順をご覧ください。本体のボタンや設定は、上の「本体」タブで確認できます。",
    ),
    "es": (
        "Conoce la aplicación",
        "Consulta el espacio libre de la consola, guarda en el PC los juegos que usas poco y recupéralos con tus partidas cuando quieras volver a jugar.",
        (
            ("Elige el idioma", "El menú de la esquina inferior izquierda cambia el idioma de la aplicación y de las dos guías. La consola conserva su propio idioma."),
            ("Gestiona tus juegos", "En Juegos, pulsa una portada para ver qué archivos se pueden copiar. Para recuperar un juego en la consola, abre Copias en el PC."),
            ("Busca ayuda mientras trabajas", "Pulsa F1 en Juegos, Emuladores, Panel de actividad o Copias en el PC para ver las instrucciones de esa pantalla. En la guía, pulsa Ctrl+F para buscar en la pestaña actual."),
        ),
        "Si te queda poco espacio, consulta cómo liberar espacio con una copia de seguridad. Los botones y ajustes de la Smart Pro se explican en la pestaña Consola.",
    ),
}

TOPICS = {"workspace": WORKSPACE, **BASICS, **FILES, **EXTRAS, **TOOLS, **CONNECTIONS}
TOPICS = {**revise(chapters("manager", TOPICS)), **PC_LIBRARY}
GROUPS = (
    ("setup", ("workspace", "connect_card", "library_folders")),
    ("explore", ("find_game", "by_emulator", "history")),
    ("manage", ("add_game", "backup", "free_space", "restore", "sync_games")),
    ("save_files", ("restore_saves", "import_save")),
    ("tools", ("tools_overview", "game_notes", "find_art", "manage_card", "save_history",
               "check_firmware", "wifi_transfer")),
    ("support", ("app_update", "troubleshoot")),
)
ORDER = tuple(topic for _, topics in GROUPS for topic in topics)

# Guide links only open screens. They never start a transfer or an update.
DESTINATIONS = {
    "workspace": "games", "connect_card": "games", "find_game": "games",
    "by_emulator": "emulators", "history": "dashboard",
    "library_folders": "backups", "sync_games": "sync",
    "add_game": "games", "backup": "games", "free_space": "games",
    "restore": "backups", "restore_saves": "backups", "import_save": "games",
    "app_update": "update", "troubleshoot": "games",
    **dict.fromkeys((*TOOLS, *CONNECTIONS), "toolbox"),
    "game_notes": "games",
}
