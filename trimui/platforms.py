"""Short, offline guides to the game systems behind the card's launcher groups."""

from .translations import PACKS
from .i18n import LANGUAGES


def _cps(generation: int):
    name = f"Capcom CPS-{generation}"
    return name, (
        f"캡콤의 CPS-{generation} 아케이드 기판용 게임을 실행합니다. 같은 시리즈라도 작품마다 기판이 다를 수 있습니다.",
        f"For arcade games made for Capcom’s CPS-{generation} board. Different games in the same series can use different boards.",
        f"用于运行卡普空 CPS-{generation} 街机基板的游戏。同一系列的不同作品可能使用不同的基板。",
        f"カプコンのアーケード基板 CPS-{generation} 向けのゲームを動かします。同じシリーズでも作品によって基板が異なります。",
        f"Para juegos de la placa recreativa CPS-{generation} de Capcom. Los títulos de una misma saga pueden usar placas distintas.",
    )


def _atari(model: str):
    name = f"Atari {model}"
    return name, (
        f"아타리 {model} 가정용 게임기의 카트리지 게임을 실행합니다.",
        f"For cartridge games released for the Atari {model} home console.",
        f"用于运行雅达利 {model} 家用机的卡带游戏。",
        f"家庭用ゲーム機 Atari {model} のカートリッジ版ゲームを動かします。",
        f"Para juegos en cartucho de la consola doméstica Atari {model}.",
    )


