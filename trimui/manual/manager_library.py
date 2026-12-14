"""Extra steps for the PC library in existing chapters. Keep menu names in sync with the UI."""
from ..i18n import LANGUAGES, translator
from ..art_text import COVER_HELP
from ..cache_text import HELP as REPAIR, cache_text
from ..inspect_text import BIOS_HELP, HELP as IDENTIFY, tr
from ..library_text import language
from ..list_text import HELP as LISTS, list_text, name_help
from ..wifi_help import HELP as WIRELESS


_COPY = {
    "ko": (
        "게임기를 연결하지 않아도 PC에서 게임을 정리할 수 있습니다. 연결한 뒤 필요한 게임만 골라 옮기세요.",
        "‘{pc_library} → {manage_folders}’를 여세요. ‘{folder}’에서 ‘{change}’을 누르면 백업을 저장할 위치를 고를 수 있습니다. PC에 있는 게임은 ‘{pc_games}’에서 ‘{add_folder}’로 등록하세요. ‘{save_folders}’을 눌러도 원본과 기존 백업은 이동하지 않습니다.",
        "카드를 연결하고 ‘{sync}’에서 게임별 전송 방향과 세이브 차이를 확인하세요. ‘{confirm_jobs}’을 누른 뒤 ‘{proceed}’으로 확정합니다. 동기화로 게임이 삭제되지는 않습니다.",
        "‘{games}’에 파일이나 폴더를 끌어 놓거나 ‘… → {batch}’를 선택하세요. 기종이 불분명한 항목은 직접 지정하고 검사 결과와 전체 필요 용량을 확인하세요. 첫 검사에서 추가 확인이 필요 없는 게임은 자동으로 선택됩니다. 복사할 게임만 체크해 두세요.",
        "‘{pc_library} → … → {audit}’에서 카드 없이도 사본을 SHA-256으로 다시 검사할 수 있습니다. 누락되거나 손상된 파일과 마지막 검사 날짜를 확인하세요.",
        "‘{cleanup}’에서 ‘{suggest}’을 누르면 부족한 용량에 맞춰 게임을 제안합니다. ‘{finished_first}’도 선택할 수 있습니다. 백업 후 제거할 게임을 확인하고 승인하세요.",
    ),
    "en": (
        "Organize games on your PC while the handheld is disconnected. Plug it in to transfer just the games you choose.",
        "Open {pc_library} → {manage_folders}. Under {folder}, select {change} to choose where to store backups. Under {pc_games}, use {add_folder} to list games you already own. Select {save_folders}. Original files and existing backups stay where they are.",
        "Connect the card and open {sync}. Choose a direction for each game and check any save differences. Select {confirm_jobs}, then {proceed}. Sync doesn’t remove games.",
        "Drop files or folders onto {games}, or use … → {batch}. Choose a system for uncertain matches and check the results and total space required. The first scan preselects games that need no further review. Leave only the games you want to copy checked.",
        "Open {pc_library} → … → {audit} to recheck copies against their SHA-256 hashes without the card. Look for missing or damaged files and check the date of the last scan.",
        "In {cleanup}, choose {suggest} to cover the shortfall. You can enable {finished_first}. Review and approve the games to back up and remove.",
    ),
    "zh": (
        "未连接掌机时也能在电脑上整理游戏。连接后只需传输选中的游戏。",
        "打开“{pc_library} → {manage_folders}”。在“{folder}”中点击“{change}”选择备份位置。在“{pc_games}”中点击“{add_folder}”将已有游戏加入游戏库。点击“{save_folders}”后，原文件和已有备份仍保留在原处。",
        "连接存储卡，打开“{sync}”，逐个选择游戏的传输方向并核对存档差异。点击“{confirm_jobs}”，再选择“{proceed}”。同步不会删除游戏。",
        "将文件或文件夹拖入“{games}”，或选择“⋯ → {batch}”。手动指定无法确定的平台，然后检查结果和所需总空间。首次检查时，无需进一步确认的游戏会自动勾选。请只勾选要复制的游戏。",
        "无需连接存储卡，打开“{pc_library} → ⋯ → {audit}”即可重新比对 SHA-256。查看缺失或损坏的文件及上次检查日期。",
        "在“{cleanup}”中选择“{suggest}”，根据空间缺口获取建议。可开启“{finished_first}”。确认列表后再备份并移除游戏。",
    ),
    "ja": (
        "本体を接続せずに PC でゲームを整理できます。接続後、選んだゲームだけを転送しましょう。",
        "「{pc_library} → {manage_folders}」を開きます。「{folder}」の「{change}」でバックアップ先を選びます。PC にあるゲームは「{pc_games}」の「{add_folder}」で登録します。「{save_folders}」を選んでも、元のファイルや以前のバックアップは移動しません。",
        "カードを接続し「{sync}」でゲームごとに転送方向を選び、セーブの違いを確認します。「{confirm_jobs}」から「{proceed}」に進みます。同期でゲームは削除されません。",
        "「{games}」にファイルやフォルダーをドロップするか、「… → {batch}」を選びます。判定できない機種は手動で指定し、検査結果と必要な容量の合計を確認します。初回の検査で追加確認が不要なゲームには自動でチェックが入ります。コピーするゲームだけにチェックを残してください。",
        "「{pc_library} → … → {audit}」でカードを接続せずに SHA-256 を再照合できます。不足や破損のあるファイルと前回の検証日を確認してください。",
        "「{cleanup}」で「{suggest}」を選ぶと、不足分を補う候補が表示されます。「{finished_first}」も選べます。対象を確認してからバックアップと削除を承認します。",
    ),
    "es": (
        "Organiza los juegos en el PC sin conectar la consola. Cuando la conectes, transfiere solo los que elijas.",
        "Abre {pc_library} → {manage_folders}. En «{folder}», pulsa «{change}» para elegir el destino de las copias. En «{pc_games}», usa «{add_folder}» para incluir los juegos que ya tienes. Pulsa «{save_folders}». Los originales y las copias anteriores se quedan en su sitio.",
        "Conecta la tarjeta y abre {sync}. Elige el sentido de la copia para cada juego y compara las partidas. Pulsa {confirm_jobs} y luego {proceed}. La sincronización conserva todos los juegos.",
        "Arrastra archivos o carpetas a {games} o usa … → {batch}. Asigna una plataforma a los títulos dudosos y comprueba los resultados y el espacio total necesario. En el primer análisis se marcan los juegos que no necesitan más comprobaciones. Deja marcados solo los que quieras copiar.",
        "En {pc_library} → … → {audit} puedes cotejar los valores SHA-256 sin conectar la tarjeta. Consulta los archivos que faltan o están dañados y la fecha de la última revisión.",
        "En {cleanup}, pulsa {suggest} para cubrir el espacio que falta. Puedes activar {finished_first}. Revisa y confirma los juegos que vas a guardar en el PC y retirar de la tarjeta.",
    ),
    "ru": (
        "Упорядочивайте игры на ПК без подключения консоли. Подключите её и перенесите только нужные игры.",
        "Откройте «{pc_library} → {manage_folders}». В разделе «{folder}» нажмите «{change}» и выберите место для копий. В разделе «{pc_games}» нажмите «{add_folder}», чтобы добавить игры с ПК. Нажмите «{save_folders}». Исходные файлы и старые копии останутся на месте.",
        "Подключите карту и откройте раздел «{sync}». Выберите направление для каждой игры и сравните сохранения. Нажмите «{confirm_jobs}», затем «{proceed}». Игры не удаляются.",
        "Перетащите файлы или папки в раздел «{games}» либо выберите «… → {batch}». При необходимости укажите платформу вручную. Проверьте результаты и объём, необходимый для всех игр. При первой проверке игры, не требующие уточнений, отмечаются автоматически. Оставьте отметки только у тех игр, которые хотите скопировать.",
        "В разделе «{pc_library} → … → {audit}» можно сверить хеши SHA-256 без карты. Проверьте список отсутствующих и повреждённых файлов и дату последней проверки.",
        "В разделе «{cleanup}» нажмите «{suggest}», чтобы освободить нужный объём. Можно включить «{finished_first}». Проверьте и подтвердите список игр для копирования на ПК и удаления с карты.",
    ),
    "pt": (
        "Organize seus jogos no PC mesmo com o aparelho desconectado. Ao conectar, transfira apenas os jogos que escolher.",
        "Abra {pc_library} → {manage_folders}. Em “{folder}”, clique em “{change}” e escolha onde salvar os backups. Em “{pc_games}”, use “{add_folder}” para incluir os jogos que você já tem. Clique em “{save_folders}”. Os originais e os backups anteriores ficam onde estão.",
        "Conecte o cartão e abra {sync}. Escolha o sentido da cópia para cada jogo e compare os saves. Clique em {confirm_jobs} e depois em {proceed}. A sincronização não exclui jogos.",
        "Arraste arquivos ou pastas para {games} ou use … → {batch}. Defina a plataforma quando houver dúvida e confira os resultados e o espaço total necessário. Na primeira verificação, os jogos que dispensam revisão são marcados automaticamente. Deixe marcados apenas os que deseja copiar.",
        "Em {pc_library} → … → {audit}, confira os hashes SHA-256 mesmo sem o cartão. Veja os arquivos ausentes ou danificados e a data da última verificação.",
        "Em {cleanup}, clique em {suggest} para liberar o espaço que falta. Você pode ativar {finished_first}. Confira e confirme os jogos que serão copiados para o PC e removidos do cartão.",
    ),
    "vi": (
        "Bạn có thể sắp xếp trò chơi trên PC khi chưa kết nối máy chơi game. Khi kết nối, chỉ cần chép những trò bạn chọn.",
        "Mở {pc_library} → {manage_folders}. Trong mục “{folder}”, bấm “{change}” để chọn nơi lưu bản sao. Trong mục “{pc_games}”, bấm “{add_folder}” để đưa các trò chơi có sẵn vào thư viện. Bấm “{save_folders}”. Tệp gốc và các bản sao lưu cũ vẫn ở chỗ cũ.",
        "Kết nối thẻ và mở {sync}. Chọn hướng sao chép cho từng trò và so sánh dữ liệu lưu. Bấm {confirm_jobs} rồi {proceed}. Thao tác đồng bộ không xóa trò chơi.",
        "Thả tệp hoặc thư mục vào {games} hoặc chọn … → {batch}. Tự chọn hệ máy cho các trò chưa xác định, sau đó kiểm tra kết quả và tổng dung lượng cần thiết. Ở lần kiểm tra đầu tiên, ứng dụng tự chọn các trò không cần kiểm tra thêm. Chỉ giữ dấu chọn ở những trò bạn muốn sao chép.",
        "Mở {pc_library} → … → {audit} để đối chiếu mã SHA-256 ngay cả khi chưa cắm thẻ. Kiểm tra các tệp bị thiếu hoặc hỏng và ngày kiểm tra gần nhất.",
        "Trong {cleanup}, chọn {suggest} để tìm đủ chỗ trống. Bạn có thể bật {finished_first}. Xem lại và xác nhận danh sách trò chơi cần sao lưu rồi gỡ khỏi thẻ.",
    ),
    "th": (
        "จัดเกมบนพีซีได้โดยไม่ต้องเชื่อมต่อเครื่องเกม เมื่อเชื่อมต่อแล้วให้โอนเฉพาะเกมที่เลือก",
        "เปิด {pc_library} → {manage_folders} ในส่วน “{folder}” ให้กด “{change}” เพื่อเลือกที่เก็บข้อมูลสำรอง ในส่วน “{pc_games}” ให้กด “{add_folder}” เพื่อเพิ่มเกมที่มีอยู่แล้วลงในคลัง จากนั้นกด “{save_folders}” ไฟล์ต้นฉบับและข้อมูลสำรองเดิมจะยังอยู่ที่เดิม",
        "เชื่อมต่อการ์ดแล้วเปิด {sync} เลือกทิศทางการโอนแต่ละเกมและเปรียบเทียบไฟล์เซฟ กด {confirm_jobs} แล้วเลือก {proceed} การซิงค์จะไม่ลบเกม",
        "ลากไฟล์หรือโฟลเดอร์ไปวางใน {games} หรือเลือก … → {batch} ระบุระบบเองเมื่อผลไม่ชัดเจน แล้วตรวจสอบผลและพื้นที่ทั้งหมดที่ต้องใช้ เมื่อตรวจครั้งแรก แอปจะเลือกเกมที่ไม่ต้องตรวจเพิ่มให้โดยอัตโนมัติ ให้เลือกไว้เฉพาะเกมที่ต้องการคัดลอก",
        "เปิด {pc_library} → … → {audit} เพื่อเทียบค่า SHA-256 ได้แม้ไม่ได้เสียบการ์ด ดูไฟล์ที่หายไปหรือเสียหายและวันที่ตรวจสอบครั้งล่าสุด",
        "ในหน้า {cleanup} เลือก {suggest} เพื่อหาพื้นที่ให้เพียงพอ เปิด {finished_first} ได้ตามต้องการ ตรวจสอบและยืนยันรายชื่อเกมที่จะสำรองแล้วนำออกจากการ์ด",
    ),
    "ar": (
        "رتّب ألعابك على الكمبيوتر دون توصيل جهاز الألعاب، ثم وصّله لنقل الألعاب التي تختارها فقط.",
        "افتح «{pc_library} ← {manage_folders}». في قسم «{folder}»، اضغط على «{change}» لاختيار مكان حفظ النسخ الاحتياطية. في قسم «{pc_games}»، اختر «{add_folder}» لإضافة ألعابك إلى المكتبة. اضغط على «{save_folders}». تبقى الملفات الأصلية والنسخ السابقة في مكانها.",
        "وصّل البطاقة وافتح «{sync}». حدّد اتجاه النقل لكل لعبة وقارن ملفات الحفظ. اختر «{confirm_jobs}» ثم «{proceed}». لا تُحذف الألعاب أثناء المزامنة.",
        "اسحب الملفات أو المجلدات إلى «{games}» أو اختر «… ← {batch}». حدّد المنصة يدويًا عند الشك ثم راجع النتائج والمساحة الإجمالية المطلوبة. يحدّد التطبيق تلقائيًا في الفحص الأول الألعاب التي لا تحتاج إلى مراجعة إضافية. أبقِ علامة الاختيار على الألعاب التي تريد نسخها فقط.",
        "افتح «{pc_library} ← … ← {audit}» لمقارنة بصمات SHA-256 حتى دون توصيل البطاقة. راجع الملفات المفقودة أو التالفة وتاريخ آخر فحص.",
        "في «{cleanup}» اختر «{suggest}» لتوفير المساحة الناقصة. يمكنك تفعيل «{finished_first}». راجع قائمة الألعاب المراد نسخها احتياطيًا وإزالتها من البطاقة ثم أكّد اختيارك.",
    ),
    "fr": (
        "Organisez vos jeux sur le PC sans brancher la console. Une fois celle-ci connectée, transférez uniquement les jeux de votre choix.",
        "Ouvrez {pc_library} → {manage_folders}. Dans « {folder} », cliquez sur « {change} » pour choisir où stocker les copies. Dans « {pc_games} », cliquez sur « {add_folder} » pour afficher vos jeux. Cliquez sur « {save_folders} ». Les originaux et les copies existantes restent en place.",
        "Connectez la carte et ouvrez {sync}. Choisissez le sens du transfert pour chaque jeu et comparez les sauvegardes. Cliquez sur {confirm_jobs} puis sur {proceed}. La synchronisation ne supprime aucun jeu.",
        "Déposez les fichiers ou dossiers dans {games} ou choisissez … → {batch}. Précisez la console en cas de doute. Vérifiez les résultats et l’espace total requis. Lors de la première analyse, les jeux ne nécessitant aucune vérification supplémentaire sont cochés automatiquement. Ne laissez cochés que ceux à copier.",
        "Ouvrez {pc_library} → … → {audit} pour comparer les empreintes SHA-256 même sans la carte. Vérifiez les fichiers manquants ou endommagés et la date du dernier contrôle.",
        "Dans {cleanup}, cliquez sur {suggest} pour libérer l’espace manquant. Vous pouvez activer {finished_first}. Vérifiez et confirmez les jeux à sauvegarder avant de les retirer de la carte.",
    ),
    "de": (
        "Ordne deine Spiele auf dem PC, auch wenn die Konsole nicht angeschlossen ist. Verbinde sie, um nur die ausgewählten Spiele zu übertragen.",
        "Öffne „{pc_library} → {manage_folders}“. Lege unter „{folder}“ mit „{change}“ das Ziel für Sicherungen fest. Unter „{pc_games}“ kannst du über „{add_folder}“ vorhandene Spiele aufnehmen. Klicke auf „{save_folders}“. Originale und bisherige Sicherungen bleiben am alten Speicherort.",
        "Verbinde die Karte und öffne „{sync}“. Wähle die Kopierrichtung für jedes Spiel und vergleiche die Spielstände. Wähle „{confirm_jobs}“ und dann „{proceed}“. Beim Abgleich werden keine Spiele gelöscht.",
        "Ziehe Dateien oder Ordner auf „{games}“ oder wähle „… → {batch}“. Lege die Plattform bei unklaren Treffern selbst fest und prüfe das Ergebnis und den gesamten Platzbedarf. Beim ersten Prüflauf werden Spiele ohne weiteren Prüfbedarf automatisch ausgewählt. Lass nur die Spiele markiert, die du kopieren möchtest.",
        "Über „{pc_library} → … → {audit}“ kannst du SHA-256-Prüfsummen auch ohne Karte vergleichen. Prüfe, ob Dateien fehlen oder beschädigt sind und wann die letzte Prüfung stattfand.",
        "Wähle unter „{cleanup}“ die Option „{suggest}“, um den fehlenden Platz freizugeben. Aktiviere bei Bedarf „{finished_first}“. Prüfe und bestätige die Spiele, die gesichert und von der Karte entfernt werden sollen.",
    ),
    "cs": (
        "Hry můžete uspořádat na počítači i bez připojené konzole. Po připojení přeneste jen vybrané hry.",
        "Otevřete nabídku „{pc_library} → {manage_folders}“. V části „{folder}“ klikněte na „{change}“ a vyberte umístění záloh. V části „{pc_games}“ přidejte své hry tlačítkem „{add_folder}“. Klikněte na „{save_folders}“. Původní soubory i starší zálohy zůstanou na místě.",
        "Připojte kartu a zvolte {sync}. U každé hry nastavte směr přenosu a porovnejte uložené pozice. Klikněte na {confirm_jobs} a poté na {proceed}. Synchronizace hry nemaže.",
        "Přetáhněte soubory nebo složky do části {games} nebo zvolte … → {batch}. U nejasných her vyberte platformu ručně a zkontrolujte výsledky i celkové nároky na místo. Při první kontrole se automaticky označí hry, které nevyžadují další ověření. Nechte zaškrtnuté jen hry, které chcete zkopírovat.",
        "V nabídce {pc_library} → … → {audit} můžete i bez karty porovnat otisky SHA-256. Podívejte se, zda některé soubory chybí nebo jsou poškozené a kdy proběhla poslední kontrola.",
        "V nabídce {cleanup} zvolte {suggest} a uvolněte potřebné místo. Můžete zapnout volbu {finished_first}. Zkontrolujte a potvrďte seznam her, které chcete zálohovat a odebrat z karty.",
    ),
}


