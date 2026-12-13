"""Localized game-list exchange and console display name editor."""

_KEYS = ("title", "intro", "export", "names", "import", "cleanup", "undo",
         "review", "apply", "unavailable", "invalid", "skipped", "not_found",
         "unsaved", "discard", "done", "group_hint", "new_group", "help")

_ROWS = {
    "ko": (
        "게임 목록 관리", "게임기 표시명을 편집하거나 게임 목록과 컬렉션을 공유하세요.",
        "내보내기", "게임기 표시명", "가져오기", "지역·버전 표기 정리", "이전 이름 불러오기",
        "변경 내용 확인", "게임기에 저장",
        "편집 가능한 순정 캐시가 없습니다. 게임기에서 게임 목록을 갱신한 뒤 다시 연결하세요.",
        "파일 형식과 이름을 확인하세요. 내보낼 때는 새 파일명을 사용하세요.",
        "건너뜀", "이 목록에 맞는 이전 백업이 없습니다.", "저장하지 않은 변경 사항이 있습니다.",
        "변경 사항 버리기", "완료",
        "JSON에는 컬렉션 이름과 게임 경로의 해시만 담깁니다. 상대 경로가 같은 게임끼리 연결됩니다.",
        "새 컬렉션으로 추가",
        "기종을 선택한 뒤 게임기 표시명을 편집하거나 gamelist.xml에서 이름을 가져오세요. 순정 cache7에 있는 항목만 바뀌며 원본 캐시는 PC에 백업됩니다. 게임기에서 목록을 갱신하면 이름이 초기화될 수 있습니다. CSV나 HTML로 플레이 기록을 내보내고 JSON으로 컬렉션을 공유할 수 있습니다."),
    "en": (
        "Game lists", "Edit names on the handheld or share game lists and collections.",
        "Export", "Names on device", "Import", "Trim region and version tags", "Load previous names",
        "Review changes", "Save to device",
        "No editable stock cache. Refresh the game list on the handheld and reconnect.",
        "Check the file format and names. Choose a new filename for exports.",
        "Skipped", "No earlier backup matches this list.", "You have unsaved changes.",
        "Discard changes", "Done",
        "JSON contains only the collection name and hashes of game paths. Games match by relative path.",
        "Add as a new collection",
        "Choose a system and edit display names or import them from gamelist.xml. Only existing stock cache7 entries change. The app backs up the original cache to your PC. Refreshing the list on the handheld may reset names. Export play history to CSV or HTML and share collections as JSON."),
    "zh": (
        "游戏列表", "编辑掌机上的游戏名称，或分享游戏列表和合集。",
        "导出", "掌机显示名称", "导入", "去除地区和版本标记", "加载之前的名称",
        "查看更改", "保存到掌机",
        "未找到可编辑的原厂缓存。请在掌机上刷新游戏列表后重新连接。",
        "请检查文件格式和名称。导出时请使用新的文件名。",
        "已跳过", "没有与此列表匹配的旧备份。", "有尚未保存的更改。",
        "放弃更改", "完成",
        "JSON 只包含合集名称和游戏路径的哈希值。游戏按相对路径匹配。",
        "添加为新合集",
        "选择平台后可编辑显示名称或从 gamelist.xml 导入。仅修改原厂 cache7 中已有的条目，原缓存会备份到电脑。在掌机上刷新列表可能会重置名称。可将游玩记录导出为 CSV 或 HTML，并用 JSON 分享合集。"),
    "ja": (
        "ゲームリスト", "本体での表示名を編集したり、ゲームリストやコレクションを共有したりできます。",
        "書き出し", "本体の表示名", "読み込み", "地域・バージョン表記を削除", "以前の名前を読み込む",
        "変更を確認", "本体に保存",
        "編集できる純正キャッシュがありません。本体でゲームリストを更新し、再接続してください。",
        "ファイルの形式と名前を確認してください。書き出すときは新しいファイル名を指定してください。",
        "スキップ", "このリストに対応する以前のバックアップはありません。", "保存していない変更があります。",
        "変更を破棄", "完了",
        "JSON にはコレクション名とゲームのパスのハッシュだけが含まれます。相対パスが一致するゲームを照合します。",
        "新規コレクションとして追加",
        "機種を選び、表示名を編集するか gamelist.xml から読み込みます。純正の cache7 にある項目だけを変更し、元のキャッシュは PC にバックアップします。本体でリストを更新すると名前が元に戻る場合があります。プレイ履歴は CSV や HTML に書き出せます。コレクションの共有には JSON を使います。"),
    "es": (
        "Listas de juegos", "Edita nombres en la consola o comparte listas de juegos y colecciones.",
        "Exportar", "Nombres en la consola", "Importar", "Quitar región y versión", "Cargar nombres anteriores",
        "Revisar cambios", "Guardar en la consola",
        "No hay caché original editable. Actualiza la lista en la consola y vuelve a conectarla.",
        "Comprueba el formato y los nombres. Usa un nombre de archivo nuevo al exportar.",
        "Omitidos", "No hay una copia anterior para esta lista.", "Hay cambios sin guardar.",
        "Descartar cambios", "Listo",
        "El JSON solo incluye el nombre de la colección y los hashes de las rutas. Los juegos se identifican por su ruta relativa.",
        "Añadir como colección nueva",
        "Elige un sistema y edita los nombres o impórtalos desde gamelist.xml. Solo se cambian entradas existentes del cache7 original y se guarda una copia en el PC. Actualizar la lista en la consola puede restablecer los nombres. Exporta el historial a CSV o HTML y comparte colecciones en JSON."),
    "ru": (
        "Списки игр", "Изменяйте названия на консоли и делитесь списками игр и коллекциями.",
        "Экспорт", "Названия на консоли", "Импорт", "Убрать регион и версию", "Загрузить прежние названия",
        "Проверить изменения", "Сохранить на консоли",
        "Нет доступного для правки штатного кеша. Обновите список игр на консоли и подключите её снова.",
        "Проверьте формат и названия. Для экспорта укажите новое имя файла.",
        "Пропущено", "Для этого списка нет подходящей резервной копии.", "Есть несохранённые изменения.",
        "Отменить изменения", "Готово",
        "JSON содержит только имя коллекции и хеши путей к играм. Игры сопоставляются по относительному пути.",
        "Создать коллекцию",
        "Выберите систему и измените названия или загрузите их из gamelist.xml. Меняются только имеющиеся записи штатного cache7. Исходный кеш сохраняется на ПК. Обновление списка на консоли может сбросить названия. Историю игр можно экспортировать в CSV или HTML, а коллекции передавать в JSON."),
    "pt": (
        "Listas de jogos", "Edite nomes no console ou compartilhe listas de jogos e coleções.",
        "Exportar", "Nomes no console", "Importar", "Remover região e versão", "Carregar nomes anteriores",
        "Revisar alterações", "Salvar no console",
        "Não há cache original editável. Atualize a lista de jogos no console e conecte-o de novo.",
        "Confira o formato e os nomes. Use um novo nome de arquivo ao exportar.",
        "Ignorados", "Nenhum backup anterior corresponde a esta lista.", "Há alterações não salvas.",
        "Descartar alterações", "Pronto",
        "O JSON inclui apenas o nome da coleção e os hashes dos caminhos dos jogos. Os jogos são identificados pelo caminho relativo.",
        "Adicionar como nova coleção",
        "Escolha um sistema e edite os nomes ou importe-os de gamelist.xml. Só as entradas existentes no cache7 original são alteradas. O app salva um backup do cache no PC. Atualizar a lista no console pode redefinir os nomes. Exporte o histórico em CSV ou HTML e compartilhe coleções em JSON."),
    "vi": (
        "Danh sách trò chơi", "Sửa tên trên máy chơi game hoặc chia sẻ danh sách và bộ sưu tập.",
        "Xuất", "Tên trên máy", "Nhập", "Bỏ vùng và phiên bản", "Tải tên trước đây",
        "Xem thay đổi", "Lưu vào máy chơi game",
        "Không tìm thấy bộ nhớ đệm gốc có thể sửa. Hãy làm mới danh sách trên máy rồi kết nối lại.",
        "Kiểm tra định dạng và tên. Hãy chọn tên tệp mới khi xuất.",
        "Đã bỏ qua", "Không có bản sao lưu cũ phù hợp với danh sách này.", "Có thay đổi chưa lưu.",
        "Bỏ thay đổi", "Hoàn tất",
        "JSON chỉ chứa tên bộ sưu tập và mã băm đường dẫn trò chơi. Các trò chơi được ghép theo đường dẫn tương đối.",
        "Thêm thành bộ sưu tập mới",
        "Chọn hệ máy rồi sửa tên hoặc nhập từ gamelist.xml. Ứng dụng chỉ sửa mục có sẵn trong cache7 gốc và sao lưu bộ nhớ đệm vào PC. Làm mới danh sách trên máy có thể đặt lại tên. Bạn có thể xuất lịch sử chơi sang CSV hoặc HTML và chia sẻ bộ sưu tập bằng JSON."),
    "th": (
        "รายชื่อเกม", "แก้ไขชื่อเกม แชร์รายชื่อเกม และคอลเลกชัน",
        "ส่งออก", "ชื่อบนเครื่องเกม", "นำเข้า", "ลบป้ายภูมิภาคและเวอร์ชัน", "โหลดชื่อก่อนหน้า",
        "ตรวจสอบการเปลี่ยนแปลง", "บันทึกลงเครื่องเกม",
        "ไม่พบแคชเดิมที่แก้ไขได้ รีเฟรชรายชื่อเกมบนเครื่องแล้วเชื่อมต่ออีกครั้ง",
        "ตรวจสอบรูปแบบและชื่อไฟล์ ใช้ชื่อไฟล์ใหม่เมื่อส่งออก",
        "ข้าม", "ไม่พบข้อมูลสำรองก่อนหน้าที่ตรงกับรายการนี้", "มีการเปลี่ยนแปลงที่ยังไม่ได้บันทึก",
        "ทิ้งการเปลี่ยนแปลง", "เสร็จแล้ว",
        "JSON มีเฉพาะชื่อคอลเลกชันและค่าแฮชของพาธเกม ระบบจับคู่เกมตามพาธสัมพัทธ์",
        "เพิ่มเป็นคอลเลกชันใหม่",
        "เลือกระบบแล้วแก้ไขชื่อหรือนำเข้าจาก gamelist.xml แอปจะแก้ไขเฉพาะรายการเดิมใน cache7 ของระบบเดิม และสำรองแคชไว้ในพีซี การรีเฟรชรายการบนเครื่องเกมอาจรีเซ็ตชื่อได้ ส่งออกประวัติการเล่นเป็น CSV หรือ HTML และแชร์คอลเลกชันด้วย JSON"),
    "ar": (
        "قوائم الألعاب", "عدّل الأسماء على الجهاز أو شارك قوائم الألعاب والمجموعات.",
        "تصدير", "الأسماء على الجهاز", "استيراد", "إزالة وسوم المنطقة والإصدار", "تحميل الأسماء السابقة",
        "مراجعة التغييرات", "حفظ على الجهاز",
        "لم يُعثر على ذاكرة مؤقتة أصلية قابلة للتعديل. حدّث قائمة الألعاب على الجهاز ثم أعد توصيله.",
        "تحقق من تنسيق الملف والأسماء. استخدم اسم ملف جديدًا عند التصدير.",
        "تم تخطيها", "لا توجد نسخة احتياطية سابقة تطابق هذه القائمة.", "لديك تغييرات غير محفوظة.",
        "تجاهل التغييرات", "تم",
        "يحتوي ملف JSON فقط على اسم المجموعة وبصمات مسارات الألعاب. تتم مطابقة الألعاب حسب المسار النسبي.",
        "إضافة كمجموعة جديدة",
        "اختر نظامًا وعدّل الأسماء أو استوردها من gamelist.xml. تتغير فقط العناصر الموجودة في cache7 الأصلي، ويحتفظ الكمبيوتر بنسخة احتياطية. قد يؤدي تحديث القائمة على الجهاز إلى إعادة ضبط الأسماء. صدّر سجل اللعب بصيغة CSV أو HTML وشارك المجموعات بصيغة JSON."),
    "fr": (
        "Listes de jeux", "Modifiez les noms sur la console ou partagez vos listes et collections.",
        "Exporter", "Noms sur la console", "Importer", "Retirer région et version", "Charger les anciens noms",
        "Vérifier les modifications", "Enregistrer sur la console",
        "Aucun cache d’origine modifiable. Actualisez la liste sur la console puis reconnectez-la.",
        "Vérifiez le format et les noms. Choisissez un nouveau nom de fichier pour l’export.",
        "Ignorés", "Aucune sauvegarde antérieure ne correspond à cette liste.", "Des modifications ne sont pas enregistrées.",
        "Abandonner les modifications", "Terminé",
        "Le JSON contient uniquement le nom de la collection et les empreintes des chemins de jeux. Les chemins relatifs servent à identifier les jeux.",
        "Ajouter comme nouvelle collection",
        "Choisissez un système et modifiez les noms ou importez-les depuis gamelist.xml. Seules les entrées du cache7 d’origine sont modifiées. Le cache est sauvegardé sur le PC. Actualiser la liste sur la console peut réinitialiser les noms. Exportez l’historique en CSV ou HTML et partagez les collections en JSON."),
    "de": (
        "Spielelisten", "Namen auf der Konsole bearbeiten und Spielelisten oder Sammlungen teilen.",
        "Exportieren", "Namen auf der Konsole", "Importieren", "Region und Version entfernen", "Frühere Namen laden",
        "Änderungen prüfen", "Auf Konsole speichern",
        "Kein bearbeitbarer Originalcache. Aktualisiere die Spieleliste auf der Konsole und verbinde sie erneut.",
        "Prüfe das Dateiformat und die Namen. Wähle beim Export einen neuen Dateinamen.",
        "Übersprungen", "Keine frühere Sicherung passt zu dieser Liste.", "Es gibt ungespeicherte Änderungen.",
        "Änderungen verwerfen", "Fertig",
        "JSON enthält nur den Sammlungsnamen und die Hashwerte der Spielpfade. Spiele werden über den relativen Pfad zugeordnet.",
        "Als neue Sammlung hinzufügen",
        "Wähle ein System und bearbeite die Namen oder importiere sie aus gamelist.xml. Nur vorhandene Einträge im originalen cache7 ändern sich. Der Cache wird auf dem PC gesichert. Das Aktualisieren der Liste auf der Konsole kann die Namen zurücksetzen. Exportiere den Spielverlauf als CSV oder HTML und teile Sammlungen per JSON."),
    "cs": (
        "Seznamy her", "Upravte názvy na konzoli nebo sdílejte seznamy her a kolekce.",
        "Exportovat", "Názvy na konzoli", "Importovat", "Odebrat region a verzi", "Načíst dřívější názvy",
        "Zkontrolovat změny", "Uložit na konzoli",
        "Původní mezipaměť nelze upravit. Obnovte seznam her na konzoli a znovu ji připojte.",
        "Zkontrolujte formát a názvy. Pro export zvolte nový název souboru.",
        "Přeskočeno", "Tomuto seznamu neodpovídá žádná dřívější záloha.", "Máte neuložené změny.",
        "Zahodit změny", "Hotovo",
        "JSON obsahuje pouze název kolekce a otisky cest k hrám. Hry se přiřazují podle relativní cesty.",
        "Přidat jako novou kolekci",
        "Vyberte systém a upravte názvy nebo je importujte ze souboru gamelist.xml. Mění se pouze stávající položky původní mezipaměti cache7, kterou aplikace zálohuje na PC. Obnovením seznamu na konzoli se názvy mohou vrátit do původního stavu. Historii hraní lze exportovat do CSV nebo HTML a kolekce sdílet ve formátu JSON."),
}

