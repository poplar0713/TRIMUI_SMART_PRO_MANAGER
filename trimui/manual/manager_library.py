"""Extra steps for the PC library in existing chapters. Keep menu names in sync with the UI."""
from ..i18n import LANGUAGES, translator
from ..inspect_text import HELP as IDENTIFY, tr
from ..library_text import language
from ..list_text import HELP as LISTS, list_text
from ..wifi_help import HELP as WIRELESS


_COPY = {
    "ko": (
        "게임기를 연결하지 않아도 PC에서 게임을 정리할 수 있습니다. 연결한 뒤 필요한 게임만 골라 옮기세요.",
        "‘{pc_library} → {add_folder}’에서 기종을 고르거나 자동 감지를 사용하세요. 게임 파일이나 폴더를 추가하고 ‘{apply_pc}’을 누르세요. 원본은 그대로 유지됩니다. 게임을 열면 표지와 메모를 편집할 수 있습니다.",
        "카드를 연결하고 ‘{sync}’에서 게임별 전송 방향과 세이브 차이를 확인하세요. ‘{confirm_jobs}’을 누른 뒤 ‘{proceed}’으로 확정합니다. 동기화로 게임이 삭제되지는 않습니다.",
        "‘{games}’에 파일이나 폴더를 끌어 놓거나 ‘… → {batch}’를 선택하세요. 기종이 불분명한 항목은 직접 지정하고 검사 결과와 전체 필요 용량을 확인하세요.",
        "‘{pc_library} → … → {audit}’에서 카드 없이도 사본을 SHA-256으로 다시 검사할 수 있습니다. 누락되거나 손상된 파일과 마지막 검사 날짜를 확인하세요.",
        "‘{cleanup}’에서 ‘{suggest}’을 누르면 부족한 용량에 맞춰 게임을 제안합니다. ‘{finished_first}’도 선택할 수 있습니다. 백업 후 제거할 게임을 확인하고 승인하세요.",
    ),
    "en": (
        "Organize games on your PC while the handheld is disconnected. Plug it in to transfer just the games you choose.",
        "Open {pc_library} → {add_folder}. Choose a system or leave it on Auto, add files or folders and select {apply_pc}. Originals stay in place. Open a game to edit its cover or notes.",
        "Connect the card and open {sync}. Choose a direction for each game and check any save differences. Select {confirm_jobs}, then {proceed}. Sync doesn’t remove games.",
        "Drop files or folders onto {games}, or use … → {batch}. Choose a system for uncertain matches and check the results and total space required.",
        "Open {pc_library} → … → {audit} to recheck copies against their SHA-256 hashes without the card. Look for missing or damaged files and check the date of the last scan.",
        "In {cleanup}, choose {suggest} to cover the shortfall. You can enable {finished_first}. Review and approve the games to back up and remove.",
    ),
    "zh": (
        "未连接掌机时也能在电脑上整理游戏。连接后只需传输选中的游戏。",
        "打开“{pc_library} → {add_folder}”，选择平台或保留自动识别。添加文件或文件夹后点击“{apply_pc}”。原文件保留在原处。打开游戏即可编辑封面和笔记。",
        "连接存储卡，打开“{sync}”，逐个选择游戏的传输方向并核对存档差异。点击“{confirm_jobs}”，再选择“{proceed}”。同步不会删除游戏。",
        "将文件或文件夹拖入“{games}”，或选择“⋯ → {batch}”。手动指定无法确定的平台，然后检查结果和所需总空间。",
        "无需连接存储卡，打开“{pc_library} → ⋯ → {audit}”即可重新比对 SHA-256。查看缺失或损坏的文件及上次检查日期。",
        "在“{cleanup}”中选择“{suggest}”，根据空间缺口获取建议。可开启“{finished_first}”。确认列表后再备份并移除游戏。",
    ),
    "ja": (
        "本体を接続せずに PC でゲームを整理できます。接続後、選んだゲームだけを転送しましょう。",
        "「{pc_library} → {add_folder}」で機種を選ぶか、自動のままにします。ファイルやフォルダーを追加し「{apply_pc}」を選びます。元のファイルは移動しません。ゲームを開くとカバーやメモを編集できます。",
        "カードを接続し「{sync}」でゲームごとに転送方向を選び、セーブの違いを確認します。「{confirm_jobs}」から「{proceed}」に進みます。同期でゲームは削除されません。",
        "「{games}」にファイルやフォルダーをドロップするか、「… → {batch}」を選びます。判定できない機種は手動で指定し、検査結果と必要な容量の合計を確認します。",
        "「{pc_library} → … → {audit}」でカードを接続せずに SHA-256 を再照合できます。不足や破損のあるファイルと前回の検証日を確認してください。",
        "「{cleanup}」で「{suggest}」を選ぶと、不足分を補う候補が表示されます。「{finished_first}」も選べます。対象を確認してからバックアップと削除を承認します。",
    ),
    "es": (
        "Organiza los juegos en el PC sin conectar la consola. Cuando la conectes, transfiere solo los que elijas.",
        "Abre {pc_library} → {add_folder}. Elige una plataforma o deja la detección automática. Añade archivos o carpetas y pulsa {apply_pc}. Los originales se quedan donde están. Abre un juego para editar la portada y las notas.",
        "Conecta la tarjeta y abre {sync}. Elige el sentido de la copia para cada juego y compara las partidas. Pulsa {confirm_jobs} y luego {proceed}. La sincronización conserva todos los juegos.",
        "Arrastra archivos o carpetas a {games} o usa … → {batch}. Asigna una plataforma a los títulos dudosos y comprueba los resultados y el espacio total necesario.",
        "En {pc_library} → … → {audit} puedes cotejar los valores SHA-256 sin conectar la tarjeta. Consulta los archivos que faltan o están dañados y la fecha de la última revisión.",
        "En {cleanup}, pulsa {suggest} para cubrir el espacio que falta. Puedes activar {finished_first}. Revisa y confirma los juegos que vas a guardar en el PC y retirar de la tarjeta.",
    ),
    "ru": (
        "Упорядочивайте игры на ПК без подключения консоли. Подключите её и перенесите только нужные игры.",
        "Откройте «{pc_library} → {add_folder}». Выберите платформу или оставьте автоопределение. Добавьте файлы или папки и нажмите «{apply_pc}». Исходные файлы останутся на месте. Откройте игру, чтобы изменить обложку или заметки.",
        "Подключите карту и откройте раздел «{sync}». Выберите направление для каждой игры и сравните сохранения. Нажмите «{confirm_jobs}», затем «{proceed}». Игры не удаляются.",
        "Перетащите файлы или папки в раздел «{games}» либо выберите «… → {batch}». При необходимости укажите платформу вручную. Проверьте результаты и объём, необходимый для всех игр.",
        "В разделе «{pc_library} → … → {audit}» можно сверить хеши SHA-256 без карты. Проверьте список отсутствующих и повреждённых файлов и дату последней проверки.",
        "В разделе «{cleanup}» нажмите «{suggest}», чтобы освободить нужный объём. Можно включить «{finished_first}». Проверьте и подтвердите список игр для копирования на ПК и удаления с карты.",
    ),
    "pt": (
        "Organize seus jogos no PC mesmo com o aparelho desconectado. Ao conectar, transfira apenas os jogos que escolher.",
        "Abra {pc_library} → {add_folder}. Escolha uma plataforma ou mantenha a detecção automática. Adicione arquivos ou pastas e clique em {apply_pc}. Os originais ficam onde estão. Abra um jogo para editar a capa ou as notas.",
        "Conecte o cartão e abra {sync}. Escolha o sentido da cópia para cada jogo e compare os saves. Clique em {confirm_jobs} e depois em {proceed}. A sincronização não exclui jogos.",
        "Arraste arquivos ou pastas para {games} ou use … → {batch}. Defina a plataforma quando houver dúvida e confira os resultados e o espaço total necessário.",
        "Em {pc_library} → … → {audit}, confira os hashes SHA-256 mesmo sem o cartão. Veja os arquivos ausentes ou danificados e a data da última verificação.",
        "Em {cleanup}, clique em {suggest} para liberar o espaço que falta. Você pode ativar {finished_first}. Confira e confirme os jogos que serão copiados para o PC e removidos do cartão.",
    ),
    "vi": (
        "Bạn có thể sắp xếp trò chơi trên PC khi chưa kết nối máy chơi game. Khi kết nối, chỉ cần chép những trò bạn chọn.",
        "Mở {pc_library} → {add_folder}. Chọn hệ máy hoặc để tự động nhận diện, thêm tệp hay thư mục rồi bấm {apply_pc}. Tệp gốc vẫn ở chỗ cũ. Mở trò chơi để sửa ảnh bìa và ghi chú.",
        "Kết nối thẻ và mở {sync}. Chọn hướng sao chép cho từng trò và so sánh dữ liệu lưu. Bấm {confirm_jobs} rồi {proceed}. Thao tác đồng bộ không xóa trò chơi.",
        "Thả tệp hoặc thư mục vào {games} hoặc chọn … → {batch}. Tự chọn hệ máy cho các trò chưa xác định, sau đó kiểm tra kết quả và tổng dung lượng cần thiết.",
        "Mở {pc_library} → … → {audit} để đối chiếu mã SHA-256 ngay cả khi chưa cắm thẻ. Kiểm tra các tệp bị thiếu hoặc hỏng và ngày kiểm tra gần nhất.",
        "Trong {cleanup}, chọn {suggest} để tìm đủ chỗ trống. Bạn có thể bật {finished_first}. Xem lại và xác nhận danh sách trò chơi cần sao lưu rồi gỡ khỏi thẻ.",
    ),
    "th": (
        "จัดเกมบนพีซีได้โดยไม่ต้องเชื่อมต่อเครื่องเกม เมื่อเชื่อมต่อแล้วให้โอนเฉพาะเกมที่เลือก",
        "เปิด {pc_library} → {add_folder} เลือกระบบหรือให้ตรวจหาอัตโนมัติ เพิ่มไฟล์หรือโฟลเดอร์แล้วกด {apply_pc} ไฟล์ต้นฉบับจะอยู่ที่เดิม เปิดเกมเพื่อแก้ไขปกและบันทึกย่อ",
        "เชื่อมต่อการ์ดแล้วเปิด {sync} เลือกทิศทางการโอนแต่ละเกมและเปรียบเทียบไฟล์เซฟ กด {confirm_jobs} แล้วเลือก {proceed} การซิงค์จะไม่ลบเกม",
        "ลากไฟล์หรือโฟลเดอร์ไปวางใน {games} หรือเลือก … → {batch} ระบุระบบเองเมื่อผลไม่ชัดเจน แล้วตรวจสอบผลและพื้นที่ทั้งหมดที่ต้องใช้",
        "เปิด {pc_library} → … → {audit} เพื่อเทียบค่า SHA-256 ได้แม้ไม่ได้เสียบการ์ด ดูไฟล์ที่หายไปหรือเสียหายและวันที่ตรวจสอบครั้งล่าสุด",
        "ในหน้า {cleanup} เลือก {suggest} เพื่อหาพื้นที่ให้เพียงพอ เปิด {finished_first} ได้ตามต้องการ ตรวจสอบและยืนยันรายชื่อเกมที่จะสำรองแล้วนำออกจากการ์ด",
    ),
    "ar": (
        "رتّب ألعابك على الكمبيوتر دون توصيل جهاز الألعاب، ثم وصّله لنقل الألعاب التي تختارها فقط.",
        "افتح «{pc_library} ← {add_folder}». اختر المنصة أو اترك التعرّف التلقائي، وأضف ملفات أو مجلدات ثم اضغط «{apply_pc}». تبقى الملفات الأصلية في مكانها. افتح اللعبة لتعديل الغلاف والملاحظات.",
        "وصّل البطاقة وافتح «{sync}». حدّد اتجاه النقل لكل لعبة وقارن ملفات الحفظ. اختر «{confirm_jobs}» ثم «{proceed}». لا تُحذف الألعاب أثناء المزامنة.",
        "اسحب الملفات أو المجلدات إلى «{games}» أو اختر «… ← {batch}». حدّد المنصة يدويًا عند الشك ثم راجع النتائج والمساحة الإجمالية المطلوبة.",
        "افتح «{pc_library} ← … ← {audit}» لمقارنة بصمات SHA-256 حتى دون توصيل البطاقة. راجع الملفات المفقودة أو التالفة وتاريخ آخر فحص.",
        "في «{cleanup}» اختر «{suggest}» لتوفير المساحة الناقصة. يمكنك تفعيل «{finished_first}». راجع قائمة الألعاب المراد نسخها احتياطيًا وإزالتها من البطاقة ثم أكّد اختيارك.",
    ),
    "fr": (
        "Organisez vos jeux sur le PC sans brancher la console. Une fois celle-ci connectée, transférez uniquement les jeux de votre choix.",
        "Ouvrez {pc_library} → {add_folder}. Choisissez une console ou gardez la détection automatique. Ajoutez des fichiers ou des dossiers et cliquez sur {apply_pc}. Les originaux restent en place. Ouvrez un jeu pour modifier sa jaquette ou vos notes.",
        "Connectez la carte et ouvrez {sync}. Choisissez le sens du transfert pour chaque jeu et comparez les sauvegardes. Cliquez sur {confirm_jobs} puis sur {proceed}. La synchronisation ne supprime aucun jeu.",
        "Déposez les fichiers ou dossiers dans {games} ou choisissez … → {batch}. Précisez la console en cas de doute. Vérifiez les résultats et l’espace total requis.",
        "Ouvrez {pc_library} → … → {audit} pour comparer les empreintes SHA-256 même sans la carte. Vérifiez les fichiers manquants ou endommagés et la date du dernier contrôle.",
        "Dans {cleanup}, cliquez sur {suggest} pour libérer l’espace manquant. Vous pouvez activer {finished_first}. Vérifiez et confirmez les jeux à sauvegarder avant de les retirer de la carte.",
    ),
    "de": (
        "Ordne deine Spiele auf dem PC, auch wenn die Konsole nicht angeschlossen ist. Verbinde sie, um nur die ausgewählten Spiele zu übertragen.",
        "Öffne „{pc_library} → {add_folder}“. Wähle eine Plattform oder nutze die automatische Erkennung. Füge Dateien oder Ordner hinzu und klicke auf „{apply_pc}“. Die Originale bleiben am Speicherort. Öffne ein Spiel, um Cover und Notizen zu bearbeiten.",
        "Verbinde die Karte und öffne „{sync}“. Wähle die Kopierrichtung für jedes Spiel und vergleiche die Spielstände. Wähle „{confirm_jobs}“ und dann „{proceed}“. Beim Abgleich werden keine Spiele gelöscht.",
        "Ziehe Dateien oder Ordner auf „{games}“ oder wähle „… → {batch}“. Lege die Plattform bei unklaren Treffern selbst fest und prüfe das Ergebnis und den gesamten Platzbedarf.",
        "Über „{pc_library} → … → {audit}“ kannst du SHA-256-Prüfsummen auch ohne Karte vergleichen. Prüfe, ob Dateien fehlen oder beschädigt sind und wann die letzte Prüfung stattfand.",
        "Wähle unter „{cleanup}“ die Option „{suggest}“, um den fehlenden Platz freizugeben. Aktiviere bei Bedarf „{finished_first}“. Prüfe und bestätige die Spiele, die gesichert und von der Karte entfernt werden sollen.",
    ),
    "cs": (
        "Hry můžete uspořádat na počítači i bez připojené konzole. Po připojení přeneste jen vybrané hry.",
        "Otevřete {pc_library} → {add_folder}. Zvolte platformu nebo ponechte automatické rozpoznání. Přidejte soubory či složky a stiskněte {apply_pc}. Originály zůstanou na místě. Po otevření hry můžete upravit obal a poznámky.",
        "Připojte kartu a zvolte {sync}. U každé hry nastavte směr přenosu a porovnejte uložené pozice. Klikněte na {confirm_jobs} a poté na {proceed}. Synchronizace hry nemaže.",
        "Přetáhněte soubory nebo složky do části {games} nebo zvolte … → {batch}. U nejasných her vyberte platformu ručně a zkontrolujte výsledky i celkové nároky na místo.",
        "V nabídce {pc_library} → … → {audit} můžete i bez karty porovnat otisky SHA-256. Podívejte se, zda některé soubory chybí nebo jsou poškozené a kdy proběhla poslední kontrola.",
        "V nabídce {cleanup} zvolte {suggest} a uvolněte potřebné místo. Můžete zapnout volbu {finished_first}. Zkontrolujte a potvrďte seznam her, které chcete zálohovat a odebrat z karty.",
    ),
}


