"""An interactive front view of the Smart Pro for the built-in handbook."""
from PySide6.QtCore import QSize, Qt
from PySide6.QtGui import QColor, QPainter
from PySide6.QtWidgets import QPushButton, QWidget

from .design import MINT, label
from .translations import columns
from .i18n import LANGUAGES


# Each description names the relevant screen. A game may remap these buttons.
_ACTIONS = {
    "A": ("기본 설정에서 선택한 항목을 열거나 게임을 시작합니다.",
          "Confirm a choice or start a game by default.",
          "默认用于确认选择或启动游戏。",
          "標準設定では項目の決定やゲームの起動に使います。",
          "Por defecto, confirma una opción o inicia el juego."),
    "B": ("기본 설정에서 이전 화면으로 돌아갑니다.",
          "Go back one screen by default.", "默认返回上一层。",
          "標準設定では前の画面に戻ります。", "Por defecto, vuelve a la pantalla anterior."),
    "X": ("게임 제목 위에서 실행 옵션을 확인합니다.",
          "View launch options for a game.",
          "选中游戏后查看可用的启动选项。",
          "ゲームを選んで起動方法を確認します。",
          "Selecciona un juego para ver sus opciones de inicio."),
    "Y": ("게임마다 기능이 달라요. 게임 안에서 조작법을 확인하세요.",
          "The action varies by game. Check the game’s controls.",
          "功能因游戏而异，请查看游戏内的按键说明。",
          "ゲームによって役割が変わります。ゲーム内の操作説明をご覧ください。",
          "La función depende del juego. Consulta sus controles."),
    "MENU": ("게임 중에는 저장과 종료 등 실행기의 메뉴를 엽니다.",
             "During play, open the emulator menu to save or exit.",
             "游戏中可打开模拟器菜单，查找保存或退出选项。",
             "ゲーム中に保存や終了などのメニューを開きます。",
             "Durante la partida, abre el menú para guardar o salir."),
    "SELECT": ("기종 선택 화면에서 전체 게임을 검색합니다.",
               "Search all games from the system list.",
               "在平台选择界面搜索所有游戏。",
               "機種選択画面ですべてのゲームを検索します。",
               "Busca juegos desde la lista de plataformas."),
    "START": ("기종 선택 화면에서 한 줄 보기와 격자 보기를 전환합니다.",
              "Show systems in a row or grid.",
              "在平台选择界面切换单行和网格视图。",
              "機種選択画面で一列表示とグリッド表示を切り替えます。",
              "Muestra las plataformas en fila o en cuadrícula."),
    "L1 / R1": ("홈에서 왼쪽 또는 오른쪽 탭으로 이동합니다.",
                "Switch to the previous or next tab on the home screen.",
                "在主界面切换到上一个或下一个选项卡。",
                "ホーム画面で左右のタブに移動します。",
                "Cambia de pestaña en la pantalla de inicio."),
    "D-PAD": ("십자키로 메뉴 항목이나 게임을 고릅니다.",
              "Move through menus and game lists with the D-pad.",
              "用方向键选择菜单项或游戏。",
              "十字キーでメニュー項目やゲームを選びます。",
              "Usa la cruceta para desplazarte por menús y listas."),
    "STICK": ("아날로그 입력을 지원하는 게임에서 이동하거나 시점을 조절합니다.",
              "Move or aim the camera in supported games.",
              "在支持摇杆的游戏中移动或调整视角。",
              "対応ゲームで移動や視点の操作に使います。",
              "Muévete o gira la cámara en juegos compatibles."),
}


_ACTIONS = columns("controls", _ACTIONS)


class Controls(QWidget):
    def __init__(self):
        super().__init__()
        # These are physical positions on the console, even for RTL users.
        self.setLayoutDirection(Qt.LeftToRight)
        self.setFixedHeight(194)
        self.setMinimumWidth(342)
        self.current = "A"
        self.keys = []
        self.name = label()
        self.description = label("", wrap=True)
        for line in (self.name, self.description):
            line.setParent(self)
            line.setAlignment(Qt.AlignCenter)
        self.name.setStyleSheet("color:#7df3cf; font-size:17px; font-weight:bold;")
        self.description.setStyleSheet("font-size:14px; color:#f2f4ff;")
        # Negative positions are measured from the right edge of the shell.
        self.add("L1", 17, 2, 57, 23, "L1 / R1")
        self.add("R1", -74, 2, 57, 23, "L1 / R1")
        self.add("✚", 22, 43, 44, 44, "D-PAD")
        for key, x, y in (("X", -57, 27), ("Y", -82, 51), ("A", -32, 51), ("B", -57, 75)):
            self.add(key, x, y, 27, 27)
        for x in (32, -68):
            self.add("●", x, 106, 34, 34, "STICK")
        self.add("MENU", 11, 149, 57, 25)
        self.add("SELECT", -110, 149, 56, 25)
        self.add("START", -50, 149, 45, 25)
        self.set_language("ko")

    def sizeHint(self):
        return QSize(455, 194)

    def add(self, text, x, y, width, height, key=None):
        key = key or text
        btn = QPushButton(text, self)
        btn.setCursor(Qt.PointingHandCursor)
        btn.setCheckable(True)
        btn.setFixedSize(width, height)
        btn.clicked.connect(lambda: self.select(key))
        radius = 7 if key in ("L1 / R1", "D-PAD") else height // 2
        size = 27 if text == "✚" else 22 if text == "●" else 10 if len(text) > 3 else 13
        btn.setStyleSheet(f"""
            QPushButton {{min-height:0; padding:0; border-radius:{radius}px; font-size:{size}px;
                color:#f4f0ff; background:#383750; border:1px solid #655d8b;}}
            QPushButton:hover, QPushButton:focus {{background:#53488a;border:2px solid white;}}
            QPushButton:checked {{background:{MINT}; color:#162129; border:2px solid #d5fff1;}}""")
        self.keys.append((btn, key, x, y))

    def set_language(self, lang):
        self.column = tuple(LANGUAGES).index(lang)
        for btn, key, _, _ in self.keys:
            btn.setAccessibleName(key + " · " + _ACTIONS[key][self.column])
        self.select(self.current)

    def select(self, key):
        self.current = key
        for btn, action, _, _ in self.keys:
            btn.setChecked(key == action)
        self.name.setText(key)
        self.description.setText(_ACTIONS[key][self.column])

    def resizeEvent(self, event):
        super().resizeEvent(event)
        for btn, _, x, y in self.keys:
            btn.move(x if x >= 0 else self.width() + x, y)
        self.name.setGeometry(92, 40, self.width() - 184, 25)
        self.description.setGeometry(96, 66, self.width() - 192, 76)

    def paintEvent(self, event):
        p = QPainter(self)
        w = self.width()
        p.setPen(Qt.NoPen)
        p.setRenderHint(QPainter.Antialiasing)

        def rect(x, y, width, height, radius, color):
            p.setBrush(QColor(color))
            p.drawRoundedRect(x, y, width, height, radius, radius)

        rect(0, 22, w, 166, 32, "#685996")
        rect(0, 18, w, 164, 32, "#c2afff")
        rect(85, 30, w - 170, 116, 10, "#342e4e")
        rect(90, 35, w - 180, 106, 6, "#161a2b")
        rect(w // 2 - 10, 166, 20, 4, 2, "#4c4275")
        rect(w // 2 - 9, 166, 11, 3, 1, "#93ffe1")
        for x in (15, w - 18):
            for y in (114, 120, 126, 132):
                rect(x, y, 3, 3, 1, "#51487a")
        p.end()