TEXT = {code: dict(zip(_KEYS, row, strict=True)) for code, row in _ROWS.items()}
HELP = {code: row["help"] for code, row in TEXT.items()}

_RESET = dict(zip(_ROWS, ("이름 되돌리기", "Reset name", "还原名称", "名前を戻す", "Restablecer nombre",
                          "Вернуть название", "Restaurar nome", "Đặt lại tên", "คืนชื่อเดิม", "استعادة الاسم",
                          "Rétablir le nom", "Name zurücksetzen", "Obnovit název"), strict=True))


def list_text(lang, key):
    if key == "reset_name":
        return _RESET.get(lang, _RESET["en"])
    return TEXT.get(lang, TEXT["en"])[key]

# The note editor and stock launcher editor store different names.
_NAME_STEPS = {
    "ko": "‘{notes}’에서 바꾼 이름은 이 PC에만 표시됩니다. 게임기에서 보이는 이름을 바꾸려면 ‘{route}’에서 기종과 게임을 고르세요. 이름을 수정하고 ‘{review}’을 누른 다음 ‘{apply}’을 선택하세요.",
    "en": "A name set in {notes} appears only on this PC. To change a title on the handheld, open {route} and choose the system and game. Edit the title, select {review}, then {apply}.",
    "zh": "在“{notes}”中设置的名称只在这台电脑上显示。要更改掌机上的名称，请打开“{route}”，选择平台和游戏。编辑名称后，点击“{review}”，再点击“{apply}”。",
    "ja": "「{notes}」で設定した名前はこの PC にだけ表示されます。本体の表示名は「{route}」で機種とゲームを選んで編集します。「{review}」を押し、「{apply}」を選びます。",
    "es": "El nombre que pongas en «{notes}» solo se verá en este PC. Para cambiarlo en la consola, abre «{route}» y elige la plataforma y el juego. Edita el título y pulsa «{review}» y luego «{apply}».",
    "ru": "Название из раздела «{notes}» видно только на этом ПК. Чтобы изменить его на консоли, откройте «{route}» и выберите платформу и игру. Измените название, нажмите «{review}», затем «{apply}».",
    "pt": "O nome definido em “{notes}” só aparece neste PC. Para alterá-lo no console, abra “{route}” e escolha a plataforma e o jogo. Edite o nome e clique em “{review}” e depois em “{apply}”.",
    "vi": "Tên đặt trong “{notes}” chỉ hiển thị trên PC này. Để đổi tên trên máy chơi game, mở “{route}” rồi chọn hệ máy và trò chơi. Sửa tên, bấm “{review}” rồi chọn “{apply}”.",
    "th": "ชื่อที่เปลี่ยนใน “{notes}” จะแสดงบนพีซีเครื่องนี้เท่านั้น หากต้องการเปลี่ยนชื่อบนเครื่องเกม ให้เปิด “{route}” แล้วเลือกระบบและเกม แก้ไขชื่อ กด “{review}” แล้วเลือก “{apply}”",
    "ar": "يظهر الاسم الذي تختاره في «{notes}» على هذا الكمبيوتر فقط. لتغييره على جهاز الألعاب، افتح «{route}» واختر المنصة واللعبة. عدّل الاسم، ثم اضغط على «{review}» وبعدها «{apply}».",
    "fr": "Le nom défini dans « {notes} » ne s’affiche que sur ce PC. Pour le modifier sur la console, ouvrez « {route} » et choisissez la plateforme et le jeu. Modifiez le nom et cliquez sur « {review} », puis sur « {apply} ».",
    "de": "Der Name aus „{notes}“ erscheint nur auf diesem PC. Für die Anzeige auf dem Handheld öffne „{route}“ und wähle System und Spiel. Ändere den Namen und klicke auf „{review}“, dann auf „{apply}“.",
    "cs": "Název z části „{notes}“ uvidíte jen na tomto PC. Pro změnu názvu na konzoli otevřete „{route}“ a vyberte systém a hru. Upravte název, klikněte na „{review}“ a pak na „{apply}“.",
}


def name_help(lang, t, arrow):
    route = arrow.join((t("toolbox"), list_text(lang, "title"), list_text(lang, "names")))
    return _NAME_STEPS[lang].format(notes=t("notebook"), route=route,
                                    review=list_text(lang, "review"), apply=list_text(lang, "apply"))