# Each entry pairs a display name with guidance in the same order as LANGUAGES.
# Names can be shared across locales or vary by market.
_GUIDES = {
    "ARCADE": (
        ("아케이드", "Arcade", "街机", "アーケード", "Recreativas"),
        (
            "여러 기종의 오락실 게임을 모아 둔 분류입니다. 실행하려면 에뮬레이터에 맞는 롬 세트가 필요합니다.",
            "Arcade games from a variety of machines. Each game needs a ROM set that matches the emulator.",
            "这里收录了多种街机的游戏。运行时需要与模拟器匹配的 ROM 集。",
            "さまざまなアーケードゲームをまとめた分類です。エミュレーターに対応する ROM セットが必要です。",
            "Reúne juegos de distintas máquinas recreativas. Cada juego necesita un conjunto de ROM compatible con el emulador.",
        ),
    ),
    "ATARI2600": _atari("2600"),
    "ATARI7800": _atari("7800"),
    "CPS1": _cps(1),
    "CPS2": _cps(2),
    "CPS3": _cps(3),
    "FBNEO": ("FinalBurn Neo", (
        "FinalBurn Neo로 구동하는 아케이드 게임입니다. 이 에뮬레이터의 버전에 맞는 롬 세트를 사용하세요.",
        "For arcade games emulated by FinalBurn Neo. Use a ROM set that matches your version of FinalBurn Neo.",
        "用于运行 FinalBurn Neo 支持的街机游戏。请使用与当前模拟器版本匹配的 ROM 集。",
        "FinalBurn Neo で遊べるアーケードゲーム用です。お使いのバージョンに合った ROM セットを選んでください。",
        "Para juegos de recreativa compatibles con FinalBurn Neo. Usa un conjunto de ROM adecuado para tu versión del emulador.",
    )),
    "MAME": ("MAME", (
        "MAME는 다양한 오락실 기판을 재현합니다. 일부 게임은 원본 게임의 롬 세트나 별도의 BIOS 파일도 필요합니다.",
        "MAME emulates many types of arcade hardware. Some games also need a parent ROM set or separate BIOS files.",
        "MAME 能模拟多种街机硬件。部分游戏还需要母版 ROM 集或单独的 BIOS 文件。",
        "さまざまなアーケード基板を再現します。ゲームによっては親 ROM セットや別途 BIOS ファイルが必要です。",
        "MAME emula muchas placas recreativas. Algunos juegos también necesitan el conjunto de ROM del juego original o archivos de BIOS.",
    )),
    "MAME2003PLUS": ("MAME 2003-Plus", (
        "MAME 2003-Plus용 아케이드 게임입니다. 다른 버전의 MAME에서 쓰던 롬 세트는 호환되지 않을 수 있습니다.",
        "For arcade games with MAME 2003-Plus ROM sets. Sets for other MAME versions may be incompatible.",
        "用于运行 MAME 2003-Plus 对应的街机游戏。其他 MAME 版本的 ROM 集可能不兼容。",
        "MAME 2003-Plus 向けのアーケードゲーム用です。ほかの MAME 向けの ROM セットは使えないことがあります。",
        "Para juegos de recreativa de MAME 2003-Plus. Los conjuntos de ROM de otras versiones de MAME pueden ser incompatibles.",
    )),
    "NEOGEO": ("Neo Geo", (
        "SNK의 네오지오 아케이드 게임을 실행합니다. 게임에 따라 네오지오 BIOS 파일이 필요할 수 있습니다.",
        "For SNK Neo Geo arcade games. Some games also need the Neo Geo BIOS.",
        "用于运行 SNK 的 Neo Geo 街机游戏。部分游戏还需要 Neo Geo BIOS。",
        "SNK のネオジオ用アーケードゲームを動かします。ネオジオの BIOS が必要な場合があります。",
        "Para juegos de la recreativa Neo Geo de SNK. Algunos juegos también requieren la BIOS de Neo Geo.",
    )),
    "PGM": ("IGS PGM", (
        "IGS의 PGM 아케이드 기판용 게임을 실행합니다. 게임에 따라 PGM BIOS 파일이 필요할 수 있습니다.",
        "For arcade games made for the IGS PGM board. Some games also need the PGM BIOS.",
        "用于运行 IGS 的 PGM 街机基板游戏。部分游戏还需要 PGM BIOS。",
        "IGS のアーケード基板 PGM 向けのゲームを動かします。PGM の BIOS が必要な場合があります。",
        "Para juegos de la placa recreativa PGM de IGS. Algunos juegos también requieren la BIOS de PGM.",
    )),
    "FC": (
        ("패미컴 / NES", "Famicom / NES", "红白机 / NES", "ファミコン / NES", "NES / Famicom"),
        (
            "닌텐도의 8비트 가정용 게임기 패미컴용 게임입니다. 북미와 유럽에서는 NES라는 이름으로 출시됐습니다.",
            "For Nintendo’s 8-bit Famicom, sold as the Nintendo Entertainment System (NES) in North America and Europe.",
            "用于运行任天堂 8 位家用机 Famicom（红白机）的游戏。这款主机在欧美称为 NES。",
            "任天堂の家庭用ゲーム機「ファミリーコンピュータ」向けです。北米や欧州では NES の名前で発売されました。",
            "Para juegos de la consola de 8 bits de Nintendo, conocida como Famicom en Japón y NES en América del Norte y Europa.",
        ),
    ),
    "SFC": (
        ("슈퍼 패미컴 / SNES", "Super Famicom / SNES", "超任 / SNES", "スーパーファミコン", "Super Nintendo"),
        (
            "닌텐도의 16비트 가정용 게임기 슈퍼 패미컴용 게임입니다. 북미와 유럽에서는 SNES로 알려져 있습니다.",
            "For Nintendo’s 16-bit Super Famicom, also known as the Super Nintendo Entertainment System (SNES).",
            "用于运行任天堂 16 位家用机 Super Famicom（超级任天堂）的游戏。这款主机在欧美称为 SNES。",
            "任天堂の16ビット家庭用ゲーム機「スーパーファミコン」向けです。北米や欧州では SNES と呼ばれます。",
            "Para juegos de la Super Nintendo (SNES), la consola de 16 bits de Nintendo que en Japón se llamó Super Famicom.",
        ),
    ),
    "GB": ("Game Boy", (
        "닌텐도의 초대 게임보이용 흑백 게임을 실행합니다. 게임보이 컬러 전용 게임은 GBC에서 찾아보세요.",
        "For the original monochrome Nintendo Game Boy. Look under GBC for Game Boy Color exclusives.",
        "用于运行任天堂初代 Game Boy 的黑白游戏。Game Boy Color 专用游戏请到 GBC 分类查找。",
        "任天堂の初代ゲームボーイ向けのモノクロゲーム用です。ゲームボーイカラー専用ソフトは GBC に分類されます。",
        "Para juegos de la Game Boy original de Nintendo, con pantalla monocroma. Busca los exclusivos de Game Boy Color en GBC.",
    )),
    "GBC": ("Game Boy Color", (
        "닌텐도 게임보이 컬러용 게임을 실행합니다. 게임보이 어드밴스 게임은 GBA에서 찾아보세요.",
        "For Nintendo Game Boy Color games. Look under GBA for Game Boy Advance titles.",
        "用于运行任天堂 Game Boy Color 掌机游戏。Game Boy Advance 游戏请到 GBA 分类查找。",
        "任天堂のゲームボーイカラー向けです。ゲームボーイアドバンス用ソフトは GBA から探せます。",
        "Para juegos de la Game Boy Color de Nintendo. Busca los títulos de Game Boy Advance en GBA.",
    )),
    "GBA": ("Game Boy Advance", (
        "닌텐도 게임보이 어드밴스와 어드밴스 SP에서 즐기던 GBA 카트리지 게임을 실행합니다.",
        "For Nintendo Game Boy Advance cartridges, also playable on the Game Boy Advance SP.",
        "用于运行任天堂 Game Boy Advance 和 Game Boy Advance SP 共用的 GBA 卡带游戏。",
        "任天堂のゲームボーイアドバンスとゲームボーイアドバンス SP で遊べる GBA ソフト向けです。",
        "Para juegos en cartucho de Game Boy Advance, también compatibles con la Game Boy Advance SP de Nintendo.",
    )),
    "N64": ("Nintendo 64", (
        "가정용 게임기 닌텐도 64용 카트리지 게임을 실행합니다.",
        "For cartridge games released for the Nintendo 64 home console.",
        "用于运行 Nintendo 64 家用机的卡带游戏。",
        "任天堂の家庭用ゲーム機 NINTENDO 64 のカートリッジ版ゲームを動かします。",
        "Para juegos en cartucho de la consola doméstica Nintendo 64.",
    )),
    "NDS": ("Nintendo DS", (
        "두 화면을 사용하는 닌텐도 DS용 게임입니다. 터치 조작이 필요한 게임은 에뮬레이터의 입력 설정을 확인하세요.",
        "For dual-screen Nintendo DS games. Check the emulator’s input settings for games that use the touchscreen.",
        "用于运行任天堂 DS 双屏掌机游戏。需要触屏操作时，请查看模拟器的按键设置。",
        "2画面の携帯ゲーム機ニンテンドー DS 向けです。タッチ操作が必要な場合はエミュレーターの入力設定を確認してください。",
        "Para juegos de Nintendo DS, la portátil de dos pantallas. Si el juego usa la pantalla táctil, revisa los controles del emulador.",
    )),
    "MD": (
        ("메가 드라이브", "Mega Drive / Genesis", "世嘉 MD", "メガドライブ", "Mega Drive / Genesis"),
        (
            "세가의 16비트 가정용 게임기 메가 드라이브용 게임입니다. 북미에서는 제네시스라는 이름으로 출시됐습니다.",
            "For Sega’s 16-bit Mega Drive home console, sold in North America as the Genesis.",
            "用于运行世嘉 16 位家用机 Mega Drive 的游戏。这款主机在北美称为 Genesis。",
            "セガの16ビット家庭用ゲーム機「メガドライブ」向けです。北米では Genesis の名前で発売されました。",
            "Para juegos de Mega Drive, la consola de 16 bits de Sega conocida en América del Norte como Genesis.",
        ),
    ),
    "MS": ("Master System", (
        "세가의 8비트 가정용 게임기 마스터 시스템용 게임을 실행합니다.",
        "For games released for the Master System, Sega’s 8-bit home console.",
        "用于运行世嘉 8 位家用机 Master System 的游戏。",
        "セガの8ビット家庭用ゲーム機「マスターシステム」向けです。",
        "Para juegos de Master System, la consola doméstica de 8 bits de Sega.",
    )),
    "GG": ("Game Gear", (
        "세가의 휴대용 게임기인 게임기어에서 즐기던 카트리지 게임을 실행합니다.",
        "For cartridge games made for Game Gear, Sega’s handheld with a color screen.",
        "用于运行世嘉彩屏掌机 Game Gear 的卡带游戏。",
        "セガのカラー携帯ゲーム機「ゲームギア」のカートリッジ版ゲームを動かします。",
        "Para juegos en cartucho de Game Gear, la portátil de Sega con pantalla en color.",
    )),
    "SS": ("Sega Saturn", (
        "세가 새턴용 CD 게임을 실행합니다. CUE 파일을 쓰는 경우 함께 제공된 트랙 파일도 필요합니다.",
        "For Sega Saturn CD games. If a game uses a CUE file, keep the track files it references alongside it.",
        "用于运行世嘉土星（Sega Saturn）的光盘游戏。使用 CUE 文件时，请一并保留它引用的轨道文件。",
        "セガサターン用の CD ゲームを動かします。CUE ファイルを使う場合は、参照先のトラックファイルも必要です。",
        "Para juegos en CD de Sega Saturn. Si el juego usa un archivo CUE, conserva también los archivos de las pistas que indica.",
    )),
    "DC": ("Dreamcast", (
        "세가의 가정용 게임기 드림캐스트용 디스크 게임입니다. GDI 파일을 쓰는 경우 함께 제공된 트랙 파일도 필요합니다.",
        "For Sega Dreamcast disc games. If a game uses a GDI file, keep the track files it references alongside it.",
        "用于运行世嘉 Dreamcast 的光盘游戏。使用 GDI 文件时，请一并保留它引用的轨道文件。",
        "セガのドリームキャスト用ディスクゲームを動かします。GDI ファイルを使う場合は参照先のトラックファイルも必要です。",
        "Para juegos en disco de Dreamcast de Sega. Si el juego usa un archivo GDI, conserva también los archivos de las pistas que indica.",
    )),
    "NGP": ("Neo Geo Pocket", (
        "SNK의 휴대용 게임기 네오지오 포켓과 네오지오 포켓 컬러용 게임입니다. 오락실용 네오지오 게임은 NEOGEO에서 찾아보세요.",
        "For SNK’s Neo Geo Pocket and Neo Geo Pocket Color handhelds. Look under NEOGEO for arcade games.",
        "用于运行 SNK 的 Neo Geo Pocket 和 Neo Geo Pocket Color 掌机游戏。街机版游戏请到 NEOGEO 分类查找。",
        "SNK の携帯ゲーム機ネオジオポケットとネオジオポケットカラー向けです。アーケード版は NEOGEO から探せます。",
        "Para juegos de las portátiles Neo Geo Pocket y Neo Geo Pocket Color de SNK. Busca los juegos de recreativa en NEOGEO.",
    )),
    "PCE": ("PC Engine", (
        "NEC의 가정용 게임기 PC 엔진용 게임입니다. 북미에서는 터보그래픽스-16이라는 이름으로 출시됐습니다.",
        "For NEC’s PC Engine home console, sold in North America as the TurboGrafx-16.",
        "用于运行 NEC 家用机 PC Engine 的游戏。这款主机在北美称为 TurboGrafx-16。",
        "NEC の家庭用ゲーム機 PC エンジン向けです。北米では TurboGrafx-16 の名前で発売されました。",
        "Para juegos de PC Engine, la consola doméstica de NEC conocida en América del Norte como TurboGrafx-16.",
    )),
    "PS": ("PlayStation", (
        "소니의 초대 플레이스테이션(PS1)용 디스크 게임입니다. CUE 파일을 쓰는 경우 함께 제공된 트랙 파일도 필요합니다.",
        "For disc games on Sony’s original PlayStation (PS1). If a game uses a CUE file, keep the track files it references.",
        "用于运行索尼初代 PlayStation（PS1）的光盘游戏。使用 CUE 文件时，请一并保留它引用的轨道文件。",
        "ソニーの初代プレイステーション（PS1）用ディスクゲームを動かします。CUE ファイルを使う場合は参照先のトラックファイルも必要です。",
        "Para juegos en disco de la primera PlayStation (PS1) de Sony. Si el juego usa un archivo CUE, conserva también las pistas que indica.",
    )),
    "PSP": ("PlayStation Portable", (
        "소니의 휴대용 게임기 플레이스테이션 포터블(PSP)용 게임입니다. 초대 플레이스테이션 게임은 PS에서 찾아보세요.",
        "For Sony’s PlayStation Portable (PSP) handheld. Look under PS for original PlayStation games.",
        "用于运行索尼 PlayStation Portable（PSP）掌机游戏。初代 PlayStation 游戏请到 PS 分类查找。",
        "ソニーの携帯ゲーム機プレイステーション・ポータブル（PSP）向けです。初代プレイステーション用ソフトは PS から探せます。",
        "Para juegos de PlayStation Portable (PSP), la portátil de Sony. Busca los juegos de la primera PlayStation en PS.",
    )),
    "WS": ("WonderSwan", (
        "반다이의 휴대용 게임기 원더스완과 원더스완 컬러용 게임을 실행합니다.",
        "For Bandai’s WonderSwan and WonderSwan Color handheld games.",
        "用于运行万代 WonderSwan 和 WonderSwan Color 掌机游戏。",
        "バンダイの携帯ゲーム機ワンダースワンとワンダースワンカラー向けです。",
        "Para juegos de las portátiles WonderSwan y WonderSwan Color de Bandai.",
    )),
    "BEST": (
        ("게임 모음", "Collections", "游戏合集", "ゲーム集", "Colecciones"),
        (
            "카드의 Best 폴더에 모아 둔 게임입니다. 여러 기종이 섞여 있을 수 있으며 게임마다 사용하는 에뮬레이터가 다를 수 있습니다.",
            "Collections from the card’s Best folder. Games here may come from different systems and use different emulators.",
            "这里是存储卡 Best 文件夹中的游戏合集。游戏可能来自不同平台，使用的模拟器也可能不同。",
            "カードの Best フォルダーにあるゲーム集です。複数の機種のゲームが含まれ、使うエミュレーターも作品によって異なります。",
            "Colecciones de la carpeta Best de la tarjeta. Los juegos pueden ser de distintas plataformas y usar diferentes emuladores.",
        ),
    ),
}

