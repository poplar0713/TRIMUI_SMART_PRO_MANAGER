"""Cover manager labels in the application's language order."""
from .translations import columns

TEXT = {
    "heading": ("누락된 표지 찾기", "Find missing covers", "查找缺失的封面", "未設定のカバーを探す", "Buscar portadas que faltan"),
    "local": (
        "카드에서 이름이 비슷한 이미지를 추천합니다. 게임과 버전이 맞는지 확인하고 저장할 항목을 선택하세요.",
        "Suggestions use similar filenames on this card. Check the game and edition before selecting covers.",
        "根据卡上相似的文件名推荐图片。请选择与游戏和版本相符的封面。",
        "カード内で名前の似た画像を候補にしています。ゲーム名とバージョンを確認して選択してください。",
        "Las sugerencias se basan en los nombres de archivo de la tarjeta. Comprueba el juego y la edición antes de marcar una portada.",
    ),
    "net": (
        "기종을 선택하면 GitHub에서 Libretro 이미지 목록을 받을 수 있습니다. 미리보기나 저장 시 해당 이미지를 다운로드합니다.",
        "Choose a system to fetch its Libretro index from GitHub. Previewing or saving a match downloads that image.",
        "选择平台后即可从 GitHub 获取 Libretro 图片目录。预览或保存时会下载相应的图片。",
        "機種を指定すると GitHub から Libretro の画像一覧を取得できます。プレビュー時や保存時に対象の画像をダウンロードします。",
        "Elige una plataforma para obtener el catálogo de Libretro desde GitHub. Las imágenes se descargan al verlas o guardarlas.",
    ),
    "unsupported": (
        "이 기종은 온라인 검색을 지원하지 않습니다. PC에서 이미지를 선택할 수 있습니다.",
        "Online search isn’t available for this system. You can select an image from your PC.",
        "此平台不支持在线搜索。你可以从电脑选择图片。",
        "この機種ではオンライン検索ができません。PC から画像を選べます。",
        "Esta plataforma no admite búsquedas en línea. Puedes elegir una imagen del PC.",
    ),
    "web": ("Libretro 검색", "Search Libretro", "搜索 Libretro", "Libretro で検索", "Buscar en Libretro"),
    "box": ("박스 표지", "Box art", "包装封面", "パッケージ", "Carátula"),
    "screen": ("게임 화면", "Screenshot", "游戏截图", "ゲーム画面", "Captura de pantalla"),
    "title": ("타이틀 화면", "Title screen", "标题画面", "タイトル画面", "Pantalla de título"),
    "logo": ("로고", "Logo", "标志", "ロゴ", "Logotipo"),
    "pc": ("PC에서 선택", "Choose from PC", "从电脑选择", "PC から選択", "Elegir del PC"),
    "check": ("표시된 후보 모두 선택", "Select visible matches", "全选当前匹配项", "表示中の候補をすべて選択", "Marcar sugerencias visibles"),
    "clear": ("선택 해제", "Clear selection", "取消选择", "選択解除", "Desmarcar"),
    "none": ("이미지 후보 없음", "No suggestion", "暂无推荐图片", "候補なし", "Sin sugerencias"),
    "full": ("표지가 없는 게임이 없습니다.", "No covers are missing.", "所有游戏都有封面。", "カバーはすべて設定済みです。", "No falta ninguna portada."),
    "index": ("카드에서 표지 찾는 중…", "Finding covers on the card…", "正在卡上查找封面…", "カード内を検索中…", "Buscando portadas en la tarjeta…"),
    "fetch": ("이미지 목록 받는 중…", "Fetching artwork index…", "正在获取图片目录…", "画像一覧を取得中…", "Descargando el catálogo…"),
    "preview": ("이미지 불러오는 중…", "Loading image…", "正在加载图片…", "画像を読み込み中…", "Cargando imagen…"),
    "failed": (
        "이미지를 열 수 없습니다. 연결 상태와 파일 형식을 확인하세요. 최대 크기는 12 MiB, 3,200만 화소입니다.",
        "Can’t open this image. Check the connection and format. Limit of 12 MiB and 32 megapixels.",
        "无法打开图片。请检查连接和图片格式，图片不得超过 12 MiB 或 3200 万像素。",
        "画像を開けません。接続と形式を確認してください。上限は 12 MiB、3,200 万画素です。",
        "No se puede abrir la imagen. Comprueba la conexión y el formato. El límite es de 12 MiB y 32 megapíxeles.",
    ),
    "offline": (
        "목록을 받지 못했습니다. 인터넷 연결을 확인하거나 잠시 후 다시 시도하세요.",
        "Couldn’t get the catalog. Check your internet connection or try again later.",
        "无法获取目录。请检查网络连接或稍后再试。",
        "一覧を取得できませんでした。接続を確認するか、しばらくしてから再試行してください。",
        "No se pudo obtener el catálogo. Comprueba la conexión o inténtalo más tarde.",
    ),
    "matches": ("Libretro에서 찾은 게임 {n}개", "Games matched on Libretro · {n}", "Libretro 匹配到 {n} 款游戏", "Libretro の候補があるゲーム {n} 本", "Juegos encontrados en Libretro · {n}"),
    "save": ("선택한 표지 저장 ({n})", "Save selected ({n})", "保存所选封面 ({n})", "選択したカバーを保存 ({n})", "Guardar selección ({n})"),
    "confirm": (
        "선택한 표지 {n}개를 카드에 PNG로 추가할까요? 기존 파일은 그대로 둡니다. 게임과 버전이 맞는지 확인하세요.",
        "Add {n} selected covers to this card as PNG files? Existing files are preserved. Check the game and edition for each match.",
        "要将选中的 {n} 张封面以 PNG 格式添加到卡上吗？现有文件将保留。请确认游戏和版本是否正确。",
        "選択したカバー {n} 枚を PNG でカードに追加しますか？既存のファイルはそのまま残ります。ゲームとバージョンを確認してください。",
        "¿Añadir las {n} portadas seleccionadas a la tarjeta en formato PNG? Se conservarán los archivos existentes. Comprueba cada juego y edición.",
    ),
    "busy": ("이미지 확인 중", "Checking images", "正在检查图片", "画像を確認中", "Verificando imágenes"),
    "done": ("저장한 표지 {n}개", "Covers saved · {n}", "已保存 {n} 张封面", "保存したカバー {n} 枚", "Portadas guardadas · {n}"),
    "skipped": (
        "{n}개 건너뜀. 이미지와 연결 상태를 확인하세요. 이미 표지가 있거나 다른 게임과 경로가 겹치면 저장하지 않습니다.",
        "Skipped {n}. Check the images and connection. Existing covers and paths shared by games are skipped.",
        "已跳过 {n} 项。请检查图片和连接。已有封面或多个游戏共用路径时不会保存。",
        "{n} 件スキップしました。画像と接続を確認してください。既存のカバーや複数のゲームが共有するパスは対象外です。",
        "Se omitieron {n}. Revisa las imágenes y la conexión. Se omiten las portadas existentes y las rutas compartidas.",
    ),
}

TEXT = columns("art", TEXT)
