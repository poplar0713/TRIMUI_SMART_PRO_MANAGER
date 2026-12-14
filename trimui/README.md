# TRIMUI Smart Pro Manager 개발자 가이드

일반 사용자용 다운로드와 언어별 사용법은 [저장소 첫 화면](../README.md)에 있습니다. 이 문서는 Windows x64에서 앱을 개발하고 테스트한 뒤 단일 EXE로 배포하는 과정을 다룹니다. Apple Silicon Mac용 앱과 DMG는 [macOS 앱 배포](#macos-apple-silicon-앱-배포)를 참고하세요.

## 개발 환경과 실행

64비트 Python 3.12를 설치하고 **저장소 최상위 폴더**에서 PowerShell을 엽니다. 아래 명령은 가상 환경의 Python을 직접 호출하므로 별도의 활성화 단계가 필요 없습니다.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe main.py
```

앱을 시작하면 연결된 드라이브를 읽고 이후 3초마다 연결 상태를 확인합니다. 같은 카드의 파일을 외부에서 변경했다면 F5로 목록을 다시 읽습니다. 기기 없이도 PC 라이브러리를 관리하고 백업 검사와 두 사용 가이드를 열 수 있습니다.

## 코드 구조

| 파일 | 변경할 때 살펴볼 곳 |
| --- | --- |
| [main.py](../main.py) | Qt 초기화, 글꼴, 앱 이름, 배포 파일의 내장 가이드 검사 |
| [window.py](window.py) | 드라이브 자동 검색과 수동 선택, 검색·정렬, 전송 호출, 완료 후 목록 갱신 |
| [library.py](library.py) | 카드 구조 판별, 기종별 확장자, 게임과 관련 파일의 연결 규칙 |
| [emulators.py](emulators.py) · [emulator_browser.py](emulator_browser.py) | 런처 설정 읽기, 에뮬레이터별·기종별 분류, 검색과 정보 창 |
| [platforms.py](platforms.py) · [machine_art.py](machine_art.py) | 기종별 다국어 설명과 별칭, 픽셀 아이콘 |
| [activity.py](activity.py) · [observations.py](observations.py) | 카드의 실행 이력과 설치된 게임 연결, PC에서 카드별 최소 실행 횟수 집계 |
| [dashboard.py](dashboard.py) | 플레이 기록 요약과 순위, 탭별 검색, 게임 상세 화면 연결 |
| [transfer.py](transfer.py) | 백업, 설치, 복원, 세이브 가져오기, 해시 검증과 실패 시 복구 |
| [pc_library.py](pc_library.py) · [exchange.py](exchange.py) · [sync_ops.py](sync_ops.py) | PC 게임과 백업 탐색, 무결성 검사, 여러 게임 추가와 동기화 미리보기 |
| [folders.py](folders.py) | 백업 위치와 PC 원본 설정, 드래그 앤 드롭, 폴더 경로 표시와 설정 저장 |
| [identify.py](identify.py) · [psp_metadata.py](psp_metadata.py) · [bios.py](bios.py) · [inspector.py](inspector.py) | 기종별 DAT 가져오기, PSP 디스크 정보 읽기, 게임 체크섬 대조, 코어별 BIOS 진단 |
| [game_lists.py](game_lists.py) · [list_files.py](list_files.py) | 표시명 편집, 순정 캐시 백업, 게임 목록과 컬렉션 가져오기 및 내보내기 |
| [cache_status.py](cache_status.py) · [cache_repair.py](cache_repair.py) · [cache_page.py](cache_page.py) | 설치·복원 후 등록 상태 검사, 누락된 게임 선택 및 순정 목록 복구 |
| [wifi_discovery.py](wifi_discovery.py) · [wifi_monitor.py](wifi_monitor.py) | mDNS 서비스 검색, SFTP 연결 후 기기 상태 읽기 |
| [rom_formats.py](rom_formats.py) · [zip_check.py](zip_check.py) | 파일 헤더와 ZIP 내부의 게임 형식, 크기, CRC 검사 |
| [check_text.py](check_text.py) · [images.py](images.py) | 검사 결과의 다국어 문구와 표지 이미지 읽기 |
| [jobs.py](jobs.py) · [grid.py](grid.py) | 백그라운드 작업, 진행률 신호, 화면에 보이는 표지의 로딩과 캐시 |
| [design.py](design.py) · [dialogs.py](dialogs.py) | 공통 스타일과 픽셀 아이콘, 파일 선택과 전송 확인 창 |
| [i18n.py](i18n.py) · [guide.py](guide.py) | 앱 번역, 게임기와 PC 앱 가이드의 목차·검색·주제 이동 |
| [reading.py](reading.py) · [tool_art.py](tool_art.py) | 가이드와 관리 도구의 글자 크기 조절, 도구별 픽셀 아이콘 |
| [translations.py](translations.py) · [locales/](locales/) | 언어별 JSON 파일을 읽어 화면 문구와 가이드에 병합 |
| [manual/](manual/) · [controls.py](controls.py) | 13개 언어의 사용 설명과 버튼을 눌러 보는 본체 그림 |
| [releases.py](releases.py) · [update_install.py](update_install.py) | 공개 릴리스 확인과 다운로드 검증, Windows 단일 EXE 교체 및 복구 |
| [updates.py](updates.py) · [update_text.py](update_text.py) | 시작 시 업데이트 확인, 설치 및 취소 화면, 13개 언어의 안내 문구 |

Qt의 `QSettings`에 화면 언어(`language`), PC 백업 경로(`vault`), 업데이트 자동 확인 여부(`updates/auto`)를 저장합니다. 앱 이름이나 조직 이름을 변경하면 기존 설정을 찾지 못할 수 있습니다.

## 앱 업데이트

Windows 배포판은 시작할 때 [최신 정식 릴리스](https://docs.github.com/en/rest/releases/releases#get-the-latest-release)를 백그라운드에서 확인합니다. 자동 확인을 꺼도 왼쪽 **업데이트 → 업데이트 확인**을 사용할 수 있습니다. 소스 실행 시에는 수동 조회만 가능하며 Python 실행 파일과 소스는 변경하지 않습니다.

1. `fetch_latest()`는 `poplar0713/trimui-smart-pro-manager`의 공개 릴리스 정보만 요청합니다. 릴리스 정보 요청은 다른 주소로의 리디렉션을 허용하지 않으므로, 저장소 이름을 바꾸면 그 전에 배포한 빌드는 업데이트 확인에 실패합니다. 2026년 12월 `TRIMUI_SMART_PRO_MANAGER`에서 지금 이름으로 바꾸었습니다. 앱의 버전은 [버전 파일](__init__.py)의 `__version__`에 숫자 세 부분으로 기록합니다. 태그에서 `v`를 제외한 세 숫자를 비교해 더 높은 버전만 제안합니다.
2. 사용자가 **업데이트 후 앱 재시작**을 선택하면 앱 폴더 아래에 임시 폴더를 만들고 해당 버전의 `TRIMUI-Manager.exe`를 받습니다. 로컬 고정 디스크의 쓰기 가능한 폴더가 필요합니다. 다운로드 중에는 취소가 가능하며, 게임 파일 전송과 설치는 동시에 진행되지 않습니다.
3. 파일 크기와 [GitHub 릴리스 자산의 SHA-256](https://docs.github.com/en/rest/releases/assets)을 대조합니다. 메타데이터와 파일은 같은 GitHub 저장소를 신뢰합니다. 이 검사는 별도 배포자 인증서에 의한 코드 서명을 제공하지 않습니다.
4. 기존 EXE를 같은 드라이브의 임시 폴더로 옮기고 검증한 파일을 원래 경로에 배치합니다. 새 프로세스에 [PyInstaller의 독립 재시작 설정](https://pyinstaller.org/en/stable/common-issues-and-pitfalls.html#using-sys-executable-to-spawn-subprocesses)과 일회성 식별자를 전달합니다. 새 버전이 창을 열고 시작을 확인하면 이전 앱을 종료하고 원본 파일의 잠금이 풀린 뒤 정리합니다.
5. 새 프로세스가 시작 확인 전에 종료되거나 90초 동안 응답하지 않으면 원래 파일로 복구를 시도합니다. 복구까지 실패하면 앱 폴더의 `.trimui-update-*` 아래 `previous.exe`를 보존합니다. 해당 폴더를 지우기 전에 원본이 필요한지 확인하세요.

## 게임기와 PC 앱 사용 가이드

사용 가이드와 관리 도구에서 **A− / A+** 또는 `Ctrl`과 `-`, `+` 키를 사용하면 글자 크기가 네 단계로 바뀝니다. 두 화면은 `QSettings`의 `reading/size` 값을 공유합니다. 관리 도구는 긴 단어가 들어가지 않는 경우 한 열로 표시합니다.

두 가이드는 [guide.py](guide.py)의 `BOOKS`에서 선택합니다. 각 가이드의 `TOPICS[주제 ID][언어 코드]`는 제목, 소개, 단계별 소제목과 본문 쌍, 참고 문구로 구성됩니다. 주제를 추가할 때는 해당 가이드의 `GROUPS`에 고유한 ID를 한 번만 등록하고 13개 언어로 같은 단계를 작성하세요.

- **게임기** 탭은 [목차](manual/__init__.py), [기본 조작](manual/basics.py), [게임과 카드](manual/games.py), [연결과 문제 해결](manual/extras.py)로 구성됩니다. 19개 주제 중 `keys`에서 [버튼 그림](controls.py)을 표시합니다.
- **PC 앱** 탭에는 [목차와 앱 소개](manual/manager.py), [연결과 탐색](manual/manager_basics.py), [게임 관리](manual/manager_files.py), [저장 데이터와 문제 해결](manual/manager_extras.py), [관리 도구](manual/manager_tools.py), [펌웨어와 Wi-Fi](manual/manager_wireless.py), [폴더 관리와 동기화](manual/manager_exchange.py)의 22개 주제가 있습니다. [라이브러리와 새 도구 안내](manual/manager_library.py)는 기존 주제에 단계별 설명을 추가합니다. 폴더 관리와 동기화 주제는 `{select_safe}` 등 실제 버튼의 번역 키로 문구를 채웁니다. 추가 언어를 편집할 때도 이 키를 유지하세요. `DESTINATIONS`에 주제별 바로가기 대상을 지정합니다. 바로가기는 해당 화면을 열며 파일 전송이나 업데이트 설치를 시작하지 않습니다.
- [window.py](window.py)의 `context_help()`가 **F1**을 누른 화면에 맞는 앱 주제를 선택합니다. 게임 목록에서는 연결 여부, PC 라이브러리에서는 실제 백업 유무에 따라 안내가 달라집니다. 등록한 원본만 있거나 빈 목록이면 폴더 관리, 백업이 있으면 복원을 엽니다. 동기화 바로가기는 비교 화면까지만 엽니다.
- **Ctrl+F**는 현재 가이드의 제목과 본문을 검색합니다. `Bookmark`는 앱이 열려 있는 동안 각 탭의 주제, 검색어, 목차와 본문의 스크롤 위치를 기억합니다. 언어를 바꾸면 두 탭의 검색어와 스크롤 위치를 초기화하고 주제 ID와 그림에서 선택한 버튼은 유지합니다.
- [화면 예시](guide_images.py)는 현재 주제의 이미지만 불러옵니다. [앱 캡처](manual/app_screens.py)와 [확인 창](manual/extra_screens.py)에 1부터 시작하는 단계 번호와 이미지별 강조 영역을 등록합니다. 각 모듈의 `screenshots()`는 언어별 왼쪽 위치, 위쪽 위치, 폭, 높이를 이미지 크기에 대한 비율로 돌려줍니다. 아랍어는 실제 캡처에서 버튼 위치를 확인하세요. [게임기 그림](manual/console_diagrams.py)은 물리 버튼과 펌웨어 메뉴 이름을 유지해 Qt에서 그립니다.
- 예시를 누르면 전체 화면을 확인할 수 있습니다. `Ctrl+1`은 원본 크기, `Ctrl+0`은 창에 맞춤입니다. `Ctrl`을 누른 채 휠을 돌려 확대하거나 축소하고, 이미지를 끌어 이동하세요. 앱 캡처의 **강조 표시**를 해제하면 원본이 보입니다. `Esc`로 닫습니다.
- 예시 캡처는 가상 게임과 경로로 만들고 13개 언어의 파일을 함께 갱신하세요. [PyInstaller 훅](../build_hooks/hook-trimui.guide_images.py)은 `bundled_paths()`가 지정한 [앱 화면](../docs/screenshots/)과 [확인 창](../docs/guide-images/)만 포함합니다. 가이드 자체를 찍은 README용 캡처는 제외합니다. `--check-bundle`이 모든 주제의 이미지 로딩을 확인합니다.

- 펌웨어별 기능은 [TRIMUI의 TG5040 변경 기록](https://github.com/trimui/firmware_smartpro)과 [SD 기본팩](https://github.com/trimui/assets_smartpro)을 확인하세요. 기기에서 제공하는 `Apps/user_guide`의 표시 설정과 Netplay 안내도 참고할 수 있습니다. [CrossMix 단축키](https://github.com/cizia64/CrossMix-OS/wiki/Shortcuts)는 해당 버전을 명시합니다.
- 실행기별 설명을 변경할 때는 [RetroArch 메뉴](https://docs.libretro.com/guides/xmb-menu-map/), [디스크 교체](https://docs.libretro.com/guides/disc-swapping/), [PPSSPP 게임별 설정](https://www.ppsspp.org/docs/reference/custom-game-configs/)과 [그래픽 옵션](https://www.ppsspp.org/docs/settings/graphics/)을 대조하세요.
- 원래 제공된 `assets/guide-ko.pdf`는 저장소에 보관합니다. 앱은 이 파일을 열지 않으며, EXE에 원본 문서나 PDF 뷰어를 포함하지 않습니다.

## 카드 인식과 파일 연결

`is_card()`는 카드 최상위에 `Roms`와 `Emus`가 모두 있고 `Imgs` 또는 `RetroArch`가 있는지 확인합니다. 드라이브 문자는 고정하지 않습니다. `scan()`은 실제 게임 파일을 기준으로 목록을 만들며 런처 캐시와 에뮬레이터 설정은 수정하지 않습니다.

| 데이터 | 탐색 위치와 연결 방식 |
| --- | --- |
| 게임 | `Roms/<기종>/`과 `Best/` 컬렉션. `Emus/<에뮬레이터>/config.json`의 `rompath`, `imgpath`, `extlist`를 해석하고 지원 형식을 확인합니다. |
| 표지와 패치 | 지정된 이미지 폴더, `Imgs/<기종>/` 또는 게임 폴더에서 같은 이름의 PNG·JPG·JPEG·WebP·BMP를 찾습니다. IPS·BPS·UPS 패치 등도 연결합니다. |
| 디스크 게임 | CUE·GDI·TOC·M3U에서 같은 폴더 또는 하위 폴더에 있는 트랙과 디스크를 따라갑니다. 참조를 모두 확인할 수 없으면 제거를 제한합니다. |
| RetroArch | `RetroArch/.retroarch/saves/`, `RetroArch/.retroarch/states/`, 게임 폴더와 그 안의 `.*_libretro/`에서 게임 이름과 슬롯 번호를 대조합니다. |
| DraStic | `Emus/NDS/drastic/backup/`, `Emus/NDS/drastic/savestates/`를 검사합니다. |
| PPSSPP | ISO에서 읽은 디스크 ID를 `.config/ppsspp/PSP/SAVEDATA/`, `.config/ppsspp/PSP/PPSSPP_STATE/`와 대조합니다. |

새 기종이나 저장 경로를 지원할 때는 `library.py`의 탐색 규칙과 `transfer.py`의 `_validate()`를 함께 확인하세요. 탐색 결과에 포함돼도 전송 경로 검증을 통과하지 못하면 백업할 수 없습니다. 별도 경로에 있는 저장 데이터와 펌웨어 전체 설정은 게임별 백업의 범위 밖입니다.

## 에뮬레이터와 기종별 분류

1. `scan_card()`에서 `library.systems()`로 설치 가능한 폴더와 확장자를 얻고 `read_emulators()`로 각 폴더에 대응하는 런처를 찾습니다. 예를 들어 `Emus/PPSSPP/config.json`에 `rompath`가 `../../Roms/PSP`로 설정되어 있으면 기종 코드는 `PSP`입니다.
2. `launchlist` 중 `launch`와 일치하는 항목을 기본 실행 설정으로 사용합니다. 표시 이름이 없으면 같은 에뮬레이터 폴더 안의 64 KiB 이하 일반 셸 스크립트를 텍스트로 읽어 단일 코어나 지원하는 독립 실행 프로그램을 식별합니다. 카드의 명령을 실행하지 않습니다.
3. `EmulatorBrowser.load()`는 기본 실행 이름을 기준으로 기종을 묶습니다. 일반 모드와 성능 모드는 같은 에뮬레이터로 묶되, 정보 창에는 카드에 적힌 옵션을 그대로 표시합니다. 대체 실행 옵션에 게임을 중복 배정하지 않습니다. 기본 설정이 불분명한 폴더와 `BEST`는 각각 독립된 그룹으로 유지합니다.
4. 그룹을 열면 기존 게임 목록을 해당 기종들로 제한합니다. 게임 추가 창도 이 그룹의 설치 가능한 폴더만 표시합니다. `Best/`는 별도 모음이므로 게임을 직접 추가할 수 없습니다. 실제로 게임별로 선택한 코어와 기본 실행 설정은 다를 수 있습니다.

기종을 추가할 때는 `platforms.describe()`의 13개 언어 설명, `machine_icon()`의 기종 코드, `library._FORMATS`와 전송 검증을 함께 확인합니다. 아케이드 롬 세트의 호환성 설명은 [MAME의 롬 세트 안내](https://docs.mamedev.org/usingmame/aboutromsets.html), [Libretro의 MAME 2003-Plus](https://docs.libretro.com/library/mame2003_plus/) 및 [FinalBurn Neo 문서](https://docs.libretro.com/library/fbneo/)를 참고하세요.

## 대시보드와 실행 이력

`window.scan_card()`는 백그라운드에서 게임 목록을 읽고 `read_activity()`로 현재 설치된 게임에 기록을 연결합니다. 읽기 전후에 카드 식별자를 확인합니다. 새로 연결하거나 F5를 누르면 다시 집계합니다. 대시보드는 카드에 파일을 쓰지 않습니다.

| 항목 | 데이터와 처리 기준 |
| --- | --- |
| 플레이 시간 | `RetroArch/.retroarch/playlists/logs/` 또는 `RetroArch/playlists/logs/`의 `.lrtl` 파일에서 `runtime`을 읽습니다. 게임별 합산 기록이 있으면 코어별 시간을 다시 더하지 않습니다. 같은 이름을 가진 게임은 플레이리스트 경로와 코어 이름을 대조하고, 대상을 확정할 수 없으면 제외합니다. |
| 최근 실행 | `Roms/recentlist.json`, RetroArch의 `content_history.lpl`, `.config/ppsspp/PSP/SYSTEM/ppsspp.ini`의 `[Recent]`, 유효한 `last_played` 순서로 중복을 제거합니다. 출처가 다른 기록은 각각의 목록 순서를 유지합니다. 1970년 등 잘못된 날짜는 숨기고 유효한 실행 시간은 유지합니다. |
| 최다 실행 요약과 게임별 실행 횟수 | 대시보드의 탭은 플레이 시간·최근 실행·최근 추가 세 개입니다. 실행 횟수는 상단 요약, 게임 상세 및 기간별 통계에 사용합니다. 카드의 최근 기록과 누적 시간에서 확인할 수 있는 최소 횟수를 표시합니다. 새 항목이 앞에 추가되거나 한 게임만 맨 앞으로 이동한 경우, 누적 시간이 이전 최댓값을 넘은 경우를 추적합니다. 같은 실행이 여러 곳에 기록될 수 있어 출처별 집계 중 가장 큰 값을 사용합니다. 스캔 사이에 같은 게임을 여러 번 실행해도 일부만 확인될 수 있습니다. |
| 최근 추가 | Windows에서 카드에 있는 게임 파일의 생성 시각을 읽습니다. 복원과 재복사도 포함될 수 있습니다. 생성 시각을 알 수 없는 파일은 제외합니다. |

PC에는 `%LOCALAPPDATA%\TRIMUIManager\TRIMUI Smart Pro Manager\activity\` 아래에 카드별 JSON 파일을 저장합니다. 카드 식별자와 게임 상대 경로의 SHA-256 해시, 최근 목록 순서, 출처별 횟수와 시간 최댓값을 보관합니다. 파일을 저장할 수 없으면 현재 카드 기록으로만 계산합니다. PC 집계를 초기화하려면 앱을 종료하고 해당 JSON 파일을 다른 폴더로 옮긴 뒤 앱을 다시 실행하세요. 카드의 기존 이력은 다시 읽습니다.

## 게임 추가 전 검사

[게임 추가 창](dialogs.py)의 `Install`은 게임, 표지, 기종이 바뀌거나 **다시 검사**를 누르면 이전 요청을 취소하고 `transfer.check_install()`을 작업 스레드에서 실행합니다. 선택한 파일이나 카드에 쓰지 않으며 게임이나 실행 스크립트를 구동하지 않습니다. 이전 요청의 결과는 복사 버튼을 활성화할 수 없습니다.

1. `library.install_target()`에서 카드의 지원 확장자, 표지 경로, 기본 실행 설정을 함께 읽습니다. `_install_files()`는 CUE, GDI, M3U, TOC의 참조를 따라가며 누락된 파일, 빈 파일, 잘못된 경로와 순환 참조를 거릅니다. 표지는 게임 목록과 같은 크기 제한을 적용해 읽습니다.
2. 같은 경로에 이미 있는 동일한 파일은 필요한 용량에서 제외합니다. 복사할 파일이 없거나 내용이 다른 파일이 같은 경로에 있으면 중단합니다. 새 파일의 합계에 1 MiB를 더해 남은 공간과 비교합니다. FAT32에서는 한 파일이 4 GiB 이상이면 중단합니다.
3. [헤더 검사](rom_formats.py)는 파일의 앞부분을 최대 64 KiB까지 읽습니다. GB·GBC, GBA·AGB, NDS, NES, N64·V64·Z64, MD·GEN·32X, ISO, CHD, PBP, CSO를 형식별로 검사합니다. 체크섬 이상이나 비표준 형식은 자작 게임일 수 있어 경고로 안내합니다. 7z는 시작 헤더만 확인합니다. 형식별 근거는 소스의 주석을 참고하세요.
4. [ZIP 검사](zip_check.py)는 디스크에 압축을 풀지 않고 [Python zipfile](https://docs.python.org/3.12/library/zipfile.html)로 각 항목을 끝까지 읽어 CRC를 검사합니다. 중앙 디렉터리 512 KiB, 항목 2,048개, 압축 전후 각 512 MiB의 한도를 둡니다. 매우 높은 압축률이나 지원하지 않는 압축 방식 등으로 검사가 끝나지 않으면 **주의 필요**로 표시합니다. 아케이드 롬 세트는 CRC만으로 기종과 BIOS 호환성을 판단하지 않습니다.
5. **형식 검사 통과**에는 인식 가능한 파일 구조와 카드의 기본 실행 스크립트가 필요합니다. **주의 필요**에서는 이유를 확인한 후 **그래도 복사**를 선택할 수 있습니다. **복사 불가**에서는 파일을 바꾸거나 문제를 해결해 다시 검사합니다. 어떤 결과도 실제 게임의 실행이나 BIOS 호환성을 보장하지 않습니다.

**게임기에 복사** 또는 **그래도 복사**를 누르면 `transfer.install()`이 같은 검사를 다시 실행합니다. 카드 식별자, 파일 구성과 크기, 수정 시각, 검사 결과를 이전 `Review`와 비교합니다. 결과가 바뀌면 중단하고, 통과하면 기존 전송 절차로 사본의 SHA-256을 확인합니다.

## PC 라이브러리와 동기화

- **PC 라이브러리 → 폴더 관리**에서 백업 위치와 PC 게임 원본을 함께 관리합니다. **설정 저장**을 누르면 `QSettings`의 `vault`에 백업 위치를, `pc/paths`에 PC 원본 경로와 기종을 저장합니다. 취소하면 기존 설정을 유지합니다. 라이브러리 상단의 **폴더 열기**는 현재 백업 폴더를 탐색기에서 엽니다.
- [경로 검사](pc_library.py)는 백업 폴더와 게임 원본의 경로가 같거나 상하위 관계이면 등록을 막습니다. 카드에 백업 폴더를 만들 수 없습니다. 드래그 앤 드롭은 `Qt.CopyAction`만 수락하며 등록을 해제해도 원본은 디스크에 남습니다. PC용 별표와 메모는 백업 폴더별로 구분합니다.
- `prepare()`는 게임별로 PC 원본, 최근 백업과 카드의 상태를 비교합니다. 세이브 교체 직전에 만든 복구용 백업은 일반 백업보다 우선하지 않습니다. `preview()`는 대상 경로 중복과 카드 및 PC의 필요 용량을 계산합니다. `apply()`는 게임 한 개씩 검증하며 동기화로 게임을 제거하지 않습니다. 중간에 취소하면 이미 완료한 작업은 유지됩니다.
- **동기화** 화면은 선택 없이 열립니다. **PC 동기화**를 누르면 [Exchange.suggest()](exchange.py)가 현재 보이는 행 중 `Job.safe` 조건을 만족하는 게임만 추가로 선택합니다. 필터로 가린 행과 직접 고른 방향은 유지됩니다. **선택 해제**는 숨긴 행까지 모두 해제합니다. **여러 게임 추가**는 첫 검사에서만 같은 조건의 게임을 미리 선택합니다. 두 화면 모두 **변경 내용 확인 → 선택한 작업 실행**을 거쳐야 전송합니다.
- 대량 선택 시 `_mark_many()`는 트리와 모델의 신호를 잠시 차단한 뒤 변경 범위에 대해 `dataChanged`를 한 번만 보냅니다. 행마다 열 너비와 필요 용량을 다시 계산하면 게임이 많을 때 앱이 응답하지 않을 수 있습니다. 목록 관련 코드를 바꿀 때 [동기화 화면 테스트](../tests/test_exchange.py)에서 일괄 선택, 필터, 해제를 함께 확인하세요.
- `audit()`는 백업 폴더의 매니페스트와 파일별 SHA-256을 확인하고 읽기 오류와 누락을 보고합니다. 사용자가 따로 등록한 PC 원본은 검증된 백업으로 간주하지 않습니다.
- 게임 식별 목록은 기종별로 직접 받거나 로컬 DAT 또는 XML에서 가져옵니다. 선택한 기종의 목록과 게임 파일이나 단일 게임 ZIP의 CRC32와 SHA-1을 PC에서 대조합니다. EXE에 게임, DAT, BIOS를 넣지 않습니다.
- PSP ISO와 CSO(CISO v1)는 디스크를 마운트하지 않고 `PSP_GAME/PARAM.SFO`에서 제목과 디스크 ID를 읽습니다. **체크섬 확인**을 누를 때만 전체 파일을 읽습니다. CSO는 압축된 파일 자체의 체크섬을 사용하므로 원본 ISO용 목록에 일치하지 않을 수 있습니다. 디스크 내부 정보는 DAT 일치 판정이나 세이브 연결에 사용하지 않습니다.
- 게임을 선택하면 해당 기종과 파일 형식에 맞는 BIOS만 검사합니다. 관리 도구에서 게임을 선택하기 전에 BIOS 탭을 열면 카드 전체를 검사합니다. PPSSPP로 확인된 PSP 기본 실행기는 별도 BIOS가 필요 없다고 표시합니다. 지원 목록 밖의 실행기와 실제 게임 구동 여부는 별도 확인이 필요합니다.

## 전송과 복구

기본 백업 폴더는 `%USERPROFILE%\TRIMUI Backups`입니다. **PC 라이브러리 → 폴더 관리 → 폴더 변경**으로 저장 위치를 선택하거나 **기본값으로** 버튼으로 초기 경로를 복원한 뒤 **설정 저장**을 누르세요. 기존 백업은 이전 경로에 남습니다. 이전 백업과 세이브 이력을 다시 보려면 해당 경로를 선택하세요. 백업마다 `files/` 아래에 카드의 상대 경로를 보존하고 `manifest.json`에 형식 버전, 생성 시각, 게임 정보, 파일별 SHA-256을 기록합니다. 기존 백업을 옮기려면 두 항목을 포함한 백업 폴더 전체를 이동하세요.

1. **백업** 시 `backup()`은 PC의 `.incoming-*` 임시 폴더에 파일을 복사합니다. 사본을 다시 읽어 SHA-256을 대조하고, 카드에서 게임을 다시 찾아 파일 구성이 바뀌지 않았는지 확인합니다. 검증 후에만 백업 폴더 이름을 확정합니다.
2. **제거**는 `remove=True`이고 해당 게임의 제거가 허용될 때만 진행합니다. 다른 게임과 공유하는 파일은 백업에 포함하되 카드에 남깁니다.
3. **복원** 시 같은 경로에 있는 같은 내용의 파일은 건너뜁니다. 다른 내용의 게임 파일은 덮어쓰지 않습니다. 저장 데이터만 복원할 때는 기존 게임 파일의 해시도 확인합니다. 앱에서 전체 복원을 선택하면 기기에 남은 공유 세이브를 유지합니다.
4. **세이브 교체** 전에는 현재 게임을 PC에 먼저 백업합니다. RetroArch의 `.srm`, `.sav`, `.state`, `.state1` 등은 저장 위치를 추정할 수 있습니다. PSP와 NDS는 감지된 기존 슬롯을 선택해야 합니다.

전송 도중 `card_token()`으로 같은 드라이브 문자에 다른 카드가 연결됐는지 확인합니다. 대상이 FAT32이면 개별 파일 크기가 4 GiB 이상일 때 복사를 중단합니다.

### 전송 도중 연결이 끊긴 경우

- 같은 카드를 다시 연결합니다. 카드에 `.trimui-*`가 남았다면 **폴더 전체를 먼저 PC에 보존**합니다. `old/`에는 변경 전 원본, `new/`에는 전송 중이던 파일이 있을 수 있습니다.
- `partial` 오류는 원상 복구나 임시 폴더 정리가 끝나지 않았다는 뜻입니다. PC 백업 목록과 카드의 현재 파일을 대조합니다. `.incoming-*`는 완료된 백업으로 취급하지 않습니다.
- 검증된 백업이 있으면 앱에서 복원합니다. 백업이 없으면 보존해 둔 `old/`의 상대 경로를 기준으로 누락된 파일만 복사합니다. 같은 경로에 내용이 다른 파일이 있으면 두 버전을 모두 보관하고 진행 상황을 확인합니다.

## 관리 도구와 PC 데이터

[toolbox.py](toolbox.py)는 여덟 개 도구와 대시보드의 기간별 집계를 제공합니다. 도구 창을 열면 드라이브 자동 탐색과 앱 교체를 일시 중지합니다. 작업 스레드는 전송 시 카드 식별자를 다시 검사합니다.

- [personal.py](personal.py)와 [organizer.py](organizer.py)는 순정 `Roms/favourite2.json`의 줄별 JSON과 목록을 읽습니다. 게임기 즐겨찾기는 읽기 전용입니다. 별표, 표시 이름, 메모, 별점, 클리어 상태와 컬렉션은 PC의 `activity/library-<카드 식별자 해시>.sqlite3`에만 기록합니다. 게임 키는 카드 내 상대 경로의 해시입니다. 같은 카드의 같은 경로로 복원하면 다시 연결됩니다. 새 카드로 이전하면 PC 기록은 별개의 카드로 구분됩니다.
- 기간별 통계는 최초 집계를 기준으로 누적 시간과 최소 실행 횟수가 이전 최댓값보다 증가한 양을 기록합니다. 수치를 처음 읽은 날은 기준점으로만 사용하고, 이후 7·30·90·365일 동안 PC에서 변화가 감지된 날짜로 집계합니다.
- [snapshots.py](snapshots.py)는 설정을 켠 카드의 연결 시점과 수동 백업 시점에 연결된 세이브를 해시합니다. 백업 폴더의 `Save History/<카드 식별자 해시>/` 아래 `objects/`에 SHA-256별로 한 사본을 보존합니다. `history.db`는 세이브 경로, ROM과 사본의 해시, 확인 시각을 보관합니다. 둘을 함께 보존하세요. 복원은 게임과 슬롯이 일치하는 경우에만 가능하며 교체 전에 현재 게임을 백업합니다. 공유 파일은 PC에 내보내기만 할 수 있습니다. 이력은 자동으로 삭제되지 않습니다.
- [art_catalog.py](art_catalog.py)와 [artwork.py](artwork.py)는 같은 기종 안에서 연결되지 않은 이미지를 찾습니다. 사용자가 요청하면 [Libretro 이미지 저장소](https://github.com/libretro-thumbnails/libretro-thumbnails)의 Git 트리를 조회해 로컬에서 이름을 비교합니다. 미리보기와 저장에는 선택한 이미지의 공개 경로가 사용됩니다. Git 객체 해시와 디코딩을 검사하고 540×400 안에 맞춘 PNG를 기존 파일과 충돌하지 않는 위치에 추가합니다. GitHub 요청 한도에 걸리면 카드와 PC 이미지를 이용할 수 있습니다.
- [storage_ops.py](storage_ops.py)의 배치 정리는 모든 백업을 다시 읽어 검증한 뒤 한 번에 제거합니다. 공유 파일은 카드에 남기고 확보 예상 용량에서도 제외합니다. [게임 추가](dialogs.py)에서 용량이 부족한 경우 복사 입력과 기존 트랙도 보호하고 창을 닫으면 다시 검사합니다. 진단 시에는 파일 크기별로 묶은 후보의 모든 트랙을 SHA-256으로 비교합니다. SD 카드 이전은 숨김 파일과 빈 폴더를 포함한 파일 단위 복사입니다. 드라이브 루트의 Windows 관리 폴더는 제외하며 파티션이나 부트 영역을 복제하지 않습니다.
- 공간 확보 추천은 즐겨찾기와 최근 30일 내에 플레이한 게임을 보호합니다. 플레이 날짜를 알 수 없는 게임은 사용자가 포함하도록 지정한 경우에만 추천합니다. 추천 항목은 실행 전에 변경할 수 있습니다.
- **게임기 표시명**은 순정 `cache7`에 있는 항목의 이름을 편집합니다. 기기에서 목록을 새로 만들면 변경한 이름이 초기화될 수 있습니다. CSV·HTML은 열람용이며 컬렉션 공유는 카드의 상대 경로를 기준으로 JSON을 사용합니다.
- **목록 복구**는 연결·새로 고침 시와 설치·복원 직후에 카드의 게임 경로를 순정 목록과 비교합니다. 조회할 때는 SQLite 데이터베이스를 메모리로 읽습니다. 파일 수가 같더라도 기존 별칭, 카테고리, BIOS 항목을 게임과 혼동하지 않도록 경로별로 판정합니다. 사용자가 최종 확인한 게임만 추가하며 이미 있던 행은 보존합니다. 목록이 없거나 구조가 다르거나 하위 폴더에 있는 게임은 본체의 **Game → MENU → Refresh Roms**를 안내합니다.
- 목록에 쓰기 전에 PC 백업 폴더 아래 `Display Names/<카드 식별자>/<기종>/`에 원본을 저장하고 SHA-256을 확인합니다. 카드 교체, 원본 변경, 활성 저널이나 백업 오류가 감지되면 중단합니다. 파일 교체 직전과 직후에 내용을 재확인하며 다른 프로그램의 변경을 덮어쓰지 않습니다. 관련 테스트는 `python -m unittest tests.test_cache_repair tests.test_cache_window tests.test_game_lists`로 실행합니다.
- [device.py](device.py)는 사용자가 확인한 TG5040의 펌웨어 버전과 [공식 릴리스](https://github.com/trimui/firmware_smartpro/releases)를 비교합니다. 펌웨어 쓰기와 Windows 앱 업데이트는 별개입니다.
- [wifi.py](wifi.py)와 [wifi_link.py](wifi_link.py)는 사용자가 지정하거나 같은 네트워크에서 mDNS로 발견한 사설 IPv4 주소에 연결합니다. 사용자가 주소와 호스트 키 지문을 기억하도록 설정하면 다음에 Wi-Fi 창을 열 때 키를 다시 대조합니다. 키가 바뀌면 자동 연결을 중단합니다. 호스트 키를 확인한 세션에서 비밀번호 인증 후 `/mnt/SDCARD` 아래 지원 경로에 접근합니다. USB 저장 모드를 먼저 종료하세요. 단일 파일을 전송하고 다시 읽어 검증합니다. 세이브 동기화는 선택한 폴더 한 단계에서 누락 파일만 양방향 복사합니다. 충돌하거나 변경된 파일을 덮어쓰지 않습니다. 비밀번호는 저장하지 않습니다. 기기 상태 창은 인증된 연결로 3초마다 읽을 수 있는 상태만 조회합니다. 실제 기기에서 SFTP 하위 시스템을 제공해야 하며 테스트는 임시 서버에서 진행합니다.

## 테스트와 유지보수

```powershell
.\.venv\Scripts\python.exe -m unittest discover -v
.\.venv\Scripts\python.exe -m unittest tests.test_transfer -v
.\.venv\Scripts\python.exe -m unittest tests.test_install_check tests.test_rom_formats tests.test_zip_check tests.test_window -v
.\.venv\Scripts\python.exe -m unittest tests.test_activity tests.test_observations tests.test_window -v
.\.venv\Scripts\python.exe -m unittest tests.test_emulators tests.test_platforms tests.test_window -v
.\.venv\Scripts\python.exe -m unittest tests.test_guide tests.test_window -v
.\.venv\Scripts\python.exe -m unittest tests.test_releases tests.test_update_install tests.test_window -v
```

v1.7.4의 순정 게임 목록 검사와 복구, 폴더 설정, 일괄 선택, 가이드 이미지와 관리 도구는 다음 명령으로 확인할 수 있습니다.

```powershell
.\.venv\Scripts\python.exe -m unittest tests.test_pc_sync tests.test_folders tests.test_exchange tests.test_guide tests.test_locales tests.test_inspector tests.test_game_lists tests.test_cache_repair tests.test_cache_window tests.test_wifi_discovery -v
```

위의 `discover` 명령은 전체 테스트를 실행합니다. 다른 명령은 기능별로 검사할 때 씁니다. [테스트](../tests/)는 임시 카드와 가상 데이터를 사용합니다. 업데이트 테스트는 실제 배포 파일을 실행하지 않고 연결 실패, 취소, 파일 변조, 재시작 실패와 복구를 검증합니다.

- 기종을 추가하면 [목록 테스트](../tests/test_library.py)에 같은 이름의 다른 게임, 누락된 참조, 공유 세이브 사례를 추가합니다. [전송 테스트](../tests/test_transfer.py)에서는 백업 후 제거와 복원까지 확인합니다.
- 기본 5개 언어의 번역을 수정할 때는 `i18n.TEXT`의 한국어·영어·중국어 간체·일본어·스페인어 순서와 `{n}` 같은 자리표시자를 유지합니다. 가이드의 화면 문구는 `guide._TEXT`, 버튼 설명은 `controls._ACTIONS`에서 관리합니다.
- 추가 언어는 [locales/](locales/)의 UTF-8 JSON 파일에서 관리합니다. 러시아어(ru), 브라질 포르투갈어(pt), 베트남어(vi), 태국어(th), 아랍어(ar), 프랑스어(fr), 독일어(de), 체코어(cs) 순서는 [translations.py](translations.py)의 `EXTRA`가 정합니다. 언어 설정은 순번 대신 언어 코드로 저장합니다.
- 새 문구를 추가하면 `common`, `guide`, `controls`, `art`, `device`, `storage` 중 해당 항목에 같은 ID로 번역을 추가합니다. `platforms`에는 기종별 이름과 설명, `handheld`와 `manager`에는 두 가이드의 주제별 번역을 넣습니다. [번역 테스트](../tests/test_locales.py)가 ID와 자리표시자를 비교합니다.
- 아랍어를 선택하면 화면과 가이드가 오른쪽에서 왼쪽으로 배치됩니다. 본체 그림, 드라이브, 파일 경로, 네트워크 주소의 방향은 유지합니다. 최소 크기의 창에서 언어를 전환해 게임 목록, 읽던 주제, 버튼 배치도 확인하세요.
- UI가 바뀌면 [사용자 안내](../README.md)의 버튼명과 `docs/screenshots/`의 언어별 화면 캡처도 갱신합니다. 공개용 캡처에는 테스트 데이터를 사용하고 개인 경로나 실제 게임 목록이 노출되지 않는지 확인합니다.

## Windows 단일 실행 파일 배포

```powershell
.\build.ps1
```

[빌드 스크립트](../build.ps1)는 PyInstaller로 `dist\TRIMUI-Manager.exe`를 만들고 `--check-bundle`로 게임기 19개 주제와 PC 앱 22개 주제, 버튼 그림과 바로가기가 13개 언어에서 열리는지 검사합니다. 관리 도구와 Paramiko, Zeroconf도 번들 안에서 불러옵니다. 네트워크에 연결하지 않고 기본 TLS 컨텍스트를 생성해 인증서와 호스트 이름 검증이 켜져 있는지 확인합니다. 빌드 환경의 `ssl.py` 옆에 `codex-rejected-cas.pem`이 있으면 EXE의 압축 해제 루트에도 넣습니다. 이 파일을 요구하는 Python 배포판에서는 누락 시 모든 HTTPS 요청이 전송 전에 실패합니다. 검사가 통과하면 실행 파일의 SHA-256을 출력합니다. 이 검사는 실제 기기의 전송 테스트와 별개입니다.

### 배포 전 실제 연결 검사

`.\build.ps1 -CheckNetwork`로 빌드하면 위 검사 후 EXE의 `--check-network`를 실행합니다. [연결 검사](network.py)는 공개 앱 릴리스와 TG5040 펌웨어 정보, Libretro 게임 식별용 DAT를 읽고 Libretro의 Atari 2600 표지 목록에서 이미지 하나를 내려받아 해시와 디코딩을 확인합니다. 사용자 카드나 설정을 읽지 않으며 업데이트와 펌웨어를 설치하지 않습니다.

종료 코드가 0이면 모두 성공입니다. 실패 코드는 업데이트 조회 1, 펌웨어 조회 2, 표지 목록 4, 이미지 검증 8, 게임 식별 목록 16의 합입니다. 목록 조회가 실패하면 이미지 검사는 건너뜁니다. Wi-Fi 전송은 별도 SFTP 기능으로 [테스트 서버](../tests/test_wifi.py)에서 검사합니다.

### GitHub 릴리스

기능별로 태그를 만들지 않고 변경 사항과 회귀 테스트를 모아 한 번에 배포합니다. 새 버전을 배포하기 전에 `trimui/__init__.py`의 버전을 올리고 새로 빌드합니다. 예를 들어 앱 버전이 `1.7.4`이면 릴리스 태그는 `v1.7.4`입니다. 재시작 시 두 값이 다르면 업데이트가 실패합니다. GitHub Releases에 **`TRIMUI-Manager.exe`**를 같은 파일명으로 한 번만 첨부하고 최신 정식 릴리스로 지정합니다. 자산 크기는 160 MiB 이하여야 합니다. [최신 버전 다운로드 링크](https://github.com/poplar0713/trimui-smart-pro-manager/releases/latest/download/TRIMUI-Manager.exe)의 파일과 로컬 빌드의 SHA-256이 일치하는지 확인합니다.

배포에 포함되는 라이브러리의 버전을 변경할 때는 [외부 라이브러리 고지](../docs/licenses/README.md)와 번들에 포함되는 라이선스 파일도 함께 확인하세요.

버전 번호를 유지한 채 EXE를 교체하면 같은 버전의 사용자는 자동 업데이트 대상에서 제외됩니다. 릴리스 설명에 수동 다운로드 방법, 빌드에 사용한 커밋과 새 SHA-256을 함께 기록합니다.

## macOS Apple Silicon 앱 배포

macOS 빌드는 Apple Silicon(arm64) 전용이며 Apple 공증 없이 임시(ad hoc) 서명으로 배포합니다. Apple Silicon Mac에서 **저장소 최상위 폴더**를 터미널로 엽니다. Python은 [python.org의 macOS 설치 프로그램](https://www.python.org/downloads/macos/)으로 설치한 3.12를 사용합니다. Homebrew Python은 빌드한 Mac의 macOS 버전에 맞춰 컴파일되어 있어, 그 Python으로 만든 앱은 이전 macOS에서 실행되지 않습니다.

```bash
/Library/Frameworks/Python.framework/Versions/3.12/bin/python3.12 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python main.py
QT_QPA_PLATFORM=offscreen .venv/bin/python -m unittest discover -v
./build_macos.sh
```

[빌드 스크립트](../build_macos.sh)는 `dist/TRIMUI Manager.app`과 `dist/TRIMUI-Manager-macOS-arm64.dmg`를 만들고 DMG의 SHA-256을 출력합니다. Windows와 같은 `--check-bundle` 검사를 앱 번들 안에서 실행하고, macOS에서는 루트 인증서가 실제로 로드되는지도 확인합니다. `./build_macos.sh --check-network`는 Windows의 `-CheckNetwork`와 같습니다. 다른 Python을 쓰려면 `PYTHON=/경로/python ./build_macos.sh`처럼 지정합니다.

- **최소 macOS**  스크립트의 `supported_macos`(현재 26.0)가 지원 최소 버전이며 `LSMinimumSystemVersion`에 기록됩니다. PySide6 6.12의 바인딩 모듈과 `libshiboken6`이 macOS 26을 요구합니다(Qt 프레임워크 자체는 14.4). macOS 26은 모든 Apple Silicon Mac에 설치할 수 있습니다. 번들 안에 이보다 높은 버전을 요구하는 파일이 있으면 빌드를 중단합니다. PySide6를 바꿔 요구 버전이 달라지면 `supported_macos`와 [사용자 안내](../README.md)의 13개 언어 문구를 함께 고칩니다. `ALLOW_NEWER_MACOS=1`은 이 검사를 건너뛰며 로컬 시험 빌드에만 사용합니다.
- **인증서**  python.org와 Homebrew의 OpenSSL은 빌드한 Mac의 Python 폴더에서 루트 인증서를 찾으므로, 다른 Mac에서는 HTTPS 요청이 모두 실패합니다. 앱 번들에서는 [main.py](../main.py)가 macOS에 기본으로 들어 있는 `/etc/ssl/cert.pem`을 `SSL_CERT_FILE`로 지정합니다.
- **서명**  Developer ID 인증서가 없으므로 Info.plist를 수정한 뒤 `codesign --sign -`로 다시 서명합니다. 사용자는 처음 한 번 **시스템 설정 → 개인정보 보호 및 보안 → 그래도 열기**로 실행을 허용해야 합니다.
- **권한 문구**  이동식 볼륨, 문서·다운로드·데스크탑 폴더, 네트워크 볼륨, 로컬 네트워크 접근 이유를 Info.plist에 넣습니다. `NSBonjourServices`에는 [Wi-Fi 검색](wifi_discovery.py)의 `_TYPES`와 같은 서비스를 적습니다. 서비스 종류를 바꾸면 스크립트도 함께 고칩니다.
- **업데이트**  macOS 앱은 업데이트를 직접 설치하지 않습니다. 시작할 때 새 버전을 확인하고 새 DMG를 받아 교체하라고 안내합니다(`update_install.mac_app()`, `upd_mac` 문구).
- **테스트**  macOS의 `/var`와 `/tmp`는 `/private` 아래를 가리키는 심볼릭 링크입니다. 앱은 링크를 거친 경로를 거부하므로 [tests/__init__.py](../tests/__init__.py)가 임시 폴더를 실제 경로로 바꿔 둡니다.
- **FAT32 검사**  Windows는 볼륨 정보를, macOS와 Linux는 `QStorageInfo`의 파일 시스템 종류(`msdos`, `vfat`)를 읽어 4 GiB 이상 파일을 복사 전에 막습니다.

### macOS 릴리스

DMG는 **Windows EXE와 같은 릴리스**에 `TRIMUI-Manager-macOS-arm64.dmg`라는 이름으로 첨부합니다. Windows 앱은 최신 릴리스에서 `TRIMUI-Manager.exe`를 찾으므로, DMG만 있는 릴리스를 최신으로 지정하면 Windows 사용자의 업데이트 확인이 실패합니다. 이미 배포한 버전에 DMG를 추가할 때는 릴리스 설명에 빌드 커밋과 DMG의 SHA-256을 기록합니다.