_OTHER = (
    ("기타 기종", "Other system", "其他平台", "その他の機種", "Otra plataforma"),
    (
        "이 분류의 기종을 확인할 수 없습니다. 게임을 추가하기 전에 카드의 에뮬레이터 설정을 확인하세요.",
        "The system for this group is unknown. Check the card’s emulator settings before adding games.",
        "无法识别这个分类对应的平台。添加游戏前，请先查看存储卡上的模拟器设置。",
        "この分類の機種を特定できません。ゲームを追加する前にカードのエミュレーター設定を確認してください。",
        "No se ha podido identificar la plataforma. Revisa los ajustes del emulador en la tarjeta antes de añadir juegos.",
    ),
)

_ALIASES = {
    "NES": "FC", "FAMICOM": "FC", "SNES": "SFC", "SUPERFAMICOM": "SFC",
    "GAMEBOY": "GB", "GAMEBOYCOLOR": "GBC", "GAMEBOYADVANCE": "GBA",
    "NINTENDO64": "N64", "NINTENDODS": "NDS", "DRASTIC": "NDS",
    "GENESIS": "MD", "MEGADRIVE": "MD", "SMS": "MS", "MASTERSYSTEM": "MS",
    "GAMEGEAR": "GG", "SATURN": "SS", "SEGASATURN": "SS", "DREAMCAST": "DC",
    "NGPC": "NGP", "NEOGEOPOCKET": "NGP", "TG16": "PCE", "PCENGINE": "PCE",
    "PS1": "PS", "PSX": "PS", "PLAYSTATION": "PS", "PPSSPP": "PSP",
    "WSC": "WS", "WONDERSWAN": "WS", "FINALBURNNEO": "FBNEO", "MAME2003+": "MAME2003PLUS",
    "A2600": "ATARI2600", "A7800": "ATARI7800",
}


def _code(code: str) -> str:
    key = code.strip().upper().replace("-", "").replace("_", "").replace(" ", "")
    return _ALIASES.get(key, key)


def known(code: str) -> bool:
    return _code(code) in _GUIDES


def describe(code: str, lang: str) -> tuple[str, str]:
    """Get the name and description for a launcher group, never a per-game core claim."""
    if lang in PACKS:
        name, text = PACKS[lang]["platforms"].get(_code(code), PACKS[lang]["platforms"]["OTHER"])
        return name, text
    index = tuple(LANGUAGES).index(lang if lang in LANGUAGES else "en")
    name, notes = _GUIDES.get(_code(code), _OTHER)
    return (name if isinstance(name, str) else name[index]), notes[index]