def new_steps(lang):
    t = language(lang)
    menu = {k: t(k) for k in ("pc_library", "add_folder", "apply_pc", "sync", "confirm_jobs",
                               "proceed", "games", "batch", "audit", "cleanup", "suggest", "finished_first")}
    _, pc, sync, batch, audit, cleanup = (line.format_map(menu) for line in _COPY[lang])
    arrow = " ← " if lang == "ar" else " → "
    return (
        ("workspace", t("pc_library"), pc),
        ("workspace", t("sync"), sync),
        ("add_game", t("batch"), batch),
        ("backup", t("audit"), audit),
        ("free_space", t("suggest"), cleanup + ("" if lang in ("ja", "zh") else " ") + t("older")),
        ("find_art", t("toolbox") + arrow + tr(lang, "heading"), IDENTIFY[lang]),
        ("tools_overview", t("toolbox") + arrow + list_text(lang, "title"), LISTS[lang]),
        ("wifi_transfer", t("wireless") + " · mDNS", WIRELESS[lang]),
    )


def revise(topics):
    for lang in LANGUAGES:
        old = translator(lang)("backups")
        current = language(lang)("pc_library")
        # Only rename menu references. "PC backups" also describes actual files elsewhere.
        for topic in ("workspace", "backup", "restore", "restore_saves"):
            title, intro, steps, tip = topics[topic][lang]
            steps = tuple((heading, body.replace(old, current).replace("Zálohách na PC", "Knihovně na PC")
                           .replace("otevřete Knihovna na PC", "otevřete nabídku Knihovna na PC")
                           .replace("라이브러리’을", "라이브러리’를"))
                          for heading, body in steps)
            topics[topic][lang] = title, intro, steps, tip
        for topic, heading, body in new_steps(lang):
            title, intro, steps, tip = topics[topic][lang]
            topics[topic][lang] = title, intro, (*steps, (heading, body)), tip
    return topics
