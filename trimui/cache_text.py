"""Stock game list checks, registration prompts and the offline guide."""
from .i18n import translator
from .list_text import list_text


_KEYS = ("tab", "title", "intro", "missing", "registered", "all_ok", "no_cache",
         "unsupported", "manual", "skipped", "select_all", "clear", "review",
         "confirm", "apply", "done", "backup", "note", "help")

_ROWS = {
    "ko": (
        "목록 복구", "게임기 목록 복구", "목록에서 빠진 게임을 등록하고 게임기 표시명을 관리하세요.",
        "목록에 없는 게임 {n}개", "게임기 목록에 등록됨", "이 기종의 게임이 모두 목록에 등록되어 있습니다.",
        "이 기종의 순정 게임 목록이 없습니다.",
        "목록을 안전하게 확인할 수 없어 변경하지 않았습니다.",
        "본체에서 Game → MENU → Refresh Roms를 선택하세요.",
        "본체에서 목록 갱신이 필요한 게임 {n}개", "모두 선택", "선택 해제", "선택한 게임 등록",
        "기존 목록을 PC에 백업한 뒤 선택한 게임만 추가합니다. 기존 표시명과 게임 파일, 세이브는 그대로 유지됩니다.",
        "등록하기", "게임 {n}개를 목록에 등록했습니다.", "원본 목록 백업",
        "카드에 파일이 있지만 게임기 목록에서 빠진 게임입니다. 등록할 게임을 선택하세요.",
        "게임을 복사하면 목록에 등록됐는지 자동으로 확인합니다. ‘{route}’에서 기종과 빠진 게임을 고른 뒤 "
        "‘{review}’을 누르고 ‘{apply}’로 확인하세요. 원본 목록은 PC에 자동으로 백업됩니다. "
        "복구를 지원하지 않는 기종은 본체에서 Game → MENU → Refresh Roms를 선택하세요."),
    "en": (
        "Repair list", "Repair the handheld’s game list", "Add missing games to the list and edit names on the handheld.",
        "Unlisted games · {n}", "Listed on the handheld", "All games for this system are listed.",
        "No stock game list was found for this system.",
        "The app couldn’t verify this list safely, so it left the list unchanged.",
        "On the handheld, choose Game → MENU → Refresh Roms.",
        "Need a refresh on the handheld · {n}", "Select all", "Clear selection", "Add selected games",
        "The app will back up the list to your PC, then add only the selected games. Existing names, game files and saves will stay intact.",
        "Add to list", "Games added to the list · {n}", "Original list backup",
        "These games are on the card but missing from the handheld’s list. Choose the ones to add.",
        "After copying games, the app checks whether they appear in the list. Open {route}, choose a system and select the missing games. "
        "Click {review}, then {apply}. The app backs up the original list to your PC first. "
        "If repair is unavailable, choose Game → MENU → Refresh Roms on the handheld."),
    "zh": (
        "修复列表", "修复掌机游戏列表", "补上列表中缺少的游戏，管理掌机上的游戏显示名称。",
        "未列出的游戏 {n} 款", "已列入掌机游戏列表", "此平台的所有游戏都已列入列表。",
        "未找到此平台的原厂游戏列表。",
        "无法安全核对此列表，因此未做更改。",
        "请在掌机上选择 Game → MENU → Refresh Roms。",
        "需在掌机上刷新列表的游戏 {n} 款", "全选", "取消选择", "添加所选游戏",
        "应用会先将原列表备份到电脑，再仅添加所选游戏。已有的显示名称、游戏文件和存档均保持不变。",
        "添加到列表", "已将 {n} 款游戏添加到列表。", "原列表备份",
        "这些游戏已保存在存储卡上，但未显示在掌机的游戏列表中。请选择要添加的游戏。",
        "复制游戏后，应用会自动检查游戏是否已列入列表。打开“{route}”，选择平台并勾选遗漏的游戏，"
        "点击“{review}”，再点击“{apply}”。应用会先将原列表备份到电脑。"
        "如果不支持修复，请在掌机上选择 Game → MENU → Refresh Roms。"),
    "ja": (
        "リスト修復", "本体のゲームリストを修復", "リストにないゲームを追加し、本体での表示名を編集できます。",
        "未登録のゲーム {n} 件", "本体のリストに登録済み", "この機種のゲームはすべて登録済みです。",
        "この機種の純正ゲームリストが見つかりません。",
        "リストを安全に確認できなかったため、変更していません。",
        "本体で Game → MENU → Refresh Roms を選んでください。",
        "本体で更新が必要なゲーム {n} 件", "すべて選択", "選択解除", "選んだゲームを追加",
        "元のリストを PC にバックアップしてから、選んだゲームだけを追加します。既存の表示名、ゲームファイル、セーブデータはそのまま残ります。",
        "追加する", "リストにゲームを {n} 件追加しました。", "元のリストのバックアップ",
        "カードに保存されていて本体のリストに表示されないゲームです。追加するゲームを選んでください。",
        "ゲームをコピーすると、リストに登録されているか自動で確認します。「{route}」で機種と未登録のゲームを選び、"
        "「{review}」を押して「{apply}」で確定します。追加前に元のリストが PC にバックアップされます。"
        "修復に対応していない場合は、本体で Game → MENU → Refresh Roms を選んでください。"),
    "es": (
        "Reparar lista", "Reparar la lista de la consola", "Añade los juegos que faltan y edita los nombres que muestra la consola.",
        "Fuera de la lista · {n}", "En la lista de la consola", "Todos los juegos de esta plataforma figuran en la lista.",
        "No se encontró la lista original de juegos de esta plataforma.",
        "La aplicación no pudo verificar la lista de forma segura y la dejó intacta.",
        "En la consola, elige Game → MENU → Refresh Roms.",
        "Requieren actualizar la lista en la consola · {n}", "Seleccionar todo", "Borrar selección", "Añadir juegos elegidos",
        "La aplicación guardará una copia de la lista en el PC y añadirá solo los juegos elegidos. Se conservarán los nombres, los archivos de juego y las partidas guardadas.",
        "Añadir a la lista", "Juegos añadidos a la lista · {n}", "Copia de la lista original",
        "Estos juegos están en la tarjeta, pero no aparecen en la lista de la consola. Elige los que quieras añadir.",
        "Al copiar juegos, la aplicación comprueba si aparecen en la lista. Abre «{route}», elige la plataforma y marca los juegos que faltan. "
        "Pulsa «{review}» y luego «{apply}». Antes de añadirlos, se guarda una copia de la lista en el PC. "
        "Si la reparación no está disponible, elige Game → MENU → Refresh Roms en la consola."),
    "ru": (
        "Исправить список", "Исправить список игр на консоли", "Добавляйте пропущенные игры и меняйте названия на консоли.",
        "Нет в списке · {n}", "В списке игр на консоли", "Все игры этой платформы есть в списке.",
        "Штатный список игр для этой платформы не найден.",
        "Приложению не удалось безопасно проверить список. Изменений нет.",
        "На консоли выберите Game → MENU → Refresh Roms.",
        "Требуют обновления списка на консоли · {n}", "Выбрать всё", "Снять выделение", "Добавить выбранные игры",
        "Приложение сохранит копию списка на ПК и добавит только выбранные игры. Названия, файлы игр и сохранения останутся без изменений.",
        "Добавить в список", "Добавлено игр в список · {n}", "Копия исходного списка",
        "Эти игры есть на карте, но они не видны в списке на консоли. Выберите игры для добавления.",
        "После копирования приложение проверяет, появились ли игры в списке. Откройте «{route}», выберите платформу и отметьте пропущенные игры. "
        "Нажмите «{review}», затем «{apply}». Сначала приложение сохранит копию исходного списка на ПК. "
        "Если исправление недоступно, на консоли выберите Game → MENU → Refresh Roms."),
    "pt": (
        "Reparar lista", "Reparar a lista de jogos do console", "Adicione os jogos que faltam e edite os nomes exibidos no console.",
        "Fora da lista · {n}", "Na lista do console", "Todos os jogos desta plataforma estão na lista.",
        "Não foi encontrada a lista de jogos original desta plataforma.",
        "O aplicativo não conseguiu verificar a lista com segurança e a manteve intacta.",
        "No console, escolha Game → MENU → Refresh Roms.",
        "Exigem atualização da lista no console · {n}", "Selecionar tudo", "Limpar seleção", "Adicionar jogos selecionados",
        "O aplicativo fará um backup da lista no PC e adicionará apenas os jogos selecionados. Os nomes atuais, os arquivos dos jogos e os dados salvos serão mantidos.",
        "Adicionar à lista", "Jogos adicionados à lista · {n}", "Backup da lista original",
        "Estes jogos estão no cartão, mas não aparecem na lista do console. Selecione os que deseja adicionar.",
        "Após a cópia, o aplicativo verifica se os jogos aparecem na lista. Abra “{route}”, escolha a plataforma e marque os jogos que faltam. "
        "Clique em “{review}” e depois em “{apply}”. O aplicativo faz um backup da lista original no PC antes de alterá-la. "
        "Se o reparo não estiver disponível, escolha Game → MENU → Refresh Roms no console."),
    "vi": (
        "Sửa danh sách", "Sửa danh sách trò chơi trên máy", "Bổ sung trò chơi còn thiếu và chỉnh tên hiển thị trên máy chơi game.",
        "Chưa có trong danh sách · {n}", "Đã có trong danh sách trên máy", "Danh sách đã có đủ trò chơi của hệ máy này.",
        "Không tìm thấy danh sách trò chơi gốc của hệ máy này.",
        "Ứng dụng không thể kiểm tra danh sách một cách an toàn nên đã giữ nguyên danh sách.",
        "Trên máy chơi game, chọn Game → MENU → Refresh Roms.",
        "Cần làm mới danh sách trên máy · {n}", "Chọn tất cả", "Bỏ chọn", "Thêm trò chơi đã chọn",
        "Ứng dụng sẽ sao lưu danh sách vào PC rồi chỉ thêm các trò chơi đã chọn. Tên hiện tại, tệp trò chơi và dữ liệu đã lưu sẽ được giữ nguyên.",
        "Thêm vào danh sách", "Số trò chơi đã thêm vào danh sách · {n}", "Bản sao lưu danh sách gốc",
        "Các trò chơi này có trên thẻ nhưng chưa hiện trong danh sách trên máy chơi game. Hãy chọn những trò bạn muốn thêm.",
        "Sau khi sao chép, ứng dụng tự kiểm tra xem trò chơi đã có trong danh sách chưa. Mở “{route}”, chọn hệ máy và đánh dấu các trò chơi còn thiếu. "
        "Bấm “{review}”, rồi “{apply}”. Ứng dụng sẽ sao lưu danh sách gốc vào PC trước khi thêm trò chơi. "
        "Nếu không thể sửa danh sách, hãy chọn Game → MENU → Refresh Roms trên máy chơi game."),
    "th": (
        "ซ่อมรายการ", "ซ่อมรายการเกมบนเครื่อง", "เพิ่มเกมที่ตกหล่น และแก้ไขชื่อเกมบนเครื่อง",
        "เกมที่ไม่อยู่ในรายการ {n} เกม", "อยู่ในรายการบนเครื่องแล้ว", "เกมของระบบนี้อยู่ในรายการครบแล้ว",
        "ไม่พบรายการเกมของระบบนี้จากเฟิร์มแวร์เดิม",
        "แอปตรวจสอบรายการอย่างปลอดภัยไม่ได้ จึงไม่มีการเปลี่ยนแปลง",
        "บนเครื่องเกม ให้เลือก Game → MENU → Refresh Roms",
        "ต้องรีเฟรชรายการบนเครื่อง {n} เกม", "เลือกทั้งหมด", "ยกเลิกการเลือก", "เพิ่มเกมที่เลือก",
        "แอปจะสำรองรายการเดิมไว้บนพีซี แล้วเพิ่มเฉพาะเกมที่เลือก ชื่อเดิม ไฟล์เกม และข้อมูลเซฟจะยังคงอยู่",
        "เพิ่มลงในรายการ", "เพิ่มเกมลงในรายการแล้ว {n} เกม", "สำเนาสำรองของรายการเดิม",
        "เกมเหล่านี้อยู่ในการ์ดแต่ไม่ปรากฏในรายการบนเครื่องเกม เลือกเกมที่ต้องการเพิ่ม",
        "หลังคัดลอกเกม แอปจะตรวจสอบอัตโนมัติว่าเกมอยู่ในรายการหรือยัง เปิด “{route}” เลือกระบบและเกมที่ตกหล่น "
        "กด “{review}” แล้วกด “{apply}” แอปจะสำรองรายการเดิมไว้บนพีซีก่อนเพิ่มเกม "
        "หากระบบไม่รองรับการซ่อม ให้เลือก Game → MENU → Refresh Roms บนเครื่องเกม"),
    "ar": (
        "إصلاح القائمة", "إصلاح قائمة الألعاب على الجهاز", "أضف الألعاب الناقصة وعدّل الأسماء التي تظهر على جهاز الألعاب.",
        "خارج القائمة · {n}", "مدرجة في قائمة الجهاز", "جميع ألعاب هذه المنصة مدرجة في القائمة.",
        "لم يعثر التطبيق على قائمة الألعاب الأصلية لهذه المنصة.",
        "تعذّر التحقق من القائمة بأمان، فتركها التطبيق دون تغيير.",
        "على جهاز الألعاب، اختر \u2066Game → MENU → Refresh Roms\u2069.",
        "تحتاج إلى تحديث القائمة على الجهاز · {n}", "تحديد الكل", "إلغاء التحديد", "إضافة الألعاب المحددة",
        "سيحفظ التطبيق نسخة احتياطية من القائمة على الكمبيوتر ثم يضيف الألعاب المحددة فقط. ستبقى الأسماء الحالية وملفات الألعاب وبيانات الحفظ كما هي.",
        "إضافة إلى القائمة", "عدد الألعاب المضافة إلى القائمة · {n}", "نسخة احتياطية من القائمة الأصلية",
        "هذه الألعاب موجودة على البطاقة لكنها لا تظهر في قائمة الجهاز. حدّد الألعاب التي تريد إضافتها.",
        "بعد نسخ الألعاب، يتحقق التطبيق تلقائيًا من ظهورها في القائمة. افتح «{route}» واختر المنصة وحدّد الألعاب الناقصة. "
        "اضغط على «{review}» ثم «{apply}». يحفظ التطبيق أولًا نسخة احتياطية من القائمة الأصلية على الكمبيوتر. "
        "إذا لم يتوفر الإصلاح، فاختر \u2066Game → MENU → Refresh Roms\u2069 على جهاز الألعاب."),
    "fr": (
        "Réparer la liste", "Réparer la liste des jeux de la console", "Ajoutez les jeux manquants et modifiez les noms affichés sur la console.",
        "Jeux hors liste · {n}", "Dans la liste de la console", "Tous les jeux de cette plateforme figurent dans la liste.",
        "La liste de jeux d’origine de cette plateforme est introuvable.",
        "L’application n’a pas pu vérifier la liste en toute sécurité. Elle l’a laissée intacte.",
        "Sur la console, choisissez Game → MENU → Refresh Roms.",
        "Actualisation requise sur la console · {n}", "Tout sélectionner", "Tout désélectionner", "Ajouter la sélection",
        "L’application sauvegardera la liste sur le PC avant d’y ajouter les jeux sélectionnés uniquement. Les noms existants, les fichiers de jeu et les sauvegardes seront conservés.",
        "Ajouter à la liste", "Jeux ajoutés à la liste · {n}", "Copie de la liste d’origine",
        "Ces jeux sont sur la carte, mais ne figurent pas dans la liste de la console. Sélectionnez ceux à ajouter.",
        "Après la copie, l’application vérifie si les jeux figurent dans la liste. Ouvrez « {route} », choisissez la plateforme et cochez les jeux manquants. "
        "Cliquez sur « {review} », puis sur « {apply} ». L’application sauvegarde au préalable la liste d’origine sur le PC. "
        "Si la réparation est indisponible, choisissez Game → MENU → Refresh Roms sur la console."),
    "de": (
        "Liste reparieren", "Spieleliste auf dem Handheld reparieren", "Ergänze fehlende Spiele und bearbeite die Namen auf dem Handheld.",
        "Nicht gelistet · {n}", "Auf dem Handheld gelistet", "Alle Spiele für dieses System stehen in der Liste.",
        "Für dieses System wurde keine Spieleliste der Originalfirmware gefunden.",
        "Die App konnte die Liste nicht sicher prüfen und hat sie unverändert gelassen.",
        "Wähle auf dem Handheld Game → MENU → Refresh Roms.",
        "Aktualisierung am Handheld erforderlich · {n}", "Alle auswählen", "Auswahl aufheben", "Ausgewählte Spiele hinzufügen",
        "Die App sichert die Liste auf dem PC und fügt dann nur die ausgewählten Spiele hinzu. Namen, Spieldateien und Spielstände bleiben erhalten.",
        "Zur Liste hinzufügen", "Hinzugefügte Spiele · {n}", "Sicherung der ursprünglichen Liste",
        "Diese Spiele sind auf der Karte, fehlen aber in der Liste auf dem Handheld. Wähle die Spiele aus, die du hinzufügen möchtest.",
        "Nach dem Kopieren prüft die App, ob die Spiele in der Liste stehen. Öffne „{route}“, wähle das System und markiere die fehlenden Spiele. "
        "Klicke auf „{review}“ und dann auf „{apply}“. Die App sichert die ursprüngliche Liste vorab auf dem PC. "
        "Falls die Reparatur nicht verfügbar ist, wähle auf dem Handheld Game → MENU → Refresh Roms."),
    "cs": (
        "Opravit seznam", "Opravit seznam her na konzoli", "Doplňte chybějící hry a upravte názvy zobrazené na konzoli.",
        "Mimo seznam · {n}", "V seznamu na konzoli", "V seznamu jsou všechny hry pro tento systém.",
        "Původní seznam her pro tento systém se nepodařilo najít.",
        "Aplikace nemohla seznam bezpečně ověřit, proto ho ponechala beze změn.",
        "Na konzoli vyberte Game → MENU → Refresh Roms.",
        "Vyžadují aktualizaci seznamu na konzoli · {n}", "Vybrat vše", "Zrušit výběr", "Přidat vybrané hry",
        "Aplikace zálohuje seznam na PC a poté přidá pouze vybrané hry. Stávající názvy, soubory her a uložené pozice zůstanou zachovány.",
        "Přidat do seznamu", "Počet her přidaných do seznamu · {n}", "Záloha původního seznamu",
        "Tyto hry jsou na kartě, ale chybí v seznamu na konzoli. Vyberte hry, které chcete přidat.",
        "Po zkopírování aplikace zkontroluje, zda jsou hry v seznamu. Otevřete „{route}“, zvolte systém a označte chybějící hry. "
        "Klikněte na „{review}“ a pak na „{apply}“. Původní seznam se předem zálohuje na PC. "
        "Pokud oprava není dostupná, na konzoli vyberte Game → MENU → Refresh Roms."),
}


def _strings(lang, row):
    words = dict(zip(_KEYS, row, strict=True))
    arrow = " ← " if lang == "ar" else " → "
    route = arrow.join((translator(lang)("toolbox"), list_text(lang, "title"), words["tab"]))
    words["help"] = words["help"].format(route=route, review=words["review"], apply=words["apply"])
    return words


TEXT = {lang: _strings(lang, row) for lang, row in _ROWS.items()}
HELP = {lang: words["help"] for lang, words in TEXT.items()}


def cache_text(lang, key, **values):
    text = TEXT.get(lang, TEXT["en"])[key]
    return text.format(**values) if values else text