_DESTINATION = {
    "ko": "‘{pc_library} → {manage_folders}’에서 ‘{change}’을 누르세요. 게임기 SD 카드와 다른 드라이브에서 백업 폴더를 고른 뒤 ‘{save_folders}’을 누르세요.",
    "en": "Open {pc_library} → {manage_folders} and select {change}. Choose a folder on a drive separate from the SD card, then select {save_folders}.",
    "zh": "打开“{pc_library} → {manage_folders}”，点击“{change}”。选择掌机 SD 卡以外的驱动器上的文件夹，再点击“{save_folders}”。",
    "ja": "「{pc_library} → {manage_folders}」で「{change}」を選びます。SD カードとは別のドライブにあるフォルダーを選び、「{save_folders}」を押します。",
    "es": "Abre «{pc_library} → {manage_folders}» y pulsa «{change}». Elige una carpeta en una unidad distinta de la tarjeta SD y pulsa «{save_folders}».",
    "ru": "Откройте «{pc_library} → {manage_folders}» и нажмите «{change}». Выберите папку на диске вне SD-карты и нажмите «{save_folders}».",
    "pt": "Abra “{pc_library} → {manage_folders}” e clique em “{change}”. Escolha uma pasta em uma unidade diferente do cartão SD e clique em “{save_folders}”.",
    "vi": "Mở “{pc_library} → {manage_folders}” và bấm “{change}”. Chọn thư mục trên ổ đĩa khác với thẻ SD rồi bấm “{save_folders}”.",
    "th": "เปิด “{pc_library} → {manage_folders}” แล้วกด “{change}” เลือกโฟลเดอร์บนไดรฟ์อื่นที่ไม่ใช่การ์ด SD แล้วกด “{save_folders}”",
    "ar": "افتح «{pc_library} ← {manage_folders}» واضغط على «{change}». اختر مجلدًا على محرك أقراص مختلف عن بطاقة SD ثم اضغط على «{save_folders}».",
    "fr": "Ouvrez « {pc_library} → {manage_folders} » et cliquez sur « {change} ». Choisissez un dossier sur un lecteur distinct de la carte SD, puis cliquez sur « {save_folders} ».",
    "de": "Öffne „{pc_library} → {manage_folders}“ und klicke auf „{change}“. Wähle einen Ordner auf einem anderen Laufwerk als der SD-Karte und klicke auf „{save_folders}“.",
    "cs": "Otevřete nabídku „{pc_library} → {manage_folders}“ a klikněte na „{change}“. Vyberte složku na jiné jednotce než na SD kartě a klikněte na „{save_folders}“.",
}


