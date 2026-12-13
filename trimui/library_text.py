"""PC library, review and cleanup. Columns match the language selector."""
from .i18n import LANGUAGES, translator

_ROWS = """
pc_library|PC 라이브러리|PC library|电脑游戏库|PCライブラリ|Biblioteca del PC|Игры на ПК|Biblioteca do PC|Thư viện PC|คลังเกมบนพีซี|مكتبة الكمبيوتر|Bibliothèque PC|PC-Bibliothek|Knihovna na PC
sync|동기화|Sync|同步|同期|Sincronizar|Синхронизация|Sincronizar|Đồng bộ|ซิงค์|مزامنة|Synchroniser|Abgleichen|Synchronizovat
batch|여러 게임 추가|Add multiple games|批量添加游戏|ゲームを一括追加|Añadir varios juegos|Добавить игры|Adicionar jogos|Thêm nhiều trò chơi|เพิ่มหลายเกม|إضافة عدة ألعاب|Ajouter des jeux|Spiele hinzufügen|Přidat více her
add_folder|폴더 추가|Add folder|添加文件夹|フォルダーを追加|Añadir carpeta|Добавить папку|Adicionar pasta|Thêm thư mục|เพิ่มโฟลเดอร์|إضافة مجلد|Ajouter un dossier|Ordner hinzufügen|Přidat složku
sources|PC 파일 및 폴더|PC files and folders|电脑文件和文件夹|PCのファイルとフォルダー|Archivos y carpetas del PC|Файлы и папки на ПК|Arquivos e pastas do PC|Tệp và thư mục trên PC|ไฟล์และโฟลเดอร์ในพีซี|ملفات ومجلدات الكمبيوتر|Fichiers et dossiers du PC|Dateien und Ordner auf dem PC|Soubory a složky na PC
unlink|목록에서만 제외|Remove from list only|仅从列表移除|リストからのみ削除|Quitar solo de la lista|Убрать из списка|Remover só da lista|Chỉ bỏ khỏi danh sách|นำออกจากรายการเท่านั้น|إزالة من القائمة فقط|Retirer de la liste uniquement|Nur aus Liste entfernen|Odebrat jen ze seznamu
source_help|게임 파일이나 폴더를 끌어 놓으세요. 원본은 이동하지 않습니다.|Drop files or folders here. The originals stay in place.|拖入文件或文件夹，原文件保留在原处。|ファイルやフォルダーをドロップします。元のファイルは移動しません。|Arrastra archivos o carpetas aquí. Los originales no se mueven.|Перетащите файлы или папки сюда. Оригиналы останутся на месте.|Arraste arquivos ou pastas aqui. Os originais ficam no lugar.|Thả tệp hoặc thư mục vào đây. Tệp gốc sẽ không bị di chuyển.|ลากไฟล์หรือโฟลเดอร์มาวางที่นี่ ไฟล์ต้นฉบับจะอยู่ที่เดิม|أفلت ملفات أو مجلدات هنا. ستبقى النسخ الأصلية في مكانها.|Déposez des fichiers ou dossiers ici. Les originaux restent en place.|Dateien oder Ordner hier ablegen. Die Originale bleiben am Speicherort.|Přetáhněte sem soubory nebo složky. Originály zůstanou na místě.
audit|백업 검사|Verify backups|验证备份|バックアップを検証|Verificar copias|Проверить копии|Verificar backups|Kiểm tra bản sao lưu|ตรวจสอบข้อมูลสำรอง|فحص النسخ الاحتياطية|Vérifier les sauvegardes|Backups prüfen|Ověřit zálohy
stamp|마지막 검사|Last check|上次检查|前回の検証|Última revisión|Последняя проверка|Última verificação|Lần kiểm tra cuối|ตรวจสอบล่าสุด|آخر فحص|Dernier contrôle|Letzte Prüfung|Poslední kontrola
verified|검증 완료|Verified|已验证|検証済み|Verificada|Проверено|Verificado|Đã xác minh|ตรวจสอบแล้ว|تم التحقق|Vérifiée|Geprüft|Ověřeno
broken|백업 손상|Damaged backup|备份损坏|バックアップが破損|Copia dañada|Копия повреждена|Backup corrompido|Bản sao lưu bị hỏng|ข้อมูลสำรองเสียหาย|نسخة تالفة|Sauvegarde endommagée|Backup beschädigt|Poškozená záloha
missing|파일 누락|Missing file|文件缺失|ファイルなし|Falta un archivo|Нет файла|Arquivo ausente|Thiếu tệp|ไม่พบไฟล์|ملف مفقود|Fichier manquant|Datei fehlt|Soubor chybí
unreadable|읽기 실패|Cannot read|无法读取|読み取り不可|No se puede leer|Ошибка чтения|Falha de leitura|Không đọc được|อ่านไม่ได้|تعذرت القراءة|Lecture impossible|Nicht lesbar|Nelze přečíst
state|상태|Status|状态|状態|Estado|Статус|Status|Trạng thái|สถานะ|الحالة|État|Status|Stav
direction|작업|Action|操作|操作|Acción|Действие|Ação|Thao tác|การดำเนินการ|الإجراء|Action|Aktion|Akce
skip|건너뛰기|Skip|跳过|スキップ|Omitir|Пропустить|Pular|Bỏ qua|ข้าม|تخطّ|Ignorer|Überspringen|Přeskočit
pc|PC에만 있음|PC only|仅电脑|PCのみ|Solo en el PC|Только на ПК|Só no PC|Chỉ trên PC|เฉพาะบนพีซี|على الكمبيوتر فقط|Sur PC uniquement|Nur auf PC|Jen na PC
card|게임기에만 있음|Device only|仅掌机|本体のみ|Solo en consola|Только на консоли|Só no aparelho|Chỉ trên máy chơi game|เฉพาะบนเครื่องเกม|على الجهاز فقط|Sur console uniquement|Nur auf Gerät|Jen na zařízení
linked|기기에도 있음|Also on device|掌机上也有|本体にもあり|También en la consola|Есть на консоли|Também no aparelho|Cũng có trên máy|มีในเครื่องเกมด้วย|موجود على الجهاز أيضًا|Aussi sur la console|Auch auf Gerät|Také na zařízení
equal|일치|Identical|一致|一致|Idénticos|Совпадает|Idênticos|Giống nhau|ตรงกัน|متطابق|Identique|Identisch|Shodné
different|세이브 다름|Saves differ|存档不同|セーブに差分あり|Partidas distintas|Сохранения отличаются|Saves diferentes|Dữ liệu lưu khác nhau|เซฟต่างกัน|ملفات حفظ مختلفة|Sauvegardes différentes|Spielstände weichen ab|Uložené pozice se liší
files_changed|파일 차이|Files differ|文件不同|ファイルに差分あり|Archivos distintos|Файлы отличаются|Arquivos diferentes|Tệp khác nhau|ไฟล์ต่างกัน|ملفات مختلفة|Fichiers différents|Dateien weichen ab|Soubory se liší
conflict|경로 충돌|Path conflict|路径冲突|パスの競合|Conflicto de ruta|Конфликт путей|Conflito de caminho|Trùng đường dẫn|เส้นทางซ้ำ|تعارض المسار|Conflit de chemin|Pfadkonflikt|Konflikt cest
review|확인 필요|Review|需要确认|要確認|Revisar|Нужна проверка|Revisar|Cần xem lại|ต้องตรวจสอบ|مراجعة|À vérifier|Prüfen|Zkontrolovat
blocked|복사 불가|Blocked|无法复制|コピー不可|Bloqueado|Копирование запрещено|Bloqueado|Không thể chép|คัดลอกไม่ได้|تعذر النسخ|Copie impossible|Gesperrt|Nelze zkopírovat
choose_system|기종 선택|Select system|选择平台|機種を選択|Elegir plataforma|Выбрать систему|Escolher sistema|Chọn hệ máy|เลือกระบบ|اختر النظام|Choisir la plateforme|System wählen|Vybrat systém
select_safe|추천 항목 선택|Select suggested|选择推荐项|おすすめを選択|Elegir sugeridos|Выбрать предложенные|Selecionar sugestões|Chọn mục đề xuất|เลือกรายการแนะนำ|اختيار المقترحات|Sélection suggérée|Vorschläge wählen|Vybrat doporučené
clear_all|선택 해제|Clear selection|取消全选|選択解除|Desmarcar todo|Снять выделение|Limpar seleção|Bỏ chọn|ยกเลิกการเลือก|إلغاء التحديد|Désélectionner|Auswahl aufheben|Zrušit výběr
confirm_jobs|변경 내용 확인|Review changes|确认更改|変更を確認|Revisar cambios|Проверить изменения|Revisar alterações|Xem thay đổi|ตรวจสอบการเปลี่ยนแปลง|مراجعة التغييرات|Vérifier les changements|Änderungen prüfen|Zkontrolovat změny
proceed|선택한 작업 실행|Apply selection|执行所选操作|選択した操作を実行|Aplicar selección|Выполнить выбранное|Aplicar seleção|Thực hiện mục đã chọn|ดำเนินการตามที่เลือก|تنفيذ المحدد|Appliquer la sélection|Auswahl ausführen|Použít výběr
retry_failed|실패한 항목 재시도|Retry failed items|重试失败项|失敗した項目を再試行|Reintentar fallos|Повторить неудачные|Tentar falhas novamente|Thử lại mục lỗi|ลองรายการที่ล้มเหลวอีกครั้ง|إعادة محاولة العناصر الفاشلة|Réessayer les échecs|Fehler erneut versuchen|Opakovat neúspěšné
sync_tip|게임을 선택하고 전송 방향을 확인하세요. 게임은 삭제하지 않습니다.|Choose games and check the direction. No games will be deleted.|选择游戏并确认传输方向。不会删除游戏。|ゲームと転送方向を選びます。ゲームは削除されません。|Elige los juegos y la dirección. No se borrarán juegos.|Выберите игры и направление. Игры не будут удалены.|Escolha os jogos e a direção. Nenhum jogo será excluído.|Chọn trò chơi và hướng sao chép. Trò chơi sẽ không bị xóa.|เลือกเกมและตรวจสอบทิศทางการโอน เกมจะไม่ถูกลบ|اختر الألعاب وراجع اتجاه النقل. لن تُحذف أي لعبة.|Choisissez les jeux et le sens du transfert. Aucun jeu ne sera supprimé.|Spiele und Richtung auswählen. Es werden keine Spiele gelöscht.|Vyberte hry a směr přenosu. Žádná hra se nesmaže.
suggest|정리 추천|Suggest games|推荐清理|整理候補|Sugerir juegos|Подобрать игры|Sugerir jogos|Gợi ý trò chơi|แนะนำเกม|اقتراح ألعاب|Suggérer des jeux|Spiele vorschlagen|Doporučit hry
finished_first|클리어 우선|Finished first|优先已通关|クリア済み優先|Terminados primero|Сначала пройденные|Concluídos primeiro|Ưu tiên đã hoàn thành|เกมที่จบแล้วก่อน|المكتملة أولًا|Jeux terminés en premier|Durchgespielte zuerst|Nejdříve dohrané
older|최근 30일 내 플레이한 게임과 날짜를 알 수 없는 게임은 추천에서 제외합니다.|Suggestions skip games played in the last 30 days and games with no known play date.|不推荐最近30天玩过或游玩日期未知的游戏。|過去30日以内に遊んだゲームと日付不明のゲームは候補から除きます。|Se omiten los juegos de los últimos 30 días y los que no tienen fecha.|Не предлагаем игры без даты запуска и сыгранные за последние 30 дней.|As sugestões excluem jogos sem data ou jogados nos últimos 30 dias.|Bỏ qua trò chơi trong 30 ngày qua hoặc không rõ ngày chơi.|ข้ามเกมที่เล่นในช่วง 30 วันที่ผ่านมาและเกมที่ไม่ทราบวันที่เล่น|تُستبعد الألعاب التي لُعبت خلال آخر 30 يومًا أو بلا تاريخ معروف.|Les jeux lancés depuis moins de 30 jours ou sans date sont exclus.|Ohne Spieldatum oder in den letzten 30 Tagen gespielt? Diese Spiele werden ausgelassen.|Hry hrané v posledních 30 dnech nebo bez známého data se nenabízejí.
inspect_hint|게임의 정식 명칭과 기종을 찾고 BIOS 파일을 확인합니다.|Identify games and check BIOS files.|识别游戏并检查 BIOS 文件。|ゲームを識別し、BIOS を確認します。|Identifica juegos y comprueba la BIOS.|Определите игру и проверьте BIOS.|Identifique jogos e verifique a BIOS.|Nhận diện trò chơi và kiểm tra BIOS.|ระบุเกมและตรวจสอบ BIOS|تعرّف على الألعاب وافحص ملفات BIOS.|Identifiez les jeux et vérifiez le BIOS.|Spiele erkennen und BIOS prüfen.|Rozpoznání her a kontrola BIOSu.
"""
TEXT = {}
for line in _ROWS.strip().splitlines():
    key, *words = line.split("|")
    if len(words) != len(LANGUAGES):
        raise ValueError(key)
    TEXT[key] = tuple(words)


def language(lang):
    col = list(LANGUAGES).index(lang)
    common = translator(lang)

    def translate(key, **kwargs):
        if key in TEXT:
            return TEXT[key][col].format(**kwargs)
        return common(key, **kwargs)
    return translate