def new_steps(lang):
    t = language(lang)
    menu = {k: t(k) for k in ("pc_library", "manage_folders", "folder", "change", "pc_games", "add_folder",
                               "save_folders", "sync", "confirm_jobs", "proceed", "games", "batch",
                               "audit", "cleanup", "suggest", "finished_first")}
    _, pc, sync, batch, audit, cleanup = (line.format_map(menu) for line in _COPY[lang])
    arrow = " ← " if lang == "ar" else " → "
    return (
        ("workspace", t("pc_library"), pc),
        ("workspace", t("sync"), sync),
        ("add_game", t("batch"), batch),
        ("backup", t("audit"), audit),
        ("free_space", t("suggest"), cleanup + ("" if lang in ("ja", "zh") else " ") + t("older")),
        ("tools_overview", t("toolbox") + arrow + tr(lang, "heading"), IDENTIFY[lang]),
        ("tools_overview", "BIOS", BIOS_HELP[lang] + ("" if lang in ("ja", "zh") else " ") + tr(lang, "bios_note")),
        ("tools_overview", t("toolbox") + arrow + list_text(lang, "title"), LISTS[lang]),
        ("tools_overview", cache_text(lang, "title"), REPAIR[lang]),
        ("game_notes", list_text(lang, "names"), name_help(lang, t, arrow)),
        ("wifi_transfer", t("wireless") + " · mDNS", WIRELESS[lang]),
    )


def revise(topics):
    for lang in LANGUAGES:
        old = translator(lang)("backups")
        t = language(lang)
        current = t("pc_library")
        # Only rename menu references. "PC backups" also describes actual files elsewhere.
        for topic in ("workspace", "backup", "restore", "restore_saves"):
            title, intro, steps, tip = topics[topic][lang]
            steps = tuple((heading, body.replace(old, current).replace("Zálohách na PC", "Knihovně na PC")
                           .replace("otevřete Knihovna na PC", "otevřete nabídku Knihovna na PC")
                           .replace("라이브러리’을", "라이브러리’를"))
                          for heading, body in steps)
            if topic == "backup":
                # Folder changes now take effect when the settings dialog is saved.
                menu = {k: t(k) for k in ("pc_library", "manage_folders", "change", "save_folders")}
                steps = ((steps[0][0], _DESTINATION[lang].format_map(menu)), *steps[1:])
            topics[topic][lang] = title, intro, steps, tip
        title, intro, steps, tip = topics["find_art"][lang]
        cover = COVER_HELP[lang].format(all=t("all"), review=tr(lang, "review"))
        topics["find_art"][lang] = title, intro, (*steps[:2], (steps[2][0], cover), *steps[3:]), tip
        for topic, heading, body in new_steps(lang):
            title, intro, steps, tip = topics[topic][lang]
            topics[topic][lang] = title, intro, (*steps, (heading, body)), tip
    return topics
