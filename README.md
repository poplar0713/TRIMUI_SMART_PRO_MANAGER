# TRIMUI Smart Pro Manager

<img align="right" width="40%" src="docs/branding/trimui-smart-pro-manager.png" alt="TRIMUI Smart Pro Manager in pixel art with a lavender handheld at sunset">

**A Windows and macOS ROM and save manager for the TRIMUI Smart Pro (TG5040).**

Need room for a new game? Back up a game and its detected saves to your PC. If you choose to remove it from the SD card, the app verifies the backup first. Restore both when you're ready to play again.

트리무이 스마트 프로에 새 게임을 넣을 공간이 부족한가요? **백업 후 게임기에서 제거**를 선택하면 게임과 감지된 세이브를 PC에 백업하고, 사본을 검증한 뒤 SD 카드에서 제거합니다. 나중에 게임과 세이브를 함께 복원할 수 있습니다.

<br clear="right">

**[⬇ Download for Windows x64 · 단일 EXE 다운로드](https://github.com/poplar0713/trimui-smart-pro-manager/releases/latest/download/TRIMUI-Manager.exe)** &nbsp; · &nbsp; [Releases & SHA-256](https://github.com/poplar0713/trimui-smart-pro-manager/releases/latest)

Run `TRIMUI-Manager.exe` directly. No installation or Python required. &nbsp; · &nbsp; 설치 없이 바로 실행하세요.

> **Windows v1.7.4** · The app checks for missing menu entries after copying games. **Repair list** adds missing games after verifying a backup of the original list. To update from the reissued v1.7.3, use **Check for updates**. If you downloaded the EXE before the repository rename, finish any transfers, close the app and replace the EXE once.
>
> **Windows v1.7.4** · 게임을 복사한 뒤 본체 목록에 빠진 게임이 있으면 **목록 복구**로 추가하세요. 원본 목록을 PC에 백업하고 검증한 뒤 등록합니다. v1.7.3 수정본에서는 **업데이트 확인**을 누르세요. 저장소 이름 변경 전에 받은 EXE는 파일 전송을 마치고 앱을 닫은 뒤 한 번 교체하세요.

**[⬇ Download for macOS · Apple Silicon DMG · Mac용 DMG 다운로드 · v1.7.4](https://github.com/poplar0713/trimui-smart-pro-manager/releases/download/v1.7.4/TRIMUI-Manager-macOS-arm64.dmg)**

macOS 26 or later on Apple silicon (M1 or later). Drag the app to Applications and allow it once in System Settings. &nbsp; · &nbsp; 응용 프로그램 폴더로 옮긴 뒤 시스템 설정에서 한 번 허용하세요. &nbsp; [First launch on a Mac](#macos-en) · [Mac 첫 실행 안내](#macos-ko)

**Mac v1.7.4** · To update, quit the app and copy the new version from the DMG to Applications. &nbsp; · &nbsp; Mac에서 업데이트하려면 앱을 종료하고 DMG에서 새 버전을 응용 프로그램 폴더로 옮기세요.

**Guides in 13 languages · 13개 언어 사용 가이드**

[한국어](#한국어) &nbsp; · &nbsp; [English](#english) &nbsp; · &nbsp; [简体中文](#简体中文) &nbsp; · &nbsp; [日本語](#日本語) &nbsp; · &nbsp; [Español](#español)

[Русский](#guide-ru) · [Português (Brasil)](#guide-pt) · [Tiếng Việt](#guide-vi) · [ไทย](#guide-th) · [العربية](#guide-ar) · [Français](#guide-fr) · [Deutsch](#guide-de) · [Čeština](#guide-cs)

![TRIMUI Smart Pro game library on Windows showing cover art, save icons and free SD card space](docs/screenshots/en-library.png)

<sub>Sample library · 예시 게임 목록</sub>

- **[Organize your PC library](#english)** offline and use Sync to choose which games and saves to transfer when you reconnect.
- **[Browse by emulator](#find-games-by-emulator)** or system, search by title and sort by size to find games that take up the most space.
- **[Back up games and saves](#2-back-up-a-game-or-free-up-space)** together. Review the files included before you free up space.
- **[Add or restore games](#3-add-or-restore-a-game)** with format checks for new ROMs and the option to restore just your saves.
- **[Check play time](#check-your-play-history)** from RetroArch logs and see your recently played and newly added games.
- **[Explore the tools](#manager-tools)** to find cover art, keep older saves or transfer files over Wi-Fi with SFTP (experimental).

---

## 한국어

**v1.7.4** · 게임을 설치하거나 복원하면 본체 목록에 등록됐는지 확인합니다. 빠진 게임은 **목록 복구**에서 골라 추가하세요. 앱이 원본 목록을 PC에 백업하고 백업 파일을 검증한 뒤 선택한 게임만 등록합니다.

<details>
<summary>PC 라이브러리 · 동기화 · BIOS · Wi-Fi 전송</summary>

게임기를 연결하지 않아도 PC에서 게임을 정리할 수 있습니다. 연결한 뒤 필요한 게임만 골라 옮기세요.

**PC 라이브러리**  화면 상단에서 현재 백업 경로를 확인하세요. **폴더 열기**를 누르면 탐색기가 열립니다. 백업 위치와 게임 원본은 **폴더 관리**에서 설정하세요.

- **백업 폴더**  **폴더 변경**을 눌러 저장 위치를 고르세요. **기본값으로** 버튼을 누르면 처음 경로로 돌아갑니다. 기존 백업은 원래 폴더에 남습니다.
- **PC 게임 원본**  기종을 선택하거나 자동 감지를 사용하세요. **파일 추가** 또는 **폴더 추가**를 누르거나 항목을 끌어 놓으세요. **목록에서만 제외**를 눌러도 원본은 그대로입니다.

원본을 등록해도 백업은 생성되지 않습니다. 두 폴더는 서로 겹치지 않게 지정한 뒤 **설정 저장**을 누르세요. 이전 백업이 보이지 않으면 예전 백업 폴더를 다시 지정하고 저장하세요. 게임을 열면 표지와 메모를 편집할 수 있습니다.

![폴더 관리](docs/screenshots/ko-folders.png)

**동기화**

1. 카드를 연결하고 왼쪽 **동기화**를 여세요. 게임을 직접 체크하거나 **PC 동기화**를 누르세요. 이 버튼은 현재 목록에 보이는 ‘PC에만 있음’ 또는 ‘게임기에만 있음’ 상태의 게임을 기존 선택에 추가합니다. 아직 전송은 시작되지 않습니다.
2. `SD → PC`는 게임과 감지된 세이브를 PC에 백업합니다. `PC → SD`는 게임을 설치하거나 백업을 복원합니다. 동기화로 게임이 삭제되지는 않습니다.
3. **세이브 다름**이 표시되면 해당 행을 눌러 전송 방향을 직접 고르세요. 카드의 세이브를 교체할 때는 앱이 현재 게임과 세이브를 PC에 먼저 백업합니다.
4. 필터로 숨긴 게임도 선택한 상태로 남습니다. PC와 카드의 여유 공간을 확인하고 **변경 내용 확인**에서 전체 목록을 검토하세요. **선택한 작업 실행**을 누르면 전송이 시작됩니다.

![동기화](docs/screenshots/ko-sync.png)

**여러 게임 추가**  ‘게임 목록’에 파일이나 폴더를 끌어 놓거나 ‘… → 여러 게임 추가’를 선택하세요. 기종이 불분명한 항목은 직접 지정하고 검사 결과와 전체 필요 용량을 확인하세요. 첫 검사에서 추가 확인이 필요 없는 게임은 자동 선택됩니다. 설치하지 않을 게임은 체크를 해제하세요.

**백업 검사**  ‘PC 라이브러리 → … → 백업 검사’에서 카드 없이도 사본을 SHA-256으로 다시 검사할 수 있습니다. 누락되거나 손상된 파일과 마지막 검사 날짜를 확인하세요.

**정리 추천**

**공간 확보**에서 **정리 추천**을 누르면 필요한 용량에 맞춰 오래 플레이하지 않은 게임을 고릅니다. **클리어 우선**도 선택할 수 있습니다. 즐겨찾기와 최근 30일 안에 플레이한 게임은 제외됩니다. **+ 날짜 기록 없음**을 켜면 플레이 날짜를 모르는 게임도 포함됩니다. 기록이 없어도 실제로 플레이했을 수 있으니 백업 후 제거할 게임을 꼭 확인하세요.

**관리 도구 → 게임 식별 및 BIOS 검사**  ‘게임 파일 선택’에서 PSP 게임(ISO·CSO)을 고르면 목록 없이도 파일에 담긴 제목과 ID를 볼 수 있습니다. 체크섬을 대조하려면 기종을 고른 뒤 ‘목록 받기’로 Libretro 목록을 저장하거나 ‘DAT 가져오기’로 DAT 또는 XML 파일을 불러오세요. PSP의 ISO·CSO 파일은 ‘체크섬 확인’을 누르면 대조합니다. 다른 게임은 목록이 있으면 자동으로 대조합니다. 일치하는 항목이 없어도 파일이 손상됐다고 단정할 수 없습니다. BIOS 탭에서 필요한 파일과 경로를 확인하세요. 표지 찾기에서 모든 기종을 선택하면 여러 기종을 함께 검색합니다. 불확실한 후보는 미리본 뒤 직접 선택하세요.

PPSSPP · PSP 게임에는 별도 BIOS가 필요 없습니다. BIOS 검사는 연결된 카드에서 지원하는 코어의 파일을 읽기만 하며, 실행 여부는 게임기에서 확인하세요.

![관리 도구 → 게임 식별 및 BIOS 검사](docs/screenshots/ko-bios.png)

**관리 도구 → 게임 목록 관리**  기종을 선택한 뒤 게임기 표시명을 편집하거나 `gamelist.xml`에서 이름을 가져오세요. 순정 `cache7`에 있는 항목만 바뀌며 원본 캐시는 PC에 백업됩니다. 게임기에서 목록을 갱신하면 이름이 초기화될 수 있습니다. CSV나 HTML로 플레이 기록을 내보내고 JSON으로 컬렉션을 공유할 수 있습니다.

![관리 도구 → 게임 목록 관리](docs/screenshots/ko-lists.png)

**게임기 목록 복구**  게임을 복사하면 목록에 등록됐는지 자동으로 확인합니다. ‘관리 도구 → 게임 목록 관리 → 목록 복구’에서 기종과 빠진 게임을 고른 뒤 ‘선택한 게임 등록’을 누르고 ‘등록하기’로 확인하세요. 원본 목록은 PC에 자동으로 백업됩니다. 복구를 지원하지 않는 기종은 본체에서 Game → MENU → Refresh Roms를 선택하세요.

![게임기 목록 복구](docs/screenshots/ko-repair.png)

**[Wi-Fi 전송 · mDNS](docs/screenshots/ko-wifi.png)**  ‘게임기 찾기’는 같은 Wi-Fi에서 mDNS로 자신을 알리는 게임기를 찾습니다. 목록에 없으면 IP 주소를 입력하세요. 주소와 키 지문을 기억하도록 설정하면 다음에 이 창을 열 때 다시 연결을 시도합니다. 매번 키 지문을 대조하고 직접 로그인하세요. SFTP 연결 후 ‘기기 상태’를 열면 3초마다 갱신되며 지원하지 않는 값은 —로 표시됩니다.

**사용 가이드**와 **관리 도구**에서 오른쪽 위 `A− / A+`로 글자 크기를 바꿀 수 있습니다. 두 화면에 함께 적용되며 다음 실행 때도 유지됩니다.

</details>

TRIMUI Smart Pro의 게임과 저장 데이터를 Windows PC에서 관리합니다. 자주 하지 않는 게임을 PC에 보관해 카드 공간을 확보하고, 다시 하고 싶을 때 저장 데이터와 함께 복원할 수 있습니다.

[Windows x64용 단일 EXE 다운로드](https://github.com/poplar0713/trimui-smart-pro-manager/releases/latest/download/TRIMUI-Manager.exe) 후 `TRIMUI-Manager.exe`를 더블 클릭하세요. 별도 설치나 Python이 필요 없습니다. 언어는 왼쪽 아래 **한국어** 메뉴에서 바꿀 수 있습니다.

> **기존 Windows 사용자** · v1.7.3 수정본에서는 앱의 **업데이트 확인**을 누르세요. 저장소 이름 변경 전에 받은 EXE는 업데이트를 확인할 수 없습니다. 파일 전송을 마치고 앱을 닫은 뒤 위 링크에서 받은 EXE로 한 번 교체하세요.

<details>
<summary>업데이트 확인과 설치 방법 · 화면 보기</summary>

- Windows 앱을 시작하면 자동으로 새 버전을 확인합니다. 왼쪽 버전 번호 옆의 **업데이트**를 누르면 자동 확인을 끄거나 **업데이트 확인**으로 직접 확인할 수 있습니다.
- 새 버전이 있으면 게임 파일 전송을 마친 뒤 **업데이트 후 앱 재시작**을 누르세요. 앱이 새 EXE를 내려받아 GitHub Releases에 표시된 SHA-256과 대조하고, 일치하면 기존 EXE를 교체하고 다시 시작합니다.
- 게임과 저장 데이터는 전송하지 않으며 게임기 펌웨어도 변경하지 않습니다. 업데이트에 실패하면 위 링크에서 최신 EXE를 직접 받을 수 있습니다.

![앱 버전과 시작 시 자동 확인 설정이 표시된 업데이트 창](docs/screenshots/ko-update.png)

</details>

<a name="macos-ko"></a>

**[⬇ macOS용 DMG 다운로드 · Apple Silicon · v1.7.4](https://github.com/poplar0713/trimui-smart-pro-manager/releases/download/v1.7.4/TRIMUI-Manager-macOS-arm64.dmg)**

M1 이상의 Apple Silicon Mac, macOS 26 이상에서 실행됩니다. Intel Mac은 지원하지 않습니다.

<details>
<summary>Mac에서 처음 실행하기 · 권한 · 업데이트</summary>

Mac 버전은 Apple의 공증을 받지 않았습니다. 처음 한 번은 실행을 직접 허용해야 합니다.

1. DMG를 열고 **TRIMUI Manager**를 **응용 프로그램** 폴더로 끌어 놓으세요. DMG 안에서 바로 열지 말고 응용 프로그램 폴더에서 여세요.
2. 앱을 열 수 없다는 경고가 나타나면 **완료**를 눌러 닫으세요.
3. 바로 **시스템 설정 → 개인정보 보호 및 보안**을 열고 아래쪽 **보안** 항목에서 **그래도 열기**를 누르세요. 암호를 입력하고 다시 **그래도 열기**를 누르면 앱이 실행됩니다. 다음부터는 바로 열립니다.
4. 앱이 손상되었다는 메시지만 나오고 **그래도 열기**가 보이지 않으면 이 저장소의 Releases에서 받은 파일인지 확인하세요. 그런 다음 터미널에서 아래 명령을 실행하고 앱을 다시 여세요.

```
xattr -dr com.apple.quarantine "/Applications/TRIMUI Manager.app"
```

**권한**  앱이 SD 카드를 처음 읽을 때 이동식 볼륨 접근을 묻는 창이 나타나면 **허용**을 누르세요. Wi-Fi 전송에서 게임기를 찾을 때 로컬 네트워크 접근을 물으면 역시 **허용**을 누르세요. 실수로 거부했다면 **시스템 설정 → 개인정보 보호 및 보안**의 **파일 및 폴더**와 **로컬 네트워크**에서 TRIMUI Manager를 켜세요.

**SD 카드**  카드를 연결하면 앱이 자동으로 찾습니다. 찾지 못하면 **드라이브 선택**을 누르고 Finder 사이드바에서 카드의 최상위 폴더를 고르세요. 카드를 빼기 전에 Finder에서 꺼내기(⏏)를 누르세요.

**숨김 파일**  Finder로 카드에 파일을 복사하면 `._`로 시작하는 숨김 파일이 함께 생길 수 있습니다. 앱으로 옮긴 파일에는 생기지 않습니다. 게임기 목록에 이런 항목이 보이면 터미널에서 `dot_clean -m /Volumes/카드이름`을 실행하세요.

**업데이트**  Mac 앱은 시작할 때 새 버전을 확인하지만 직접 설치하지는 않습니다. 새 버전이 나오면 위 링크에서 DMG를 받아 응용 프로그램 폴더의 앱을 교체하세요. 설정과 백업(기본 위치: 홈 폴더의 `TRIMUI Backups`)은 그대로 남습니다. 교체한 앱을 처음 열 때 2, 3번 과정이 다시 필요할 수 있습니다.

</details>

### 1. 게임기 연결과 용량 확인

- 게임을 종료하고 USB로 연결해 **저장 장치 모드**를 켜거나, microSD 카드를 카드 리더기에 넣으세요.
- 자동으로 인식되지 않거나 카드가 여러 장이면 **드라이브 선택**에서 카드의 최상위 폴더를 지정하세요. 이 폴더에 `Roms`와 `Emus`가 모두 있고, `RetroArch`와 `Imgs` 중 하나 이상이 있어야 합니다.
- 왼쪽에서 남은 용량을 확인하세요. **게임 목록**에서는 이름이나 파일명으로 검색하고 기종별로 필터링할 수 있습니다. 공간이 부족하면 **큰 용량순**으로 정렬해 보세요.

![게임 표지와 남은 용량이 표시된 게임 목록](docs/screenshots/ko-library.png)

<sub>화면의 게임과 경로는 설명용 예시입니다.</sub>

#### 에뮬레이터별로 게임 찾기

- **에뮬레이터 → 에뮬레이터별**에서 항목을 누르면 그 에뮬레이터를 기본으로 사용하는 게임이 표지와 함께 표시됩니다. 같은 에뮬레이터를 여러 기종이 함께 쓴다면 **기종별**에서 따로 볼 수 있습니다.
- 각 항목 오른쪽의 **ⓘ**를 눌러 어떤 기종의 게임을 실행하는지 확인하세요. 기본 실행 설정과 다른 실행 옵션, 게임 폴더, 파일 형식도 표시됩니다. 게임 상세 화면에서도 **ⓘ**를 누를 수 있습니다.
- 분류는 카드에 설정된 기본값을 따릅니다. 게임마다 따로 선택한 실행 옵션은 다를 수 있습니다. `Best` 폴더의 게임은 **게임 모음**에 표시됩니다.

<details>
<summary>화면 보기 · 에뮬레이터 목록과 기종 설명</summary>

![에뮬레이터별 기종과 게임 수](docs/screenshots/ko-emulators.png)

![게임보이 어드밴스와 기본 에뮬레이터 mGBA의 정보](docs/screenshots/ko-emulator-info.png)

</details>

#### 대시보드에서 플레이 기록 보기

- 왼쪽 **대시보드**에서 **플레이 시간**, **최근 실행**, **최근 추가**를 선택하세요. 게임을 검색한 뒤 항목을 누르면 상세 정보와 백업 메뉴가 열립니다. 다시 연결하거나 **F5**를 누르면 기록이 갱신됩니다.
- 플레이 시간은 현재 설치된 게임 중 RetroArch에 기록이 있는 게임만 합산합니다. 실행 횟수는 카드 기록과 이 PC에서 확인한 변화로 집계한 **최소 횟수**입니다. 상단 **최다 실행**에서 가장 많이 실행한 게임을 확인할 수 있습니다.
- 최근 실행은 게임기의 최근 목록을 먼저 보여줍니다. 최근 추가는 카드에서 파일이 생성된 날짜를 기준으로 하므로 복원한 게임도 포함됩니다. 자세한 내용은 **집계 기준**을 확인하세요.

<details>
<summary>화면 보기 · 대시보드</summary>

![대시보드의 게임별 플레이 시간 순위와 최근 실행 정보](docs/screenshots/ko-dashboard.png)

</details>

### 2. 게임을 PC에 백업하고 공간 확보하기

- 게임 표지를 클릭해 포함된 파일을 확인하세요. **목록에 없는 저장 데이터는 백업되지 않습니다.** 따로 저장한 파일은 직접 보관하세요.
- 게임을 카드에도 남겨 두려면 **PC에 백업**을 누르세요. 기본 저장 위치는 `%USERPROFILE%\TRIMUI Backups`입니다. **PC 라이브러리 → 폴더 관리 → 폴더 변경**에서 새 경로를 선택하고 **설정 저장**을 누르세요.
- 공간을 확보하려면 **백업 후 게임기에서 제거**를 선택하고 확인하세요. 앱이 원본과 PC 사본의 SHA-256 해시가 일치하는지 확인한 뒤 기기에서 제거합니다. 다른 게임과 공유하는 파일은 카드에 남습니다.
- PC에 따로 보관한 세이브 파일을 불러오려면 **저장 데이터 가져오기**를 누르고 저장 위치를 확인하세요.

<details>
<summary>화면 보기 · 예시 게임의 백업 대상 파일과 제거 옵션</summary>

![예시 게임의 백업 대상 파일과 제거 옵션](docs/screenshots/ko-backup.png)

</details>

### 3. 새 게임 추가와 백업 복원

- **게임 목록 → 게임 추가**에서 기종을 고르면 지원하는 확장자가 표시됩니다. 게임 파일을 선택하면 해당 기종에 맞춰 백그라운드에서 자동으로 검사합니다. 표지 이미지는 선택 사항입니다.
- **형식 검사 통과**가 표시되면 경로를 확인하고 **게임기에 복사**를 누르세요. **주의 필요**일 때는 해당 기종에 맞는 파일임을 확신할 때만 **그래도 복사**를 선택하세요. **복사 불가**라면 안내에 따라 문제를 해결하고 **다시 검사**를 누르세요.
- CUE를 지원하는 기종에서 여러 트랙을 복사하려면 `.cue` 파일을 선택하세요. 앱이 참조된 `.bin` 파일도 함께 복사합니다. 실제 실행 여부는 에뮬레이터와 BIOS에 따라 달라지므로 게임기에서 확인하세요.
- **PC 라이브러리**에서 원하는 날짜의 백업을 선택하고 **게임과 저장 데이터 복원**을 누르세요. 원래 경로에 동일한 게임 파일이 있으면 **저장 데이터만 복원**할 수 있습니다. 기존 세이브를 교체할 때는 앱이 먼저 현재 게임을 PC에 백업합니다.
- 전송 중에는 연결을 유지하세요. 완료 후 Windows에서 드라이브를 안전하게 제거하세요. 변경 사항이 보이지 않으면 게임기에서 게임 목록을 새로 고치세요.

<details>
<summary>화면 보기 · 형식 검사 통과와 기종 불일치</summary>

![게임 추가 화면에서 형식 검사를 통과한 예시](docs/screenshots/ko-install.png)

![GBA를 선택했지만 ZIP에 GB 게임만 있어 복사가 차단된 예시](docs/screenshots/ko-check.png)

</details>

<details>
<summary>화면 보기 · 게임과 저장 데이터 복원</summary>

![게임과 저장 데이터 복원 화면](docs/screenshots/ko-restore.png)

</details>

### 4. 게임기와 PC 앱 가이드

왼쪽 **사용 가이드**에서 **게임기** 또는 **PC 앱** 탭을 선택하세요. 두 가이드 모두 게임기나 인터넷 연결 없이 앱에서 선택한 언어로 읽을 수 있습니다.

- **게임기** 탭에서는 본체 조작과 설정, 게임 저장 방법을 확인하세요. **버튼과 단자**에서 그림 속 버튼을 누르면 기능이 표시됩니다. 순정 펌웨어를 기준으로 하며 **CrossMix 단축키**에는 적용 버전이 표시됩니다.
- **PC 앱** 탭에서는 게임 추가, 백업 후 공간 확보, 게임과 저장 데이터 복원 등을 단계별로 안내합니다. 본문 아래 버튼으로 관련 화면을 열 수 있습니다.
- 게임 목록, 에뮬레이터, 대시보드, PC 라이브러리 화면에서 **F1**을 누르면 해당 화면의 앱 가이드가 열립니다.
- **Ctrl+F**로 현재 탭의 제목과 본문을 검색하세요. **이전**과 **다음**으로 결과를 넘길 수 있습니다. 탭을 바꿨다가 돌아오면 검색어와 읽던 위치가 유지됩니다.
- **크게 보기**를 누르면 PC 앱의 실행 화면이나 게임기 조작 그림이 열립니다. 민트색 테두리가 조작할 위치입니다. **Ctrl+1**로 원본 크기로 보고, **Ctrl+0**으로 창에 맞추세요. **Esc**로 가이드에 돌아옵니다.

<details>
<summary>화면 보기 · 게임기 사용 가이드</summary>

![본체 그림에서 MENU 버튼의 기능을 확인하는 화면](docs/screenshots/ko-guide.png)

</details>

<details>
<summary>화면 보기 · PC 앱 사용 가이드</summary>

![PC 앱 가이드의 백업 후 공간 확보 절차와 게임 목록 바로가기](docs/screenshots/ko-app-guide.png)

</details>

### 5. 관리 도구

새 게임을 추가할 때 공간이 부족하면 **공간 확보**를 누르세요. 선택한 게임을 PC에 백업하고 검증한 뒤 카드에서 제거합니다. 원래 창으로 돌아오면 설치 검사가 다시 실행됩니다. 결과를 확인하고 복사를 누르세요.

![관리 도구](docs/screenshots/ko-tools.png)

<details>
<summary>즐겨찾기와 게임 메모</summary>

‘게임 목록’에서 ‘전체 게임’을 눌러 즐겨찾기, 최근 플레이한 게임, 클리어한 게임이나 컬렉션을 골라 보세요.

1. **기록 남기기**  게임을 눌러 ‘게임 메모’를 여세요. 표시 이름, 별점, 클리어 여부와 진도를 입력한 뒤 ‘PC에 저장’을 누르세요.
2. **즐겨찾기 구분하기**  목록에는 게임기와 PC에서 별을 표시한 게임이 함께 나옵니다. 메모에서 PC의 별을 해제해도 게임기의 즐겨찾기는 유지됩니다.
3. **컬렉션 만들기**  ‘관리 도구’의 ‘내 컬렉션’에서 ‘새 컬렉션’을 누르세요. 이름을 정하고 게임을 여러 개 선택한 뒤 ‘PC에 저장’을 누르세요.
4. **플레이 변화 보기**  ‘대시보드’의 ‘기간별 통계’에서 기간을 선택하세요. 이 PC에서 처음 집계한 이후 플레이 시간과 실행 횟수가 얼마나 늘었는지 보여 줍니다.

통계의 날짜는 PC에서 변화를 확인한 날입니다. 실제로 게임을 한 날과 다를 수 있습니다. 표시 이름을 바꿔도 원본 파일명은 유지됩니다.

![내 컬렉션](docs/screenshots/ko-collections.png)

![게임 메모](docs/screenshots/ko-notes.png)

</details>

<details>
<summary>빠진 표지 채우기</summary>

‘관리 도구’의 ‘표지 찾기’를 열면 카드에서 이름이 비슷한 이미지를 먼저 찾습니다. 게임 상세 화면에서도 시작할 수 있습니다.

1. **후보 확인**  게임을 눌러 미리보기를 확인하세요. ‘PC에서 선택’으로 직접 고른 이미지도 사용할 수 있습니다.
2. **인터넷 검색**  기종과 이미지 종류를 고르고 ‘Libretro 검색’을 누르세요. GitHub에서 목록을 받아 비교하고 미리 보거나 저장할 때 이미지를 내려받습니다.
3. **버전과 표지 선택**  후보가 여러 장이면 미리보기 아래에서 고르세요. 게임의 지역과 버전을 확인하고 개별 항목이나 표시된 후보 전체를 선택하세요.
4. **카드에 저장**  ‘선택한 표지 저장’을 누르고 파일 목록을 확인하세요. 기존 파일은 보존하고 새 표지를 PNG로 추가합니다.

이미지는 최대 12 MiB, 3,200만 화소까지 열 수 있습니다. 저장할 때 원본 비율을 유지하며 최대 540 × 400으로 줄입니다.

![표지 찾기](docs/screenshots/ko-art.png)

</details>

<details>
<summary>저장 공간과 카드 이전</summary>

‘관리 도구’에서 ‘저장 공간 관리’를 여세요. 용량을 확보하거나 파일을 점검하고, 더 큰 SD 카드로 옮길 수 있습니다.

1. **공간 확보**  게임을 선택해 확보 예상 용량을 보고 ‘백업 목록 확인’을 누르세요. 승인하면 PC 백업을 검증한 뒤 기기에서 제거합니다. 즐겨찾기는 후보에서 제외하며 공유 파일은 남겨 둡니다.
2. **라이브러리 진단**  ‘검사 시작’을 누르면 중복 파일, ZIP 손상, 디스크 연결 오류와 빠진 표지 등을 확인합니다. 같은 게임이라도 세이브가 다를 수 있으니 결과를 살펴보세요.
3. **SD 카드 이전**  새 카드의 비어 있는 최상위 폴더나 PC의 빈 폴더를 선택하세요. 출발지와 목적지를 확인하고 ‘복사 및 검증’을 누르세요.

카드 이전은 숨김 파일과 설정을 포함한 파일 복사입니다. 원본을 보존하며 포맷이나 파티션 복제는 하지 않습니다. 새 카드를 게임기에서 확인할 때까지 원본을 보관하세요.

![저장 공간 관리](docs/screenshots/ko-storage.png)

</details>

<details>
<summary>세이브 이력과 복원</summary>

‘관리 도구’의 ‘세이브 이력’에서는 게임과 연결된 저장 파일을 PC에 버전별로 보관할 수 있습니다.

1. **카드별 자동 백업**  이 카드를 연결할 때 변경된 세이브를 백업하도록 설정하세요. 지금 상태도 남기려면 ‘지금 백업’을 누르세요. 다른 카드는 따로 설정해야 합니다.
2. **이전 버전 복원**  게임이나 파일 이름으로 검색하고 날짜와 슬롯을 확인하세요. ‘저장 데이터만 복원’은 설치된 게임 파일의 해시가 같고 기존 슬롯도 일치할 때 사용할 수 있습니다.
3. **PC에 따로 보관**  공유 세이브는 ‘파일로 내보내기’로만 꺼낼 수 있습니다. 기존 파일과 겹치지 않도록 PC에서 새 이름을 지정하세요.

게임 파일도 보관하려면 게임 상세 화면에서 ‘PC에 백업’을 사용하세요. 백업 폴더를 바꾼 경우 원래 폴더를 다시 선택하면 이전 이력을 볼 수 있습니다.

![세이브 이력](docs/screenshots/ko-saves.png)

</details>

<details>
<summary>게임기 펌웨어 확인</summary>

‘관리 도구 → 기기와 펌웨어’에서 TG5040의 공식 펌웨어 버전을 확인하세요. SD 카드를 연결했다면 남은 용량도 표시됩니다.

1. **기종 확인**  게임기의 설정 → 기기 정보에서 모델명과 펌웨어 버전을 확인하세요. TRIMUI SMART PRO (TG5040)가 맞을 때만 확인란을 선택하세요.
2. **버전 비교**  1.1.1처럼 숫자 세 개를 점으로 구분해 입력하고 ‘최신 버전 확인’을 누르세요. 입력란을 비워 두면 공식 최신 버전만 표시됩니다.
3. **변경 내역 읽기**  ‘변경 내역’에서 개선 사항을 읽고 ‘공식 다운로드’에서 모델과 파일을 다시 확인하세요. 앱은 게임기에 펌웨어를 설치하지 않습니다.

SD 카드만으로는 설치된 버전을 확인할 수 없습니다. 펌웨어 1.1.0부터는 게임을 추가한 기종의 목록만 새로 고칠 수 있습니다.

![기기와 펌웨어](docs/screenshots/ko-device.png)

</details>

<details>
<summary>Wi-Fi로 파일 전송</summary>

같은 Wi-Fi에서 게임과 세이브를 주고받는 실험 기능입니다. 게임기의 SSH 지원과 별개로 SFTP 서비스와 비밀번호 로그인이 필요합니다.

1. **연결 준비**  게임을 종료하고 USB 저장 모드를 끄세요. ‘관리 도구 → Wi-Fi 전송’에서 게임기의 사설 IPv4 주소와 포트를 입력하고 ‘호스트 키 확인’을 누르세요.
2. **호스트 키 확인**  게임기 설정이나 신뢰할 수 있는 관리자가 알려 준 SSH 키 지문과 화면의 SHA-256 지문을 비교하세요. 확인할 수 없다면 연결을 끊으세요. 일치할 때만 로그인하세요.
3. **파일 하나 복사**  폴더를 두 번 클릭하세요. Roms에서 해당 기종을 열거나 세이브 폴더를 선택한 뒤 PC 또는 게임기로 복사하세요. 기존 파일은 덮어쓰지 않습니다.
4. **세이브 동기화**  세이브 폴더에서 ‘세이브 동기화’를 누르고 PC 폴더를 선택하세요. 목록을 검토하고 누락된 파일만 양쪽에 복사하세요. 내용이 다른 동명 파일과 하위 폴더는 건너뜁니다.

로그인 정보는 저장되지 않습니다. /mnt/SDCARD에 접근할 수 없거나 여러 파일로 구성된 게임과 전체 백업을 옮길 때는 USB를 이용하세요.

![Wi-Fi 전송](docs/screenshots/ko-wifi.png)

</details>

[↑ 맨 위로](#trimui-smart-pro-manager)

---

## English

**v1.7.4** · After an install or restore, the app checks whether the handheld lists each game. Use **Repair list** to select missing games. The app saves and verifies a backup of the original list on your PC before adding only the games you selected.

<details>
<summary>PC library · Sync · BIOS · Wi-Fi transfer</summary>

Organize games on your PC while the handheld is disconnected. Plug it in to transfer just the games you choose.

**PC library**  The current backup path appears at the top. Select **Open folder** to view it in File Explorer or **Manage folders** to set up your library.

- **Backup folder**  Select **Change folder** to choose a destination or **Use default** to return to the original path. Existing backups stay where they are.
- **Game files on this PC**  Choose a system or use automatic detection. Select **Add files** or **Add folder**, or drag items into the list. **Remove from list only** leaves the originals untouched.

Adding a game links to the original file without creating a backup. Keep game files and backups in separate folders, neither inside the other. Select **Save settings**. To see older backups, switch back to their folder and save your settings. Open any game in the library to edit its cover or notes.

![Manage folders](docs/screenshots/en-folders.png)

**Sync**

1. Connect the card and open **Sync** in the sidebar. Check games individually or click **PC sync** to add the visible **PC only** and **Device only** entries to your selection. This button only selects games.
2. `SD → PC` backs up the game and its detected saves. `PC → SD` installs a game or restores a backup. Sync never removes games.
3. If you see **Saves differ**, select the row and choose the direction. Before replacing a save on the card, the app backs up the current game and saves to the PC.
4. Filters can hide selected games without clearing them. Check free space on both drives. Click **Review changes** to review the full list, then **Apply selection** to start transferring.

![Sync](docs/screenshots/en-sync.png)

**Add multiple games**  Drop files or folders onto Games, or use … → Add multiple games. Choose a system for uncertain matches and check the results and total space required. Games that need no further review are preselected. Uncheck any you want to skip.

**Verify backups**  Open PC library → … → Verify backups to recheck copies against their SHA-256 hashes without the card. Look for missing or damaged files and check the date of the last scan.

**Suggest games**

In **Free up space**, use **Suggest games** to find older games that cover the space you need. You can enable **Finished first**. Suggestions skip favorites and games played in the last 30 days. **+ Date unavailable** includes games with no recorded play date. You may have played them, so review the list before approving backup and removal.

**Tools → Game ID & BIOS**  Use “Choose game file” to see the title and ID stored in a PSP ISO or CSO without a catalogue. To compare checksums, choose a system and use “Download catalogue” for Libretro or “Import DAT” for a DAT or XML file. For PSP ISOs and CSOs, select “Verify checksum”. Other games are checked automatically when a catalogue is available. A missing match doesn’t mean the file is damaged. The BIOS tab lists required files and paths. In Find missing covers, select All systems to search across platforms. Preview uncertain matches before selecting them.

PPSSPP · PSP games don’t need a separate BIOS. The read-only BIOS check needs a connected card and covers supported cores. Test the game on the handheld to confirm it runs.

![Tools → Game ID & BIOS](docs/screenshots/en-bios.png)

**Tools → Game lists**  Choose a system and edit display names or import them from `gamelist.xml`. Only existing stock `cache7` entries change. The app backs up the original cache to your PC. Refreshing the list on the handheld may reset names. Export play history to CSV or HTML and share collections as JSON.

![Tools → Game lists](docs/screenshots/en-lists.png)

**Repair the handheld’s game list**  After copying games, the app checks whether they appear in the list. Open Tools → Game lists → Repair list, choose a system and select the missing games. Click Add selected games, then Add to list. The app backs up the original list to your PC first. If repair is unavailable, choose Game → MENU → Refresh Roms on the handheld.

![Repair the handheld’s game list](docs/screenshots/en-repair.png)

**[Wi-Fi transfer · mDNS](docs/screenshots/en-wifi.png)**  Find handhelds lists devices advertising via mDNS on the same Wi-Fi. If yours is missing, enter its IP address. Remember the address and fingerprint to reconnect next time you open this window. Verify the fingerprint and sign in each time. After SFTP login, open Device status for readings every 3 seconds. A dash (—) means no reading is available.

Use `A− / A+` in **User guide** or **Tools** to adjust the text size. Both screens remember your choice the next time you open the app.

</details>

[Download TRIMUI Manager for Windows x64](https://github.com/poplar0713/trimui-smart-pro-manager/releases/latest/download/TRIMUI-Manager.exe) to manage games and saves on your Smart Pro from your PC.

Run `TRIMUI-Manager.exe` directly. No installation or Python required. Select **English** from the menu at the bottom left, initially labeled **한국어**.

> **Existing Windows users** · In the reissued v1.7.3, select **Check for updates**. An EXE downloaded before the repository was renamed cannot check for updates. Finish any transfers, close the app and replace that EXE once using the link above.

<details>
<summary>Check for and install updates · View screenshot</summary>

- The Windows app checks for updates at startup by default. Select **Updates** beside the version number in the sidebar to turn off automatic checks or select **Check for updates** at any time.
- If a new version is available, finish any game file transfers and select **Update and restart**. The app downloads the EXE and verifies its SHA-256 against GitHub Releases. If it matches, the app replaces the current EXE and restarts.
- No games or saves are uploaded. The handheld’s firmware stays unchanged. If an update fails, download the latest EXE from the link above.

![App version and automatic startup check in the update window](docs/screenshots/en-update.png)

</details>

<a name="macos-en"></a>

**[⬇ Download the macOS DMG · Apple Silicon · v1.7.4](https://github.com/poplar0713/trimui-smart-pro-manager/releases/download/v1.7.4/TRIMUI-Manager-macOS-arm64.dmg)**

Runs on Mac computers with Apple silicon (M1 or later) and macOS 26 or later. Intel-based Mac computers aren’t supported.

<details>
<summary>First launch on a Mac · Permissions · Updates</summary>

The Mac version isn’t notarized by Apple, so you need to allow it to open once.

1. Open the DMG and drag **TRIMUI Manager** to the **Applications** folder. Open the app from Applications, not from the DMG.
2. If a warning says the app can’t be opened, select **Done**.
3. Right away, open **System Settings → Privacy & Security**, scroll down to **Security** and select **Open Anyway**. Enter your password and select **Open Anyway** again. From then on, the app opens directly.
4. If macOS only says the app is damaged and **Open Anyway** doesn’t appear, make sure you downloaded it from this repository’s Releases. Then run the following command in Terminal and open the app again.

```
xattr -dr com.apple.quarantine "/Applications/TRIMUI Manager.app"
```

**Permissions**  When the app first reads the SD card, macOS asks for access to files on a removable volume. Select **Allow**. Also allow local network access when you search for the handheld for Wi-Fi transfers. If you selected Don’t Allow, turn on TRIMUI Manager under **Files & Folders** and **Local Network** in **System Settings → Privacy & Security**.

**SD card**  The app finds the card when you connect it. If it doesn’t, select **Select drive** and choose the card’s root folder in the Finder sidebar. Eject the card in Finder (⏏) before you unplug it.

**Hidden files**  Copying files to the card in Finder can add hidden files whose names start with `._`. Files transferred with the app don’t get them. If such entries appear on the handheld, run `dot_clean -m /Volumes/CARD_NAME` in Terminal.

**Updates**  The Mac app checks for new versions at startup, but it doesn’t install them. When a new version is out, download the DMG from the link above and replace the app in Applications. Your settings and backups (by default in `TRIMUI Backups` in your home folder) stay as they are. You may need steps 2 and 3 again the first time you open the new version.

</details>

### 1. Connect your Smart Pro

- Close any running game. Enable USB storage on your Smart Pro or insert its microSD card into a reader. If the app doesn’t detect the card automatically, click **Select drive** and choose the card’s root folder. It must contain `Roms`, `Emus` and at least one of `RetroArch` or `Imgs`.
- Check free space in the sidebar. In **Games**, search by title or filename, filter by system, or sort by **Largest first**.

![Games with covers and available storage](docs/screenshots/en-library.png)

<sub>Games and paths shown are examples.</sub>

#### Find games by emulator

- Open **Emulators → By emulator** and select a tile to see the games that use that emulator by default. If several systems share an emulator, choose **By system** to browse them separately.
- Select **ⓘ** on a tile or in a game’s details to learn which games the system runs. You’ll also see the default launcher, other launch options, game folder and file types.
- Groups follow the card’s default settings. Individual games can use different launch options. Games from the `Best` folder appear in a separate collection.

<details>
<summary>View screenshots · Emulators and system details</summary>

![Emulators with their systems and game counts](docs/screenshots/en-emulators.png)

![Game Boy Advance and its default emulator, mGBA](docs/screenshots/en-emulator-info.png)

</details>

#### Check your play history

- Open **Dashboard** and choose **Play time**, **Recently played** or **Recently added**. Search for a game and select it to see details and backup options. Reconnect the card or press **F5** to refresh.
- Play time covers installed games with RetroArch logs. Launch counts are **minimums** based on card records and changes observed on this PC. The **Most launches** summary shows which game you started most often.
- Recently played shows the console’s own list first. Recently added uses file creation dates on the card, so restored games can appear here too. Select **How it works** for details.

<details>
<summary>View screenshot · Dashboard</summary>

![Dashboard with play time rankings and the last game played](docs/screenshots/en-dashboard.png)

</details>

### 2. Back up a game or free up space

- Click a game to review its files. **Only listed saves are included.** Back up any others separately.
- **Back up to PC** keeps the game on the card. The default destination is `%USERPROFILE%\TRIMUI Backups`. To change it, go to **PC library → Manage folders → Change folder**, choose a location and select **Save settings**.
- To free up space, choose **Back up and remove from device**. The app verifies the copy using SHA-256 before removing files. Shared files stay on the card.
- To load a separate save file from your PC, choose **Import a save** and check the destination.

<details>
<summary>Show screenshot · Files included in the backup and options for removing the game</summary>

![Files included in the backup and options for removing the game](docs/screenshots/en-backup.png)

</details>

### 3. Add or restore a game

- Open **Games → Add game** and select a system to see the supported extensions. Choose a game file to start an automatic background check for that system. You can also add a cover.
- If you see **Format checks passed**, confirm the path and select **Copy to device**. For **Needs review**, select **Copy anyway** only if you’re sure the game is for this system. For **Cannot copy**, fix the issue and select **Recheck**.
- For multi-track games on systems that support CUE, select the `.cue` file to include the `.bin` files it references. Even after a file passes, test the game on your handheld. Playability depends on the emulator and BIOS.
- In **PC library**, select a backup and click **Restore game and saves**. If the same ROM is still in its original location, you can choose **Restore saves only**. Before replacing a save, the app backs up the current game to your PC.
- Keep the device connected until the transfer finishes. Safely eject the drive in Windows, then refresh the game list on your Smart Pro if needed.

<details>
<summary>View screenshots · Format checks passed and system mismatch</summary>

![A game passes the format checks in Add game](docs/screenshots/en-install.png)

![Copy blocked because GBA is selected but the ZIP contains only a GB game](docs/screenshots/en-check.png)

</details>

<details>
<summary>Show screenshot · Restore a game and its saves</summary>

![Restore a game and its saves](docs/screenshots/en-restore.png)

</details>

### 4. Handheld and PC app guides

Open **User guide** and choose **Handheld** or **PC app**. Both guides work offline in your selected language, even when the handheld is disconnected.

- **Handheld** covers controls, settings and saves. In **Buttons and ports**, select a button on the diagram to see what it does. The guide covers stock firmware. For CrossMix-OS, check the version under **CrossMix shortcuts**.
- **PC app** walks you through adding games, freeing up space with backups and restoring games and saves. The button below each topic opens the relevant screen.
- Press **F1** in Games, Emulators, Dashboard or PC library to open help for that screen.
- Press **Ctrl+F** to search titles and instructions in the current tab. Use **Previous** and **Next** to browse matches. Each tab remembers your search and reading position when you switch.
- Select **Enlarge** to see the full app screenshot or handheld diagram. The mint outline marks the control. Press **Ctrl+1** for actual size, **Ctrl+0** to fit the window and **Esc** to return.

<details>
<summary>View screenshot · Handheld guide</summary>

![Interactive Smart Pro diagram showing what the MENU button does](docs/screenshots/en-guide.png)

</details>

<details>
<summary>View screenshot · PC app guide</summary>

![PC app guide showing how to free up space and where to open Games](docs/screenshots/en-app-guide.png)

</details>

<a name="manager-tools"></a>

### 5. Tools

If a new game won’t fit, choose **Free up space**. The app backs up the games you select to your PC, verifies the copies and removes those games from the card. It rechecks the new game when you return. Review the result and confirm the copy.

![Tools](docs/screenshots/en-tools.png)

<details>
<summary>Favorites and notes</summary>

In Games, open All games to filter by favorites, recent activity, completed games or a collection.

1. **Keep notes**  Select a game and open Game notes. Enter a display name, rating, completion status or progress notes, then choose Save on PC.
2. **Check your stars**  Favorites includes stars from both the handheld and this PC. Clearing a PC star in Game notes leaves the handheld’s favorites intact.
3. **Make a collection**  In Tools, open My collections and select New collection. Name the list, check several games and choose Save on PC.
4. **Review your progress**  Open Trends in Dashboard and choose a period. It shows increases in play time and launches since the first scan on this PC.

Dates show when the PC detected changes. You may have played earlier. A display name leaves the original filename intact.

![My collections](docs/screenshots/en-collections.png)

![Game notes](docs/screenshots/en-notes.png)

</details>

<details>
<summary>Fill in missing covers</summary>

Open Find artwork in Tools to look for similar filenames on the card first. You can also start from a game’s details.

1. **Preview a match**  Select a game to see its suggested cover. Choose from PC lets you pick your own image.
2. **Search online**  Choose a system and image type, then select Search Libretro. The app fetches an index from GitHub and downloads images when you preview or save them.
3. **Check the edition**  If you have several options, use the menu below the preview. Check the region and edition, then select individual covers or all visible matches.
4. **Add covers to the card**  Choose Save selected and review the files. The app adds PNG images and keeps existing files intact.

Images can be up to 12 MiB and 32 megapixels. Saved covers fit within 540 × 400 pixels and keep their proportions.

![Find artwork](docs/screenshots/en-art.png)

</details>

<details>
<summary>Space and card copies</summary>

Open Storage in Tools to free up space, inspect files or move to a larger SD card.

1. **Free up space**  Select games, check the estimated gain and choose Review selection. Once approved, PC backups are verified before removal from the handheld. Favorites stay off the list and shared files stay on the card.
2. **Check the library**  In Library check, select Run check to find duplicates, damaged ZIP files, broken disc links and missing covers. Check the results carefully. Identical games may have different saves.
3. **Copy the SD card**  Choose the empty root of a new card or an empty folder on your PC. Check the source and destination, then select Copy and verify.

The copy includes hidden files and settings. It preserves the source, skips formatting and leaves partitions unchanged. Keep the original until you have tested the new card on the handheld.

![Storage](docs/screenshots/en-storage.png)

</details>

<details>
<summary>Save history</summary>

Open Save history in Tools to keep versions of files linked to your games in the PC backup folder.

1. **Enable backups for this card**  Turn on backups of changed saves when this card connects. Use Back up now to capture your current saves. Enable the setting separately for each card.
2. **Restore an earlier version**  Search by game or filename and check the date and slot. To use “Restore saves only”, the installed game file must have the same hash and the original slot must still exist.
3. **Keep a separate PC copy**  Shared saves are available through Export file only. Choose a new filename on your PC to keep existing files intact.

To keep the game itself, choose Back up to PC in the game details. If you change the backup folder, select the old folder again to see its history.

![Save history](docs/screenshots/en-saves.png)

</details>

<details>
<summary>Check handheld firmware</summary>

Open Tools → Device & firmware to check the official release for the TG5040. If a card is connected, its free space is shown here too.

1. **Confirm the model**  On the handheld, open Settings → Device information. Check the box in the app only if your model is a TRIMUI SMART PRO (TG5040).
2. **Compare versions**  Enter the three version numbers separated by dots, such as 1.1.1, then choose Check firmware. Leave the field blank to see just the latest official version.
3. **Read the release notes**  Read what changed and check the model and files on the official downloads page. The app never installs firmware on your handheld.

The SD card alone cannot identify the installed version. Firmware 1.1.0 and later lets you refresh only the platform where you added games.

![Device & firmware](docs/screenshots/en-device.png)

</details>

<details>
<summary>Transfer over Wi-Fi</summary>

This experimental feature connects devices on the same Wi-Fi. The handheld needs SFTP and password login. Support for SSH alone may not include SFTP.

1. **Prepare to connect**  Exit the game and USB storage mode. In Tools → Wi-Fi transfer, enter the handheld’s private IPv4 address and port. Select Show host key.
2. **Verify the host key**  Compare the SHA-256 fingerprint with one from the handheld’s SSH settings or a trusted administrator. Disconnect if you cannot verify it. Sign in only if it matches.
3. **Copy one file**  Double-click folders to open a platform under Roms or a save folder. Copy a file to the PC or handheld. Existing files are never overwritten.
4. **Sync saves**  In a save folder, select Sync saves and choose a folder on the PC. Review the list and copy missing files in both directions. Subfolders and conflicting saves are skipped.

Login details are never saved. Use USB for multi-file games, full backups or when /mnt/SDCARD is inaccessible.

![Wi-Fi transfer](docs/screenshots/en-wifi.png)

</details>

[↑ Back to top](#trimui-smart-pro-manager)

---

## 简体中文

**v1.7.4** · 安装或恢复游戏后，应用会检查游戏是否已出现在掌机列表中。在「修复列表」中选择遗漏的游戏。应用会先将原列表备份到电脑并校验备份，然后只添加你选中的游戏。

<details>
<summary>电脑游戏库 · 同步 · BIOS · Wi-Fi 传输</summary>

未连接掌机时也能在电脑上整理游戏。连接后只需传输选中的游戏。

**电脑游戏库**  顶部显示当前备份路径。点击「打开文件夹」可在资源管理器中查看，点击「管理文件夹」可设置游戏库。

- **备份文件夹**  点击「更改文件夹」选择保存位置，或点击「恢复默认」恢复默认路径。已有备份仍保留在原文件夹中。
- **电脑上的游戏文件**  选择平台或使用自动识别。点击「添加文件」或「添加文件夹」，也可以直接拖入列表。「仅从列表移除」不会删除原文件。

请将备份和游戏原文件放在两个互不包含的文件夹中，然后点击「保存设置」。打开游戏即可编辑封面和笔记。添加游戏只会记录原文件的位置，不会创建备份。找不到旧备份时，请重新选择原备份文件夹并点击「保存设置」。

![管理文件夹](docs/screenshots/zh-folders.png)

**同步**

1. 连接存储卡，打开侧栏的「同步」。可以逐项勾选，也可以点击「与电脑同步」，将当前显示的「仅电脑」和「仅掌机」条目加入已选项。此时尚未传输。
2. `SD → PC` 将游戏和检测到的存档备份到电脑。`PC → SD` 安装游戏或恢复备份。同步不会删除游戏。
3. 看到「存档不同」时，请选中该行并手动指定方向。替换卡上的存档前，应用会先将当前游戏和存档备份到电脑。
4. 筛选后，隐藏的已选项仍会保留。请检查电脑和卡上的可用空间，点击「确认更改」核对完整列表，最后点击「执行所选操作」开始传输。

![同步](docs/screenshots/zh-sync.png)

**批量添加游戏**  将文件或文件夹拖入“游戏库”，或选择“⋯ → 批量添加游戏”。手动指定无法确定的平台，然后检查结果和所需总空间。首次检查后，无需进一步确认的游戏会自动勾选。请取消勾选不想安装的游戏。

**验证备份**  无需连接存储卡，打开“电脑游戏库 → ⋯ → 验证备份”即可重新比对 SHA-256。查看缺失或损坏的文件及上次检查日期。

**推荐清理**

在「腾出空间」中点击「推荐清理」，根据所需空间选择较久没玩的游戏。可开启「优先已通关」。收藏的游戏和最近 30 天玩过的游戏不在推荐之列。勾选「+ 无日期记录」可包含没有游玩日期的游戏。没有日期并不代表从未玩过，确认备份并移除前请仔细核对。

**管理工具 → 游戏识别与 BIOS 检查**  点击“选择游戏文件”选择 PSP 的 ISO 或 CSO 文件，无需目录即可查看文件中的游戏名称和 ID。要比对校验和，请先选择平台，再点击“下载目录”获取 Libretro 目录，或用“导入 DAT”导入 DAT 或 XML 文件。对于 PSP 的 ISO 和 CSO 文件，请点击“核对校验和”。有目录时，其他游戏会自动比对。未找到匹配项并不代表文件损坏。BIOS 页列出所需文件和路径。查找封面时选择“全部平台”即可批量搜索。不确定的结果请先预览再选择。

PPSSPP · PSP 游戏无需额外的 BIOS 文件。BIOS 检查需要连接存储卡，只读取受支持核心的相关文件。请在掌机上试运行游戏。

![管理工具 → 游戏识别与 BIOS 检查](docs/screenshots/zh-bios.png)

**管理工具 → 游戏列表**  选择平台后可编辑显示名称或从 `gamelist.xml` 导入。仅修改原厂 `cache7` 中已有的条目，原缓存会备份到电脑。在掌机上刷新列表可能会重置名称。可将游玩记录导出为 CSV 或 HTML，并用 JSON 分享合集。

![管理工具 → 游戏列表](docs/screenshots/zh-lists.png)

**修复掌机游戏列表**  复制游戏后，应用会自动检查游戏是否已列入列表。打开“管理工具 → 游戏列表 → 修复列表”，选择平台并勾选遗漏的游戏，点击“添加所选游戏”，再点击“添加到列表”。应用会先将原列表备份到电脑。如果不支持修复，请在掌机上选择 Game → MENU → Refresh Roms。

![修复掌机游戏列表](docs/screenshots/zh-repair.png)

**[Wi-Fi 传输 · mDNS](docs/screenshots/zh-wifi.png)**  “查找掌机”会列出同一 Wi-Fi 下通过 mDNS 广播的设备。若找不到，请输入 IP 地址。记住地址和密钥指纹后，下次打开此窗口时会尝试重新连接。每次都要核对指纹并手动登录。通过 SFTP 登录后，打开“设备状态”即可查看每 3 秒更新一次的数据。— 表示无可用数据。

在**使用指南**或**管理工具**中，点击 `A− / A+` 调整字号。两个页面共用此设置，下次打开时仍然有效。

</details>

[下载 Windows x64 版（单个 EXE）](https://github.com/poplar0713/trimui-smart-pro-manager/releases/latest/download/TRIMUI-Manager.exe)，在电脑上管理 TRIMUI Smart Pro 的游戏和存档。

无需安装，也无需 Python。双击 `TRIMUI-Manager.exe`，在左下角的「한국어」菜单中选择「简体中文」。

> **Windows 用户请注意** · 如果使用的是重新发布的 v1.7.3，请在应用中点击「检查更新」。仓库更名前下载的 EXE 无法检查更新。请等文件传输结束后关闭应用，用上方链接下载的 EXE 替换旧文件一次即可。

<details>
<summary>检查并安装更新 · 查看截图</summary>

- Windows 应用默认在启动时自动检查更新。点击左侧版本号旁的「更新」，可关闭自动检查，或点击「检查更新」手动查询。
- 如果有新版本，请先等游戏文件传输完毕，再点击「更新并重启应用」。应用会下载新 EXE，并将其 SHA-256 与 GitHub Releases 上的值进行比对。验证通过后，应用会替换原 EXE 并重新启动。
- 更新时不会上传游戏或存档，也不会更改掌机固件。若更新失败，可通过上方链接手动下载最新版 EXE。

![更新窗口中的应用版本和启动时自动检查更新选项](docs/screenshots/zh-update.png)

</details>

<a name="macos-zh"></a>

**[⬇ 下载 macOS 版 DMG · Apple Silicon · v1.7.4](https://github.com/poplar0713/trimui-smart-pro-manager/releases/download/v1.7.4/TRIMUI-Manager-macOS-arm64.dmg)**

适用于搭载 Apple 芯片（M1 或更新）且运行 macOS 26 或更高版本的 Mac。不支持搭载 Intel 处理器的 Mac。

<details>
<summary>在 Mac 上首次打开 · 权限 · 更新</summary>

Mac 版未经过 Apple 公证，首次打开时需要手动允许一次。

1. 打开 DMG，将 **TRIMUI Manager** 拖到 **应用程序** 文件夹。请从“应用程序”文件夹打开，不要直接在 DMG 中运行。
2. 如果出现无法打开应用的警告，请点按 **完成**。
3. 随后打开 **系统设置 → 隐私与安全性**，向下滚动到 **安全性**，点按 **仍要打开**。输入密码后再次点按 **仍要打开** 即可运行。之后可以直接打开。
4. 如果只提示应用已损坏，且没有出现 **仍要打开**，请确认文件来自本仓库的 Releases，然后在“终端”中运行以下命令并重新打开应用。

```
xattr -dr com.apple.quarantine "/Applications/TRIMUI Manager.app"
```

**权限**  应用首次读取 SD 卡时，系统会询问是否允许访问可移除宗卷上的文件，请点按 **允许**。通过 Wi-Fi 传输查找掌机时，也请允许访问本地网络。如果误点了“不允许”，请在 **系统设置 → 隐私与安全性** 的 **文件与文件夹** 和 **本地网络** 中为 TRIMUI Manager 打开权限。

**SD 卡**  连接存储卡后，应用会自动找到它。如果没有找到，请点按 **选择驱动器**，然后在访达边栏中选择存储卡的根目录。拔出存储卡前，请先在访达中点按推出（⏏）。

**隐藏文件**  用访达向存储卡复制文件时，可能会同时生成以 `._` 开头的隐藏文件。通过本应用传输的文件不会生成这类文件。如果掌机的列表中出现这类项目，请在“终端”中运行 `dot_clean -m /Volumes/存储卡名称`。

**更新**  Mac 版会在启动时检查新版本，但不会自动安装。发布新版本后，请通过上方链接下载 DMG，并替换“应用程序”文件夹中的应用。设置和备份（默认位于个人文件夹中的 `TRIMUI Backups`）会保留。首次打开新版本时，可能需要再次执行第 2、3 步。

</details>

### 1. 连接游戏机，查看剩余空间

- 退出游戏，用 USB 连接电脑并在游戏机上开启存储模式，或将 microSD 卡插入读卡器。应用会自动识别存储卡。
- 如果未识别或检测到多张卡，点击「选择驱动器」，选中存储卡的根目录。根目录下需有 `Roms` 和 `Emus`，还需有 `RetroArch` 或 `Imgs` 中的至少一个文件夹。
- 左侧显示可用空间。在「游戏库」中可按游戏名或文件名搜索、按平台筛选。选择「从大到小」可优先查看占用空间较大的游戏。

![游戏封面和可用空间](docs/screenshots/zh-library.png)

<sub>截图中的游戏和路径仅为示例。</sub>

#### 按模拟器查找游戏

- 打开**模拟器 → 按模拟器**，点击卡片即可查看默认使用该模拟器的游戏和封面。如果多个平台共用一个模拟器，切换到**按平台**即可分别查看。
- 点击卡片或游戏详情中的 **ⓘ**，了解模拟器适合运行哪些平台的游戏。还可以查看默认启动选项、其他启动选项、游戏文件夹和文件格式。
- 分类依据是存储卡上的默认设置，个别游戏的启动选项可能有所不同。`Best` 文件夹中的游戏会单独归类。

<details>
<summary>查看截图 · 模拟器列表和平台详情</summary>

![模拟器、对应平台和游戏数量](docs/screenshots/zh-emulators.png)

![Game Boy Advance 和默认模拟器 mGBA 的详情](docs/screenshots/zh-emulator-info.png)

</details>

#### 查看游玩记录

- 打开左侧的**数据看板**，切换到**游玩时长**、**最近游玩**或**最近添加**。搜索并点击游戏即可查看详情和备份选项。重新连接存储卡或按 **F5** 刷新记录。
- 游玩时长只统计已安装且有 RetroArch 时长记录的游戏。启动次数是根据卡上记录和本机历次扫描结果确认的**最低次数**。顶部的**启动次数最多**显示最常启动的游戏。
- 最近游玩优先显示游戏机上的最近记录。最近添加按文件在卡上的创建时间排序，因此恢复的游戏也可能排在前面。详情请查看**统计说明**。

<details>
<summary>查看截图 · 数据看板</summary>

![数据看板中的游玩时长排名和上次游玩的游戏](docs/screenshots/zh-dashboard.png)

</details>

### 2. 备份游戏，腾出空间

- 点击游戏封面，核对文件列表。**只有列出的存档会随游戏一起备份。** 请另行保管其他目录中的存档。
- 选择「备份到电脑」可保留卡上的游戏。默认备份路径为 `%USERPROFILE%\TRIMUI Backups`。如需修改，请在「电脑游戏库 → 管理文件夹 → 更改文件夹」中选择新路径，然后点击「保存设置」。
- 选择「备份后从游戏机移除」并确认。应用会先用 SHA-256 校验备份，校验通过后才移除游戏。共享文件会保留在卡上。
- 如果电脑上已有单独的存档文件，点击「导入存档」，选择文件并确认存档位置。

<details>
<summary>查看截图 · 备份文件列表和移除选项</summary>

![备份文件列表和移除选项](docs/screenshots/zh-backup.png)

</details>

### 3. 添加游戏或恢复备份

- 打开「游戏库 → 添加游戏」，选择平台即可查看支持的扩展名。选好游戏文件后，应用会根据所选平台在后台自动检查。你也可以添加封面图片。
- 显示「格式检查通过」时，确认路径并点击「复制到游戏机」。若显示「请核对」，请确认文件适用于此平台后再点击「仍要复制」。若显示「无法复制」，请按提示解决问题后点击「重新检查」。
- 如果平台支持 CUE，添加多音轨游戏时请选择 `.cue` 文件，应用会一起复制其中引用的 `.bin` 文件。即使检查通过，游戏能否运行仍取决于模拟器和 BIOS，请在掌机上实际测试。
- 在「电脑游戏库」中按时间选中备份，点击「恢复游戏和存档」。如果原路径下的游戏文件与备份一致，也可选择「仅恢复存档」。替换存档前，应用会先把当前游戏备份到电脑。
- 传输期间请勿断开连接。完成后在 Windows 中安全弹出设备。如果游戏机上未显示更改，请刷新游戏列表。

<details>
<summary>查看截图 · 格式检查通过与平台不匹配</summary>

![添加游戏时，游戏文件通过格式检查](docs/screenshots/zh-install.png)

![所选平台为 GBA，但 ZIP 内只有 GB 游戏，因此无法复制](docs/screenshots/zh-check.png)

</details>

<details>
<summary>查看截图 · 恢复游戏和存档</summary>

![恢复游戏和存档](docs/screenshots/zh-restore.png)

</details>

### 4. 掌机和电脑应用使用指南

打开左侧的**使用指南**，选择**掌机**或**电脑应用**。两份指南都使用当前界面语言，无需联网，也不必连接掌机。

- **掌机**介绍按键、设置和存档方法。在**按键与接口**中点击示意图上的按键即可查看功能。说明以原厂固件为准。使用 CrossMix-OS 时，请先确认快捷键说明中标注的适用版本。
- **电脑应用**分步介绍如何添加游戏、通过备份腾出空间，以及恢复游戏和存档。点击正文下方的按钮即可打开相关页面。
- 在游戏库、模拟器、数据看板或电脑游戏库页面按 **F1**，可直接打开当前页面的使用说明。
- 按 **Ctrl+F** 可搜索当前标签页的标题和正文。用**上一节**和**下一节**切换搜索结果。切换标签页时，两份指南会分别保留搜索词和阅读位置。
- 点击**查看大图**可打开完整的应用截图或掌机操作示意图。薄荷绿色边框标出了操作位置。按 **Ctrl+1** 查看原始大小，按 **Ctrl+0** 适应窗口，按 **Esc** 返回。

<details>
<summary>查看截图 · 掌机指南</summary>

![在掌机示意图中查看 MENU 键的功能](docs/screenshots/zh-guide.png)

</details>

<details>
<summary>查看截图 · 电脑应用指南</summary>

![电脑应用指南中的备份和腾出空间步骤，以及打开游戏库的按钮](docs/screenshots/zh-app-guide.png)

</details>

### 5. 管理工具

添加游戏时如果空间不足，点 **腾出空间**。应用会将选中的游戏备份到电脑，验证成功后再从卡中移除。返回原窗口后会重新检查新游戏，请查看结果再确认复制。

![管理工具](docs/screenshots/zh-tools.png)

<details>
<summary>收藏和游戏笔记</summary>

在「游戏库」中打开「全部游戏」菜单，筛选收藏、最近玩过的游戏、已通关的游戏或自建合集。

1. **记录进度**  选择游戏并打开「游戏笔记」。填写显示名称、评分、通关状态或游戏进度，再点「保存到电脑」。
2. **区分收藏来源**  「收藏」会同时显示掌机和电脑上标星的游戏。在笔记中取消电脑上的星标，掌机上的收藏仍会保留。
3. **创建合集**  在「管理工具」的「我的合集」中点「新建合集」。输入名称，勾选多款游戏，再点「保存到电脑」。
4. **查看游玩变化**  在「数据看板」的「时段统计」中选择时间范围，查看这台电脑首次扫描后检测到的游玩时长和启动次数增量。

统计日期是电脑检测到变化的日期，实际游玩时间可能更早。更改显示名称不会改变原文件名。

![我的合集](docs/screenshots/zh-collections.png)

![游戏笔记](docs/screenshots/zh-notes.png)

</details>

<details>
<summary>补齐游戏封面</summary>

在「管理工具」中打开「查找封面」，先查找卡上文件名相似的图片。也可以从游戏详情进入。

1. **预览候选图片**  选择游戏查看推荐封面。也可以用「从电脑选择」指定自己的图片。
2. **在线搜索**  选择平台和图片类型，点击「搜索 Libretro」。应用会从 GitHub 获取目录，在预览或保存时下载对应图片。
3. **确认版本**  如果有多个候选项，可在预览图下方切换。核对游戏地区和版本，再逐个勾选或全选当前匹配项。
4. **保存到卡上**  点击「保存所选封面」，核对文件列表。新封面将以 PNG 格式添加，已有文件会保留。

图片不能超过 12 MiB 或 3200 万像素。保存时会保持比例，尺寸最大为 540 × 400 像素。

![查找封面](docs/screenshots/zh-art.png)

</details>

<details>
<summary>管理空间和迁移卡</summary>

从「管理工具」打开「存储管理」，腾出空间、检查文件或换用容量更大的 SD 卡。

1. **腾出空间**  勾选游戏，查看预计释放的空间，再点「核对所选游戏」。确认后，应用会先校验电脑备份，再从掌机移除游戏。收藏的游戏不会列入候选，共享文件会保留。
2. **检查游戏库**  在「游戏库检查」中点「开始检查」，查找重复文件、损坏的 ZIP、失效的光盘引用和缺失的封面。相同游戏的存档可能不同，请仔细核对。
3. **迁移 SD 卡**  选择新卡的空白根目录或电脑上的空文件夹，确认来源和目标，再点「复制并校验」。

复制包括隐藏文件和设置，会保留原卡内容，不会格式化或克隆分区。在掌机上测试新卡之前，请保管好原卡。

![存储管理](docs/screenshots/zh-storage.png)

</details>

<details>
<summary>存档历史与恢复</summary>

打开「管理工具」中的「存档历史」，将与游戏关联的存档按版本保存在电脑的备份文件夹中。

1. **为这张卡开启自动备份**  勾选连接此卡时备份有变化的存档。要保留当前进度，可点「立即备份」。每张卡需单独设置。
2. **恢复旧版本**  按游戏名或文件名搜索，核对日期和槽位。只有已安装的游戏文件哈希值一致且原槽位仍在时，才能使用「仅恢复存档」。
3. **另存到电脑**  共享存档只能通过「导出文件」另存。请在电脑上使用新文件名，避免与现有文件冲突。

要保留游戏文件本身，请在游戏详情中点「备份到电脑」。如果更改了备份文件夹，重新选择原文件夹即可查看以前的记录。

![存档历史](docs/screenshots/zh-saves.png)

</details>

<details>
<summary>查看掌机固件</summary>

在「管理工具 → 设备与固件」中查看 TG5040 的官方固件版本。连接存储卡后还可查看剩余空间。

1. **确认型号**  打开掌机的「设置 → 设备信息」，核对型号和固件版本。仅当型号为 TRIMUI SMART PRO (TG5040) 时才勾选确认框。
2. **比较版本**  按 1.1.1 这样的格式输入版本号，然后点击「检查固件版本」。留空时只显示官方最新版本。
3. **阅读更新日志**  查看更新内容并在官方下载页面再次核对型号和文件。应用不会为掌机安装固件。

仅凭存储卡无法确认已安装的版本。固件 1.1.0 及以上版本可单独刷新刚添加游戏的平台列表。

![设备与固件](docs/screenshots/zh-device.png)

</details>

<details>
<summary>通过 Wi-Fi 传输</summary>

此实验功能需在同一 Wi-Fi 下使用。掌机需支持 SFTP 和密码登录。支持 SSH 并不代表一定能使用 SFTP。

1. **准备连接**  退出游戏并关闭 USB 存储模式。在「管理工具 → Wi-Fi 传输」中输入掌机的私有 IPv4 地址和端口，点击「查看主机密钥」。
2. **核对主机密钥**  将屏幕上的 SHA-256 指纹与掌机 SSH 设置或可信管理员提供的指纹核对。若无法确认，请断开连接。只有一致时才登录。
3. **复制单个文件**  双击打开 Roms 下的游戏平台或存档文件夹，再将文件复制到电脑或掌机。已有文件不会被覆盖。
4. **同步存档**  在存档文件夹中选择「同步存档」，指定电脑文件夹。核对列表后双向复制缺失文件。子文件夹和同名但内容不同的存档将被跳过。

应用不会保存登录信息。多文件游戏、完整备份或无法访问 /mnt/SDCARD 时请使用 USB。

![Wi-Fi 传输](docs/screenshots/zh-wifi.png)

</details>

[↑ 返回顶部](#trimui-smart-pro-manager)

---

## 日本語

**v1.7.4** · ゲームの追加・復元後に、本体の一覧への登録状況を確認します。表示されないゲームを「リスト修復」で選んでください。元の一覧を PC にバックアップして内容を検証した後、選択したゲームだけを登録します。

<details>
<summary>PCライブラリ · 同期 · BIOS · Wi-Fi 転送</summary>

本体を接続せずに PC でゲームを整理できます。接続後、選んだゲームだけを転送しましょう。

**PCライブラリ**  画面上部に現在のバックアップ先が表示されます。「フォルダーを開く」でエクスプローラーを開き、「フォルダー管理」でライブラリを設定できます。

- **バックアップ先**  「保存先を変更」で保存先を選びます。「既定に戻す」で初期設定に戻せます。以前のバックアップは元の場所に残ります。
- **PC 上のゲームファイル**  機種を選ぶか、自動判定を使います。「ファイルを追加」「フォルダーを追加」のほか、一覧へのドラッグでも登録できます。「リストからのみ削除」を押しても元のファイルは残ります。

バックアップ先とゲームのフォルダーは、一方がもう一方の中に入らないように選び、「設定を保存」を押します。ゲームを開くとカバーやメモを編集できます。登録だけではバックアップは作成されません。以前のバックアップが見つからない場合は、元の保存先を選び直して「設定を保存」を押します。

![フォルダー管理](docs/screenshots/ja-folders.png)

**同期**

1. カードを接続し、サイドバーの「同期」を開きます。個別にチェックするか、「PCと同期」を押して表示中の「PCのみ」「本体のみ」のゲームを選択に追加します。この時点では転送されません。
2. `SD → PC` はゲームと検出したセーブを PC にバックアップします。`PC → SD` はゲームの追加またはバックアップの復元です。同期でゲームは削除されません。
3. 「セーブに差分あり」の場合は、その行を選んで転送方向を指定します。カードのセーブを置き換える前に、現在のゲームとセーブが PC にバックアップされます。
4. 絞り込みで非表示になった項目も選択されたままです。PC とカードの空き容量を調べ、「変更を確認」で全項目を確認してから「選択した操作を実行」で転送を始めます。

![同期](docs/screenshots/ja-sync.png)

**ゲームを一括追加**  「ゲーム一覧」にファイルやフォルダーをドロップするか、「… → ゲームを一括追加」を選びます。判定できない機種は手動で指定し、検査結果と必要な容量の合計を確認します。初回の検査で追加確認が不要だったゲームは選択済みです。追加しないゲームはチェックを外してください。

**バックアップを検証**  「PCライブラリ → … → バックアップを検証」でカードを接続せずに SHA-256 を再照合できます。不足や破損のあるファイルと前回の検証日を確認してください。

**整理候補**

「空きを増やす」の「整理候補」で必要な空き容量に合わせて候補を選びます。「クリア済み優先」も選べます。お気に入りと過去30日以内に遊んだゲームは対象外です。「+ 日時不明」をオンにするとプレイ日の記録がないゲームも含まれます。実際には遊んだ可能性があるので、バックアップと削除を承認する前に確認してください。

**管理ツール → ゲームの識別と BIOS 検査**  「ゲームファイルを選択」で PSP の ISO または CSO を選ぶと、カタログなしでファイル内のタイトルと ID を確認できます。チェックサムを照合するには、機種を選び、「カタログを取得」で Libretro のカタログを取得するか、「DAT を取り込む」で DAT または XML を読み込みます。PSP の ISO・CSO は「チェックサムを確認」を押してください。ほかのゲームはカタログがあれば自動で照合します。一致しなくてもファイルが破損しているとは限りません。BIOS タブで必要なファイルとパスを確認できます。カバー検索で「すべての機種」を選ぶと一括検索できます。候補が不確かな場合はプレビューしてから選んでください。

PPSSPP · PSP ゲームには別途 BIOS を用意する必要はありません。BIOS 検査では、接続したカードから対応コアのファイルを読み取るだけです。実際に動くかは本体で確認してください。

![管理ツール → ゲームの識別と BIOS 検査](docs/screenshots/ja-bios.png)

**管理ツール → ゲームリスト**  機種を選び、表示名を編集するか `gamelist.xml` から読み込みます。純正の `cache7` にある項目だけを変更し、元のキャッシュは PC にバックアップします。本体でリストを更新すると名前が元に戻る場合があります。プレイ履歴は CSV や HTML に書き出せます。コレクションの共有には JSON を使います。

![管理ツール → ゲームリスト](docs/screenshots/ja-lists.png)

**本体のゲームリストを修復**  ゲームをコピーすると、リストに登録されているか自動で確認します。「管理ツール → ゲームリスト → リスト修復」で機種と未登録のゲームを選び、「選んだゲームを追加」を押して「追加する」で確定します。追加前に元のリストが PC にバックアップされます。修復に対応していない場合は、本体で Game → MENU → Refresh Roms を選んでください。

![本体のゲームリストを修復](docs/screenshots/ja-repair.png)

**[Wi-Fi 転送 · mDNS](docs/screenshots/ja-wifi.png)**  「本体を探す」では同じ Wi-Fi 内で mDNS により通知している本体を探します。見つからなければ IP アドレスを入力してください。アドレスと鍵の指紋を記憶すると、次回この画面を開いたときに再接続を試みます。毎回指紋を照合してログインしてください。SFTP 接続後に「本体の状態」を開くと 3 秒ごとに更新されます。取得できない値は — で示します。

**使い方ガイド**と**管理ツール**の `A− / A+` で文字サイズを変更できます。設定は両方の画面に適用され、次回起動時も維持されます。

</details>

[Windows x64 版をダウンロード](https://github.com/poplar0713/trimui-smart-pro-manager/releases/latest/download/TRIMUI-Manager.exe)して、TRIMUI Smart Pro のゲームとセーブデータを PC で管理できます。

アプリのインストールも Python の準備も不要です。`TRIMUI-Manager.exe` をダブルクリックし、左下の「한국어」メニューから「日本語」を選びます。

> **Windows 版をお使いの方へ** · 修正版 v1.7.3 ではアプリ内の「更新を確認」を押してください。リポジトリ名の変更前に入手した EXE では更新を確認できません。転送が完了してからアプリを閉じ、上のリンクからダウンロードした EXE に一度だけ置き換えてください。

<details>
<summary>更新の確認とインストール方法 · 画面を見る</summary>

- 初期設定では Windows アプリの起動時に更新を自動で確認します。左側のバージョン番号の横にある「更新」を開くと、自動確認をオフにしたり、「更新を確認」で手動で確認したりできます。
- 新しいバージョンがある場合は、ゲームファイルの転送が終わってから「更新してアプリを再起動」を選びます。アプリは新しい EXE をダウンロードし、SHA-256 が GitHub Releases の値と一致することを確認してから元の EXE を置き換え、再起動します。
- ゲームやセーブデータの送信、本体のファームウェアの変更は行いません。更新に失敗した場合は、上のリンクから最新版をダウンロードできます。

![アプリのバージョンと起動時の自動確認設定が表示された更新画面](docs/screenshots/ja-update.png)

</details>

<a name="macos-ja"></a>

**[⬇ macOS 版 DMG をダウンロード · Apple Silicon · v1.7.4](https://github.com/poplar0713/trimui-smart-pro-manager/releases/download/v1.7.4/TRIMUI-Manager-macOS-arm64.dmg)**

Apple シリコン（M1 以降）搭載の Mac と macOS 26 以降で動作します。Intel プロセッサ搭載の Mac には対応していません。

<details>
<summary>Mac で初めて開く · アクセス許可 · アップデート</summary>

Mac 版は Apple の公証を受けていないため、最初の 1 回だけ起動を許可する必要があります。

1. DMG を開き、**TRIMUI Manager** を **アプリケーション** フォルダにドラッグします。DMG の中からではなく、アプリケーションフォルダから開いてください。
2. アプリを開けないという警告が表示されたら、**完了** をクリックします。
3. 続けて **システム設定 → プライバシーとセキュリティ** を開き、下の **セキュリティ** で **このまま開く** をクリックします。パスワードを入力し、もう一度 **このまま開く** をクリックすると起動します。次回からはそのまま開けます。
4. アプリが壊れているというメッセージだけが表示され、**このまま開く** が見当たらない場合は、このリポジトリの Releases からダウンロードしたファイルか確認してください。そのうえで「ターミナル」で次のコマンドを実行し、アプリを開き直します。

```
xattr -dr com.apple.quarantine "/Applications/TRIMUI Manager.app"
```

**アクセス許可**  アプリが初めて SD カードを読み込むとき、リムーバブルボリューム上のファイルへのアクセスを求められたら **許可** をクリックします。Wi-Fi 転送で本体を探すときにローカルネットワークへのアクセスを求められた場合も許可してください。誤って拒否した場合は、**システム設定 → プライバシーとセキュリティ** の **ファイルとフォルダ** と **ローカルネットワーク** で TRIMUI Manager をオンにします。

**SD カード**  カードを接続すると自動で検出されます。見つからない場合は **ドライブを選択** をクリックし、Finder のサイドバーからカードのルートフォルダを選びます。カードを抜く前に Finder で取り出し（⏏）をクリックしてください。

**隠しファイル**  Finder でカードにファイルをコピーすると、`._` で始まる隠しファイルが作られることがあります。アプリで転送したファイルには作られません。本体の一覧にこうした項目が表示される場合は、「ターミナル」で `dot_clean -m /Volumes/カード名` を実行してください。

**アップデート**  Mac 版は起動時に新しいバージョンを確認しますが、自動ではインストールしません。新しいバージョンが公開されたら上のリンクから DMG をダウンロードし、アプリケーションフォルダのアプリを置き換えてください。設定とバックアップ（既定ではホームフォルダの `TRIMUI Backups`）はそのまま残ります。新しいバージョンを初めて開くときに、手順 2 と 3 がもう一度必要になる場合があります。

</details>

### 1. 本体を接続して空き容量を確認する

- ゲームを終了し、本体を USB で PC に接続してストレージモードを有効にします。microSD カードをカードリーダーに挿しても自動で認識されます。
- カードが認識されない場合や複数のカードが見つかった場合は、「ドライブを選択」でカードのルートフォルダーを指定します。ここに `Roms` と `Emus` の両方と、`RetroArch` または `Imgs` の少なくとも一方が必要です。
- 空き容量は画面左側に表示されます。「ゲーム一覧」ではタイトルやファイル名で検索したり、機種で絞り込んだりできます。空きを増やしたいときは「容量が大きい順」が便利です。

![ゲームのカバーと空き容量](docs/screenshots/ja-library.png)

<sub>画面内のゲームとパスは表示例です。</sub>

#### エミュレーターからゲームを探す

- **エミュレーター → エミュレーター別**で項目を選ぶと、そのエミュレーターが標準で使われるゲームが表紙付きで並びます。複数の機種が同じエミュレーターを使う場合は、**機種別**に切り替えると個別に確認できます。
- 各項目やゲームの詳細画面で **ⓘ** を押すと、どの機種のゲームに対応しているかを確認できます。標準の起動設定やほかの起動方法、ゲームフォルダー、ファイル形式も表示されます。
- 分類にはカードの標準設定を使います。ゲームごとに選んだ起動設定とは異なる場合があります。`Best` フォルダーのゲームは別のグループにまとめられます。

<details>
<summary>画面を見る · エミュレーター一覧と機種の詳細</summary>

![エミュレーターごとの対応機種とゲーム数](docs/screenshots/ja-emulators.png)

![Game Boy Advance と標準エミュレーター mGBA の詳細](docs/screenshots/ja-emulator-info.png)

</details>

#### プレイ履歴を確認する

- 左側の**ダッシュボード**で、**プレイ時間**、**最近プレイ**、**最近追加**を切り替えます。ゲームを検索して選ぶと、詳細やバックアップのメニューが開きます。カードを接続し直すか、**F5** キーを押すと更新できます。
- プレイ時間は、カードにあるゲームのうち RetroArch に記録が残っているものだけを合計します。起動回数はカードの履歴とこの PC で確認できた変化に基づく**最少回数**です。最も多く起動したゲームは、上部の**起動回数トップ**で確認できます。
- 「最近プレイ」では本体の履歴を先に表示します。「最近追加」はカード上でのファイル作成日時順なので、復元したゲームも含まれます。詳しくは**集計方法**をご覧ください。

<details>
<summary>画面を見る · ダッシュボード</summary>

![ダッシュボードのプレイ時間ランキングと最後に遊んだゲーム](docs/screenshots/ja-dashboard.png)

</details>

### 2. ゲームをバックアップして空き容量を増やす

- ゲームのカバーをクリックし、対象ファイルを確認します。**一覧にないセーブデータはバックアップされません。** 別の場所にあるセーブデータは個別に保管してください。
- 本体にもゲームを残す場合は「PC にバックアップ」を選びます。初期の保存先は `%USERPROFILE%\TRIMUI Backups` です。「PCライブラリ → フォルダー管理 → 保存先を変更」で新しいフォルダーを選び、「設定を保存」を押します。
- 「バックアップして本体から削除」を選んで確定すると、SHA-256 でコピーと元ファイルの一致を確認してから本体のゲームを削除します。共用ファイルは本体に残ります。
- PC に保管してあるセーブファイルを使うには、「セーブを取り込む」でファイルを選び、保存先を確認します。

<details>
<summary>画面を見る · バックアップ対象のファイルと削除オプション</summary>

![バックアップ対象のファイルと削除オプション](docs/screenshots/ja-backup.png)

</details>

### 3. ゲームを追加する・バックアップから復元する

- 「ゲーム一覧 → ゲームを追加」で機種を選ぶと、対応する拡張子が表示されます。ゲームファイルを選ぶと、機種に応じたチェックがバックグラウンドで自動的に始まります。カバー画像も追加できます。
- 「形式チェックに合格」と表示されたら保存先を確認し、「本体にコピー」を押します。「要確認」の場合は、その機種に対応するファイルだと確信できるときだけ「このままコピー」を押してください。「コピーできません」と表示されたら問題を解決し、「再確認」を押します。
- CUE 対応の機種で複数トラックのゲームを追加する場合は、`.cue` を選ぶと参照先の `.bin` もコピーされます。チェックに合格しても動作はエミュレーターや BIOS によって異なるため、本体でお試しください。
- 「PCライブラリ」で復元したい日時のバックアップを選び、「ゲームとセーブを復元」をクリックします。元の場所に同じゲームファイルがあれば「セーブのみ復元」も選べます。セーブデータを置き換える前に、本体にあるゲームとセーブデータが PC に自動でバックアップされます。
- 転送中は接続を切らず、完了後に Windows でドライブを安全に取り外してください。変更が反映されない場合は、本体でゲーム一覧を更新します。

<details>
<summary>画面を見る · 形式チェックの合格例と機種の不一致</summary>

![ゲーム追加画面で形式チェックに合格した例](docs/screenshots/ja-install.png)

![機種に GBA を選び、ZIP 内には GB のゲームしかないためコピーできない例](docs/screenshots/ja-check.png)

</details>

<details>
<summary>画面を見る · ゲームとセーブデータの復元</summary>

![ゲームとセーブデータの復元](docs/screenshots/ja-restore.png)

</details>

### 4. 本体と PC アプリの使い方を調べる

左側の**使い方ガイド**を開き、**本体**または **PC アプリ**を選びます。どちらもアプリで選んだ言語で読めます。インターネットや本体への接続は不要です。

- **本体**では操作や設定、セーブ方法を確認できます。**ボタンと端子**で図のボタンを押すと機能が表示されます。説明は純正ファームウェアが基準です。CrossMix-OS の場合は、ショートカットの対象バージョンをご確認ください。
- **PC アプリ**ではゲームの追加、バックアップによる空き容量の確保、ゲームやセーブデータの復元手順を確認できます。本文下のボタンから操作画面に移動できます。
- ゲーム一覧、エミュレーター、ダッシュボード、PCライブラリの各画面で **F1** を押すと、その画面の説明が開きます。
- **Ctrl+F** で現在のタブの見出しと本文を検索できます。**前へ**と**次へ**で該当する項目を順に読めます。タブを切り替えても、検索語と読んでいた位置はそれぞれのタブに残ります。
- **拡大表示** を押すとアプリの画面全体や本体の操作図を確認できます。ミント色の枠が操作する位置です。**Ctrl+1** で原寸大、**Ctrl+0** で全体表示、**Esc** でガイドに戻ります。

<details>
<summary>画面を見る · 本体のガイド</summary>

![本体の図で MENU ボタンの機能を確認する画面](docs/screenshots/ja-guide.png)

</details>

<details>
<summary>画面を見る · PC アプリのガイド</summary>

![バックアップで空き容量を増やす手順とゲーム一覧に移動するボタン](docs/screenshots/ja-app-guide.png)

</details>

### 5. 管理ツール

ゲームを追加する際に容量が足りない場合は **空きを増やす** を選びます。選択したゲームを PC にバックアップし、検証してからカード上のゲームを削除します。元の画面に戻ると再検査が始まります。結果を確認してコピーしてください。

![管理ツール](docs/screenshots/ja-tools.png)

<details>
<summary>お気に入りとメモ</summary>

「ゲーム一覧」の「すべてのゲーム」から、お気に入り、最近遊んだゲーム、クリア済み、コレクションなどで絞り込めます。

1. **進み具合を記録する**  ゲームを選び「ゲームメモ」を開きます。表示名、評価、クリア状況や進み具合を入力し、「PC に保存」を押します。
2. **星印の意味を確認する**  「お気に入り」には本体と PC の両方の登録が表示されます。メモで PC の星を外しても本体の登録は残ります。
3. **コレクションを作る**  「管理ツール」の「マイコレクション」で「新規作成」を選びます。名前を付け、複数のゲームを選んで「PC に保存」を押します。
4. **プレイの変化を見る**  「ダッシュボード」の「期間別」で期間を選ぶと、この PC での初回集計後に増えたプレイ時間と起動回数がわかります。

集計日は PC が変化を検出した日で、実際に遊んだ日とは異なる場合があります。表示名を変えても元のファイル名は変わりません。

![マイコレクション](docs/screenshots/ja-collections.png)

![ゲームメモ](docs/screenshots/ja-notes.png)

</details>

<details>
<summary>カバーを追加する</summary>

「管理ツール」で「カバーを探す」を開くと、まずカード内で名前の似た画像を探します。ゲームの詳細からも開けます。

1. **候補を確認する**  ゲームを選ぶと候補の画像が表示されます。「PC から選択」で手持ちの画像も指定できます。
2. **オンラインで探す**  機種と画像の種類を選び、「Libretro で検索」を押します。GitHub から一覧を取得し、プレビュー時や保存時に画像をダウンロードします。
3. **版を確かめる**  候補が複数あれば画像下のメニューで切り替えます。地域やバージョンを確認し、個別に選ぶか表示中の候補をすべて選びます。
4. **カードに追加する**  「選択したカバーを保存」を押して一覧を確認します。既存のファイルを残し、新しい画像を PNG で追加します。

画像の上限は 12 MiB、3,200 万画素です。縦横比を保ったまま最大 540 × 400 ピクセルに収めて保存します。

![カバーを探す](docs/screenshots/ja-art.png)

</details>

<details>
<summary>空き容量とカード移行</summary>

「管理ツール」の「ストレージ管理」で、空き容量の確保やファイルの点検、大容量の SD カードへの移行ができます。

1. **空きを増やす**  ゲームを選び、増える容量を見て「選択内容を確認」を押します。承認すると PC のバックアップを検証してから本体のゲームを削除します。お気に入りは候補から外れ、共用ファイルは本体に残ります。
2. **ライブラリを点検する**  「ライブラリの点検」で「点検を開始」を押すと、重複や ZIP の破損、ディスクの参照切れ、カバーの不足などがわかります。同じゲームでもセーブは異なる場合があります。
3. **SD カードを移行する**  空の新しいカードのルートか PC の空フォルダーを指定します。コピー元と保存先を確認し、「コピーして検証」を押します。

隠しファイルや設定もコピーします。元のカードはそのまま残し、フォーマットやパーティションの複製は行いません。新しいカードを本体で試すまで元のカードを保管してください。

![ストレージ管理](docs/screenshots/ja-storage.png)

</details>

<details>
<summary>セーブ履歴と復元</summary>

「管理ツール」の「セーブ履歴」で、ゲームに紐づくセーブを PC のバックアップ先に世代別に保管できます。

1. **カードごとに設定する**  このカードの接続時に変更されたセーブをバックアップする設定を有効にします。現在の状態も残すには「今すぐバックアップ」を押します。別のカードは個別に設定します。
2. **以前のセーブに戻す**  ゲーム名やファイル名で検索し、日時とスロットを確認します。「セーブのみ復元」は、本体のゲームファイルのハッシュが一致し、元のスロットが残っている場合に使えます。
3. **PC に別途保管する**  共用セーブは「書き出す」でのみ取り出せます。PC で既存のファイルと重ならない名前を指定します。

ゲーム本体も保管するには詳細画面で「PC にバックアップ」を選びます。バックアップ先を変えた場合は、元のフォルダーを選び直すと以前の履歴が見られます。

![セーブ履歴](docs/screenshots/ja-saves.png)

</details>

<details>
<summary>本体のファームウェアを確認</summary>

「管理ツール → 本体とファームウェア」で TG5040 の公式版を確認できます。カードを接続すると空き容量も表示されます。

1. **型番を確認**  本体の設定 → 端末情報を開き、型番とバージョンを確認します。TRIMUI SMART PRO (TG5040) の場合のみチェックを入れてください。
2. **バージョンを比較**  1.1.1 のように入力して「最新版を確認」を押します。空欄のままなら公式の最新バージョンだけが表示されます。
3. **変更履歴を読む**  変更点を読み、公式ダウンロードページで型番とファイルを再確認します。アプリから本体にファームウェアがインストールされることはありません。

カードだけでは現在のバージョンを判別できません。1.1.0 以降はゲームを追加した機種の一覧だけを更新できます。

![本体とファームウェア](docs/screenshots/ja-device.png)

</details>

<details>
<summary>Wi-Fi で転送</summary>

同じ Wi-Fi 上で使える試験機能です。本体で SFTP とパスワード認証が必要です。SSH 対応でも SFTP が使えない場合があります。

1. **接続の準備**  ゲームと USB ストレージモードを終了します。「管理ツール → Wi-Fi 転送」で本体のプライベート IPv4 アドレスとポートを入力し、「ホスト鍵を確認」を押します。
2. **ホスト鍵を照合**  表示された SHA-256 指紋を本体の SSH 設定や信頼できる管理者から得た指紋と照合します。確認できなければ切断し、一致した場合のみログインしてください。
3. **ファイルをコピー**  ダブルクリックで Roms 内の機種やセーブフォルダーを開き、PC または本体へ 1 ファイルずつコピーします。既存のファイルは上書きしません。
4. **セーブを同期**  セーブフォルダーで「セーブを同期」を押し、PC のフォルダーを選びます。一覧を確認して不足分だけを双方向にコピーします。競合したセーブやサブフォルダーは除外します。

ログイン情報は保存しません。/mnt/SDCARD にアクセスできない場合や、複数ファイルのゲーム、完全バックアップには USB をお使いください。

![Wi-Fi 転送](docs/screenshots/ja-wifi.png)

</details>

[↑ 先頭に戻る](#trimui-smart-pro-manager)

---

## Español

**v1.7.4** · Tras instalar o restaurar un juego, la aplicación comprueba si aparece en la consola. En **Reparar lista**, elige los juegos que faltan. La aplicación guarda una copia de la lista original en el PC y la verifica antes de añadir solo los juegos seleccionados.

<details>
<summary>Biblioteca del PC · Sincronizar · BIOS · Transferencia Wi-Fi</summary>

Organiza los juegos en el PC sin conectar la consola. Cuando la conectes, transfiere solo los que elijas.

**Biblioteca del PC**  La ruta de las copias aparece arriba. Pulsa **Abrir carpeta** para verla en el Explorador de archivos o **Gestionar carpetas** para configurar la biblioteca.

- **Carpeta de copias**  Pulsa **Cambiar carpeta** para elegir el destino o **Usar predeterminada** para recuperar la ruta inicial. Las copias anteriores siguen en su carpeta.
- **Archivos de juegos del PC**  Elige una plataforma o usa la detección automática. Pulsa **Añadir archivos** o **Añadir carpeta**, o arrastra los elementos a la lista. **Quitar solo de la lista** conserva los originales.

Usa carpetas separadas para las copias y los juegos sin poner una dentro de la otra. Pulsa **Guardar ajustes**. Abre un juego para editar la portada y las notas. Al añadir un archivo solo se guarda su ubicación. Para ver copias anteriores, vuelve a elegir su carpeta y pulsa **Guardar ajustes**.

![Gestionar carpetas](docs/screenshots/es-folders.png)

**Sincronizar**

1. Conecta la tarjeta y abre **Sincronizar** en la barra lateral. Marca los juegos manualmente o pulsa **Sincronizar con el PC** para añadir a la selección los que veas con el estado «Solo en el PC» o «Solo en consola». El botón solo selecciona juegos.
2. `SD → PC` guarda una copia del juego y las partidas detectadas. `PC → SD` instala un juego o restaura una copia. La sincronización no elimina juegos.
3. Si aparece **Partidas distintas**, selecciona la fila y elige el sentido de la copia. Antes de sustituir una partida de la tarjeta, la aplicación guarda en el PC una copia del juego y las partidas actuales.
4. Los filtros mantienen seleccionados los juegos ocultos. Comprueba el espacio libre en ambos dispositivos. Pulsa **Revisar cambios** para ver la lista completa y **Aplicar selección** para iniciar la transferencia.

![Sincronizar](docs/screenshots/es-sync.png)

**Añadir varios juegos**  Arrastra archivos o carpetas a Juegos o usa … → Añadir varios juegos. Asigna una plataforma a los títulos dudosos y comprueba los resultados y el espacio total necesario. Los juegos que no requieren más comprobaciones se marcan automáticamente. Desmarca los que quieras omitir.

**Verificar copias**  En Biblioteca del PC → … → Verificar copias puedes cotejar los valores SHA-256 sin conectar la tarjeta. Consulta los archivos que faltan o están dañados y la fecha de la última revisión.

**Sugerir juegos**

En **Liberar espacio**, pulsa **Sugerir juegos** para cubrir el espacio que falta. Puedes activar **Terminados primero**. Se excluyen los favoritos y los juegos usados en los últimos 30 días. **+ Sin fecha** incluye los que no tienen fecha registrada. Puede que hayas jugado a ellos, así que revisa la lista antes de confirmar la copia y la eliminación.

**Herramientas → Identificación de juegos y BIOS**  Con «Elegir archivo de juego» puedes ver el título y el ID de un ISO o CSO de PSP sin catálogo. Para comparar las sumas de comprobación, elige una plataforma y usa «Descargar catálogo» para obtener el catálogo de Libretro o «Importar DAT» para abrir un DAT o XML. Para los ISO y CSO de PSP, pulsa «Verificar suma de comprobación». Si hay un catálogo, los demás juegos se comprueban automáticamente. La falta de coincidencias no implica que el archivo esté dañado. La pestaña BIOS indica los archivos necesarios y sus rutas. Al buscar portadas, elige Todas las plataformas y revisa la vista previa de las coincidencias dudosas antes de marcarlas.

PPSSPP · Los juegos de PSP no necesitan una BIOS aparte. La comprobación de BIOS solo lee los archivos de los núcleos compatibles en la tarjeta conectada. Prueba el juego en la consola.

![Herramientas → Identificación de juegos y BIOS](docs/screenshots/es-bios.png)

**Herramientas → Listas de juegos**  Elige un sistema y edita los nombres o impórtalos desde `gamelist.xml`. Solo se cambian entradas existentes del `cache7` original y se guarda una copia en el PC. Actualizar la lista en la consola puede restablecer los nombres. Exporta el historial a CSV o HTML y comparte colecciones en JSON.

![Herramientas → Listas de juegos](docs/screenshots/es-lists.png)

**Reparar la lista de la consola**  Al copiar juegos, la aplicación comprueba si aparecen en la lista. Abre «Herramientas → Listas de juegos → Reparar lista», elige la plataforma y marca los juegos que faltan. Pulsa «Añadir juegos elegidos» y luego «Añadir a la lista». Antes de añadirlos, se guarda una copia de la lista en el PC. Si la reparación no está disponible, elige Game → MENU → Refresh Roms en la consola.

![Reparar la lista de la consola](docs/screenshots/es-repair.png)

**[Transferencia Wi-Fi · mDNS](docs/screenshots/es-wifi.png)**  Buscar consolas muestra las que se anuncian por mDNS en la misma red Wi-Fi. Si la tuya no aparece, introduce su IP. Si guardas la dirección y la huella, la aplicación intentará reconectarse al abrir esta ventana. Verifica la huella e inicia sesión cada vez. Tras conectar por SFTP, abre Estado de la consola. Los datos se actualizan cada 3 segundos y — indica que no hay lectura.

Usa `A− / A+` en la guía o en las herramientas para ajustar el tamaño del texto. La aplicación guarda tu elección para ambas pantallas.

</details>

[Descarga TRIMUI Manager para Windows x64](https://github.com/poplar0713/trimui-smart-pro-manager/releases/latest/download/TRIMUI-Manager.exe) para gestionar los juegos y las partidas de tu Smart Pro desde el PC.

Ejecuta `TRIMUI-Manager.exe` directamente. No necesitas instalar la aplicación ni Python. Abre el menú **한국어** de la esquina inferior izquierda y elige **Español**.

> **Si ya usas Windows** · Si usas la edición corregida de v1.7.3, pulsa **Buscar actualizaciones**. El EXE descargado antes del cambio de nombre del repositorio no puede buscar actualizaciones. Cuando terminen las transferencias, cierra la aplicación y sustituye ese EXE una sola vez por el del enlace anterior.

<details>
<summary>Cómo buscar e instalar actualizaciones · Ver captura</summary>

- De forma predeterminada, la aplicación de Windows busca actualizaciones al iniciarse. Pulsa **Actualizar** junto al número de versión en la barra lateral para desactivar la búsqueda automática o elegir **Buscar actualizaciones**.
- Si hay una versión nueva, espera a que terminen las transferencias de juegos y pulsa **Actualizar y reiniciar la aplicación**. La aplicación descarga el EXE y compara su SHA-256 con el publicado en GitHub Releases. Si coinciden, sustituye el EXE anterior y se reinicia.
- La actualización no envía juegos ni partidas guardadas. El firmware de la consola se mantiene intacto. Si la actualización falla, puedes descargar el EXE más reciente desde el enlace de arriba.

![Versión de la aplicación y búsqueda automática al iniciar en la ventana de actualización](docs/screenshots/es-update.png)

</details>

<a name="macos-es"></a>

**[⬇ Descarga el DMG para macOS · Apple Silicon · v1.7.4](https://github.com/poplar0713/trimui-smart-pro-manager/releases/download/v1.7.4/TRIMUI-Manager-macOS-arm64.dmg)**

Funciona en Mac con chip de Apple (M1 o posterior) y macOS 26 o posterior. No es compatible con Mac con procesador Intel.

<details>
<summary>Primer uso en un Mac · Permisos · Actualizaciones</summary>

La versión para Mac no está notarizada por Apple, así que tendrás que permitir que se abra la primera vez.

1. Abre el DMG y arrastra **TRIMUI Manager** a la carpeta **Aplicaciones**. Ábrela desde Aplicaciones, no desde el DMG.
2. Si aparece un aviso de que la app no se puede abrir, haz clic en **OK**.
3. A continuación, abre **Ajustes del Sistema → Privacidad y seguridad**, desplázate hasta **Seguridad** y haz clic en **Abrir igualmente**. Introduce tu contraseña y vuelve a hacer clic en **Abrir igualmente**. A partir de entonces, la app se abrirá directamente.
4. Si macOS solo indica que la app está dañada y no aparece **Abrir igualmente**, comprueba que la descargaste desde Releases de este repositorio. Después ejecuta este comando en Terminal y vuelve a abrir la app.

```
xattr -dr com.apple.quarantine "/Applications/TRIMUI Manager.app"
```

**Permisos**  Cuando la app lea la tarjeta SD por primera vez, macOS pedirá acceso a los archivos de un volumen extraíble. Haz clic en **Permitir**. Permite también el acceso a la red local cuando busques la consola para transferir por Wi-Fi. Si lo denegaste, activa TRIMUI Manager en **Archivos y carpetas** y **Red local**, dentro de **Ajustes del Sistema → Privacidad y seguridad**.

**Tarjeta SD**  La app detecta la tarjeta al conectarla. Si no la encuentra, haz clic en **Elegir unidad** y selecciona la carpeta raíz de la tarjeta en la barra lateral del Finder. Expulsa la tarjeta en el Finder (⏏) antes de desconectarla.

**Archivos ocultos**  Al copiar archivos a la tarjeta con el Finder pueden aparecer archivos ocultos que empiezan por `._`. Los archivos transferidos con la app no los generan. Si ves esas entradas en la consola, ejecuta `dot_clean -m /Volumes/NOMBRE_DE_LA_TARJETA` en Terminal.

**Actualizaciones**  La app para Mac busca nuevas versiones al iniciarse, pero no las instala. Cuando haya una nueva, descarga el DMG desde el enlace de arriba y reemplaza la app en Aplicaciones. Tus ajustes y copias (por defecto en `TRIMUI Backups`, dentro de tu carpeta de inicio) se conservan. Es posible que tengas que repetir los pasos 2 y 3 la primera vez que abras la nueva versión.

</details>

### 1. Conecta tu Smart Pro

- Cierra el juego y activa el almacenamiento USB en la consola o inserta la tarjeta microSD en un lector. Si la aplicación no detecta la tarjeta, pulsa **Elegir unidad** y selecciona la carpeta raíz de la tarjeta. Debe contener `Roms` y `Emus`, además de `RetroArch` o `Imgs`.
- Consulta el espacio libre en la barra lateral. En **Juegos**, busca por título o archivo, filtra por plataforma o elige **Mayor tamaño** para ver primero los juegos que más ocupan.

![Juegos con sus portadas y espacio disponible](docs/screenshots/es-library.png)

<sub>Los juegos y las rutas de las capturas son ejemplos.</sub>

#### Busca juegos por emulador

- En **Emuladores → Por emulador**, selecciona una tarjeta para ver las carátulas de los juegos que usan ese emulador de forma predeterminada. Si varias plataformas comparten emulador, elige **Por plataforma** para verlas por separado.
- Pulsa **ⓘ** en la tarjeta o en los detalles de un juego para saber a qué plataforma corresponden los juegos. También verás las opciones de inicio, la carpeta y los formatos de archivo.
- La agrupación se basa en la configuración predeterminada de la tarjeta de memoria. Cada juego puede tener su propia opción de inicio. Los juegos de la carpeta `Best` se muestran en un grupo aparte.

<details>
<summary>Ver capturas · Emuladores y detalles de la plataforma</summary>

![Emuladores con sus plataformas y número de juegos](docs/screenshots/es-emulators.png)

![Detalles de Game Boy Advance y su emulador predeterminado, mGBA](docs/screenshots/es-emulator-info.png)

</details>

#### Consulta tu historial de juego

- Abre el **Panel de actividad** y elige **Tiempo de juego**, **Recientes** o **Añadidos**. Busca un juego y selecciónalo para ver sus detalles y las opciones de copia de seguridad. Vuelve a conectar la tarjeta o pulsa **F5** para actualizar los datos.
- El tiempo total solo incluye los juegos instalados con registros de RetroArch. Los inicios indican el **mínimo** que se ha podido comprobar a partir del historial de la tarjeta y de los cambios detectados en este PC. En **Más inicios** verás el juego que has abierto más veces.
- **Recientes** muestra primero el historial de la consola. **Añadidos** ordena los juegos por la fecha de creación del archivo en la tarjeta, por lo que también incluye los juegos restaurados. Para más detalles, pulsa **Cómo se calcula**.

<details>
<summary>Ver captura · Panel de actividad</summary>

![Panel de actividad con la clasificación por tiempo de juego y el último juego abierto](docs/screenshots/es-dashboard.png)

</details>

### 2. Haz una copia o libera espacio

- Selecciona un juego y revisa sus archivos. **Solo se incluyen las partidas de la lista.** Guarda las demás por separado.
- **Crear copia en el PC** conserva el juego en la tarjeta. La carpeta predeterminada es `%USERPROFILE%\TRIMUI Backups`. Para cambiarla, elige un destino en **Biblioteca del PC → Gestionar carpetas → Cambiar carpeta** y pulsa **Guardar ajustes**.
- Para liberar espacio, elige **Copiar al PC y retirar de la consola**. La aplicación verifica la copia con SHA-256 antes de retirar los archivos. Los archivos compartidos se quedan en la tarjeta.
- Si tienes una partida guardada en un archivo aparte, pulsa **Importar partida** y comprueba el destino.

<details>
<summary>Ver captura · Archivos incluidos en la copia y opciones para retirar el juego</summary>

![Archivos incluidos en la copia y opciones para retirar el juego](docs/screenshots/es-backup.png)

</details>

### 3. Añade o restaura un juego

- Abre **Juegos → Añadir juego** y elige la plataforma para ver las extensiones admitidas. Al seleccionar el archivo, la aplicación lo comprueba automáticamente en segundo plano según la plataforma elegida. También puedes añadir una portada.
- Si aparece **Formato verificado**, comprueba la ruta y pulsa **Copiar a la consola**. Si aparece **Requiere revisión**, pulsa **Copiar de todos modos** solo si sabes que el juego es para esa plataforma. Si aparece **No se puede copiar**, corrige el problema y pulsa **Volver a comprobar**.
- Para juegos con varias pistas en plataformas compatibles con CUE, selecciona el archivo `.cue` para incluir los archivos `.bin` que indica. Aunque la comprobación sea correcta, prueba el juego en la consola. Su funcionamiento depende del emulador y la BIOS.
- En **Biblioteca del PC**, selecciona una copia y pulsa **Restaurar juego y partidas**. Si la misma ROM sigue en su ubicación original, puedes elegir **Restaurar solo partidas**. Antes de sustituir una partida, la aplicación hace una copia del juego actual en el PC.
- Mantén la consola conectada hasta que termine la transferencia. Expulsa la unidad de forma segura en Windows y, si hace falta, actualiza la lista de juegos en la consola.

<details>
<summary>Ver capturas · Formato verificado y plataforma incorrecta</summary>

![Juego con formato verificado en la pantalla Añadir juego](docs/screenshots/es-install.png)

![Copia bloqueada porque se ha seleccionado GBA y el ZIP solo contiene un juego de GB](docs/screenshots/es-check.png)

</details>

<details>
<summary>Ver captura · Restaurar un juego y sus partidas</summary>

![Restaurar un juego y sus partidas](docs/screenshots/es-restore.png)

</details>

### 4. Guías de la consola y de la aplicación

Abre **Guía de uso** y elige **Consola** o **Aplicación**. Ambas guías están disponibles en el idioma que hayas elegido, sin conexión a Internet ni a la consola.

- **Consola** explica los controles, los ajustes y cómo guardar partidas. En **Botones y puertos**, pulsa un botón del dibujo para ver su función. La guía se basa en el firmware original. Si usas CrossMix-OS, comprueba la versión indicada en **Atajos de CrossMix**.
- **Aplicación** explica paso a paso cómo añadir juegos, liberar espacio con copias de seguridad y restaurar juegos y partidas. El botón al final de cada tema abre la pantalla correspondiente.
- Pulsa **F1** en Juegos, Emuladores, Panel de actividad o Biblioteca del PC para abrir la ayuda de esa pantalla.
- Pulsa **Ctrl+F** para buscar en los títulos y el texto de la pestaña actual. Usa **Anterior** y **Siguiente** para recorrer los resultados. Cada pestaña conserva la búsqueda y el punto de lectura al cambiar de una a otra.
- Pulsa **Ampliar** para ver la captura completa de la aplicación o el esquema de la consola. El marco verde menta señala el control. Usa **Ctrl+1** para ver el tamaño real, **Ctrl+0** para ajustar a la ventana y **Esc** para volver.

<details>
<summary>Ver captura · Guía de la consola</summary>

![Dibujo interactivo de la Smart Pro con la función del botón MENU](docs/screenshots/es-guide.png)

</details>

<details>
<summary>Ver captura · Guía de la aplicación</summary>

![Guía para liberar espacio con una copia de seguridad y botón para abrir Juegos](docs/screenshots/es-app-guide.png)

</details>

### 5. Herramientas

Si no cabe un juego nuevo, pulsa **Liberar espacio**. La aplicación copia los juegos seleccionados al PC, verifica las copias y los retira de la tarjeta. Al volver, se repite la comprobación del juego nuevo. Revisa el resultado y confirma la copia.

![Herramientas](docs/screenshots/es-tools.png)

<details>
<summary>Favoritos y notas</summary>

En Juegos, abre Todos los juegos para filtrar por favoritos, actividad reciente, juegos completados o una colección.

1. **Anota tus avances**  Elige un juego y abre Notas del juego. Cambia el nombre visible, puntúa el juego, márcalo como completado o añade una nota. Pulsa Guardar en el PC.
2. **Distingue los favoritos**  Favoritos reúne las estrellas de la consola y las del PC. Si quitas la estrella del PC en las notas, se conserva la de la consola.
3. **Crea una colección**  En Herramientas, abre Mis colecciones y pulsa Nueva colección. Ponle nombre, marca varios juegos y pulsa Guardar en el PC.
4. **Consulta tus avances**  En Panel de actividad, abre Por periodo y elige un intervalo. Verás cuánto han aumentado el tiempo de juego y las ejecuciones desde el primer análisis en este PC.

La fecha indica cuándo detectó el PC los cambios. Es posible que jugaras antes. El nombre visible conserva el nombre original del archivo.

![Mis colecciones](docs/screenshots/es-collections.png)

![Notas del juego](docs/screenshots/es-notes.png)

</details>

<details>
<summary>Completar portadas</summary>

Abre Buscar portadas en Herramientas para buscar primero nombres similares en la tarjeta. También puedes empezar desde la ficha del juego.

1. **Revisa la sugerencia**  Selecciona un juego para ver la portada propuesta. Con Elegir del PC puedes usar tu propia imagen.
2. **Busca en línea**  Elige la plataforma y el tipo de imagen y pulsa Buscar en Libretro. La aplicación obtiene el catálogo de GitHub y descarga las imágenes al verlas o guardarlas.
3. **Comprueba la edición**  Si hay varias opciones, usa el menú bajo la imagen. Comprueba la región y la edición, y marca una a una las portadas o todas las sugerencias visibles.
4. **Guarda las portadas**  Pulsa Guardar selección y revisa los archivos. Se añaden imágenes PNG y se conservan los archivos existentes.

El límite es de 12 MiB y 32 megapíxeles por imagen. Las portadas se ajustan a un máximo de 540 × 400 píxeles sin cambiar las proporciones.

![Buscar portadas](docs/screenshots/es-art.png)

</details>

<details>
<summary>Espacio y tarjetas</summary>

Abre Almacenamiento en Herramientas para liberar espacio, revisar los archivos o cambiar a una tarjeta SD de mayor capacidad.

1. **Libera espacio**  Marca juegos, consulta el espacio estimado y pulsa Revisar selección. Al confirmar, se verifican las copias del PC antes de retirar los juegos. Se excluyen los favoritos y se conservan los archivos compartidos.
2. **Revisa la biblioteca**  En Revisar biblioteca, pulsa Iniciar revisión para buscar duplicados, ZIP dañados, referencias de disco rotas y portadas que faltan. Dos juegos idénticos pueden tener partidas distintas.
3. **Copia la tarjeta SD**  Elige la raíz de una tarjeta nueva y vacía o una carpeta vacía del PC. Comprueba el origen y el destino y pulsa Copiar y verificar.

La copia incluye los archivos ocultos y los ajustes. Se conserva el original sin formatear ni clonar particiones. Guarda la tarjeta original hasta probar la nueva en la consola.

![Almacenamiento](docs/screenshots/es-storage.png)

</details>

<details>
<summary>Historial de partidas</summary>

Abre Historial de partidas en Herramientas para guardar versiones de las partidas asociadas a tus juegos en la carpeta de copias del PC.

1. **Activa las copias para esta tarjeta**  Marca la opción de copiar partidas modificadas al conectar esta tarjeta. Pulsa Copiar ahora para guardar el progreso actual. Configura cada tarjeta por separado.
2. **Recupera una versión anterior**  Busca por juego o archivo y comprueba la fecha y la ranura. Para usar Restaurar solo partidas, el archivo del juego instalado debe tener el mismo hash y debe existir la ranura original.
3. **Guarda otra copia en el PC**  Las partidas compartidas solo se pueden recuperar con Exportar archivo. Elige un nombre nuevo en el PC para conservar los archivos existentes.

Para guardar también el juego, pulsa Crear copia en el PC en su ficha. Si cambias la carpeta de copias, vuelve a elegir la anterior para ver su historial.

![Historial de partidas](docs/screenshots/es-saves.png)

</details>

<details>
<summary>Consultar el firmware</summary>

Abre Herramientas → Consola y firmware para consultar la versión oficial de la TG5040. Si hay una tarjeta conectada, también verás el espacio libre.

1. **Confirma el modelo**  En la consola, abre Ajustes → Información del dispositivo. Marca la casilla solo si tienes una TRIMUI SMART PRO (TG5040).
2. **Compara las versiones**  Escribe la versión con tres números separados por puntos, por ejemplo 1.1.1, y pulsa «Consultar versión». Deja el campo vacío para ver solo la última versión oficial.
3. **Consulta las novedades**  Lee los cambios y comprueba el modelo y los archivos en la página oficial de descargas. La aplicación no instala firmware en la consola.

La tarjeta por sí sola no indica la versión instalada. Desde la versión 1.1.0 puedes actualizar solo la lista de la plataforma en la que añadiste juegos.

![Consola y firmware](docs/screenshots/es-device.png)

</details>

<details>
<summary>Transferir por Wi-Fi</summary>

Esta función experimental requiere la misma red Wi-Fi, SFTP e inicio de sesión con contraseña. La compatibilidad con SSH no garantiza que la consola tenga SFTP.

1. **Prepara la conexión**  Cierra el juego y sal del modo de almacenamiento USB. En Herramientas → Transferencia Wi-Fi, escribe la IPv4 privada y el puerto de la consola. Pulsa «Ver clave del servidor».
2. **Verifica la clave**  Compara la huella SHA-256 con la de los ajustes de SSH de la consola o la de un administrador de confianza. Desconecta si no puedes verificarla. Inicia sesión solo si coincide.
3. **Copia un archivo**  Abre con doble clic una plataforma dentro de Roms o una carpeta de partidas. Copia un archivo al PC o a la consola. Los archivos existentes se conservan.
4. **Sincroniza partidas**  En una carpeta de partidas, pulsa «Sincronizar partidas» y elige una carpeta del PC. Revisa la lista y copia los archivos que faltan en ambos sentidos. Se omiten los conflictos y las subcarpetas.

No se guardan tus credenciales. Usa USB para juegos con varios archivos, copias completas o si no puedes acceder a /mnt/SDCARD.

![Transferencia Wi-Fi](docs/screenshots/es-wifi.png)

</details>

[↑ Volver arriba](#trimui-smart-pro-manager)

---

<a name="guide-ru"></a>

## Русский

Узнайте, сколько места на консоли. Переносите игры на ПК и возвращайте их вместе с сохранениями.

**[Скачать TRIMUI-Manager.exe · Windows x64](https://github.com/poplar0713/trimui-smart-pro-manager/releases/latest/download/TRIMUI-Manager.exe)**

Запустите файл двойным щелчком. Устанавливать программу или Python не нужно.

> **Для пользователей Windows** · В исправленной версии v1.7.3 нажмите «Проверить обновления». Если вы скачали EXE до переименования репозитория, поиск обновлений не работает. Дождитесь окончания передачи файлов, закройте приложение и один раз замените EXE файлом по ссылке выше.

<a name="macos-ru"></a>

**[⬇ Скачать DMG для macOS · Apple Silicon · v1.7.4](https://github.com/poplar0713/trimui-smart-pro-manager/releases/download/v1.7.4/TRIMUI-Manager-macOS-arm64.dmg)**

Работает на компьютерах Mac с чипом Apple (M1 или новее) и macOS 26 или новее. Компьютеры Mac с процессором Intel не поддерживаются.

<details>
<summary>Первый запуск на Mac · Разрешения · Обновления</summary>

Версия для Mac не заверена Apple, поэтому при первом запуске её нужно разрешить вручную.

1. Откройте DMG и перетащите **TRIMUI Manager** в папку **Программы**. Запускайте приложение из папки «Программы», а не из DMG.
2. Если появится предупреждение о том, что приложение нельзя открыть, нажмите **Готово**.
3. Сразу после этого откройте **Системные настройки → Конфиденциальность и безопасность**, прокрутите до раздела **Безопасность** и нажмите **Все равно открыть** (Open Anyway). Введите пароль и ещё раз нажмите **Все равно открыть**. В дальнейшем приложение будет открываться сразу.
4. Если macOS сообщает только, что приложение повреждено, а кнопки **Все равно открыть** нет, убедитесь, что файл скачан из раздела Releases этого репозитория. Затем выполните в Терминале команду ниже и снова откройте приложение.

```
xattr -dr com.apple.quarantine "/Applications/TRIMUI Manager.app"
```

**Разрешения**  Когда приложение впервые читает SD-карту, macOS запрашивает доступ к файлам на съёмном томе. Нажмите **Разрешить**. Разрешите и доступ к локальной сети, когда ищете консоль для передачи по Wi-Fi. Если вы отказали, включите TRIMUI Manager в разделах **Файлы и папки** и **Локальная сеть** в **Системные настройки → Конфиденциальность и безопасность**.

**SD-карта**  Приложение находит карту при подключении. Если этого не произошло, нажмите **Выбрать диск** и выберите корневую папку карты на боковой панели Finder. Перед отключением карты извлеките её в Finder (⏏).

**Скрытые файлы**  При копировании файлов на карту через Finder могут появиться скрытые файлы, имена которых начинаются с `._`. При передаче через приложение такие файлы не создаются. Если они видны в списке на консоли, выполните в Терминале `dot_clean -m /Volumes/ИМЯ_КАРТЫ`.

**Обновления**  Приложение для Mac проверяет новые версии при запуске, но не устанавливает их само. Когда выйдет новая версия, скачайте DMG по ссылке выше и замените приложение в папке «Программы». Настройки и резервные копии (по умолчанию в папке `TRIMUI Backups` в вашей домашней папке) сохранятся. При первом запуске новой версии может снова понадобиться выполнить шаги 2 и 3.

</details>

**v1.7.4** · После установки или восстановления игры приложение проверяет, появилась ли она в списке на консоли. На вкладке «Исправить список» выберите недостающие игры. Приложение сохранит резервную копию исходного списка на ПК, проверит её и добавит только выбранные игры.

<details>
<summary>Игры на ПК · Синхронизация · BIOS · Передача по Wi-Fi</summary>

Упорядочивайте игры на ПК без подключения консоли. Подключите её и перенесите только нужные игры.

**Игры на ПК**  Путь к резервным копиям указан вверху. Нажмите «Открыть папку», чтобы посмотреть файлы в Проводнике, или «Управление папками», чтобы настроить библиотеку.

- **Папка копий**  Нажмите «Сменить папку», чтобы выбрать место для копий. Кнопка «По умолчанию» вернёт исходный путь. Прежние копии останутся на месте.
- **Файлы игр на ПК**  Выберите платформу или оставьте автоопределение. Нажмите «Добавить файлы» или «Добавить папку» либо перетащите файлы и папки в список. Команда «Убрать из списка» сохраняет оригиналы на диске.

Выберите отдельные папки для игр и копий, не вкладывая их друг в друга. Нажмите «Сохранить настройки». Откройте игру, чтобы изменить обложку или заметки. Добавление игр сохраняет только пути к файлам. Чтобы увидеть старые копии, снова выберите прежнюю папку и нажмите «Сохранить настройки».

![Управление папками](docs/screenshots/ru-folders.png)

**Синхронизация**

1. Подключите карту и откройте «Синхронизация» на боковой панели. Отметьте игры вручную или нажмите «Синхронизация с ПК». К выбранным играм добавятся видимые строки «Только на ПК» и «Только на консоли». Передача ещё не начнётся.
2. `SD → PC` создаёт на ПК копию игры и найденных сохранений. `PC → SD` устанавливает игру или восстанавливает копию. Синхронизация не удаляет игры.
3. Если указано «Сохранения отличаются», выберите строку и задайте направление вручную. Перед заменой сохранения на карте приложение делает на ПК копию игры и текущих сохранений.
4. Скрытые фильтром игры остаются выбранными. Проверьте свободное место на ПК и карте. Нажмите «Проверить изменения», проверьте весь список и запустите передачу кнопкой «Выполнить выбранное».

![Синхронизация](docs/screenshots/ru-sync.png)

**Добавить игры**  Перетащите файлы или папки в раздел «Игры» либо выберите «… → Добавить игры». При необходимости укажите платформу вручную. Проверьте результаты и объём, необходимый для всех игр. Игры, не требующие дополнительной проверки, уже отмечены. Снимите отметки с тех, которые не хотите устанавливать.

**Проверить копии**  В разделе «Игры на ПК → … → Проверить копии» можно сверить хеши SHA-256 без карты. Проверьте список отсутствующих и повреждённых файлов и дату последней проверки.

**Подобрать игры**

В разделе «Освободить место» нажмите «Подобрать игры». При желании включите «Сначала пройденные». Избранное и игры, запущенные за последние 30 дней, исключены. Флажок «+ Дата неизвестна» добавляет в подборку игры без даты запуска. Возможно, вы в них играли. Перед копированием и удалением проверьте список.

**Инструменты → Определение игр и BIOS**  Нажмите «Выбрать файл игры» и выберите ISO или CSO для PSP. Название и ID игры можно прочитать из файла без каталога. Для сверки контрольных сумм выберите платформу, затем «Скачать каталог» для каталога Libretro или «Импорт DAT» для файла DAT или XML. Для ISO и CSO на PSP нажмите «Проверить контрольную сумму». При наличии каталога остальные игры проверяются автоматически. Отсутствие совпадений не означает, что файл повреждён. На вкладке BIOS указаны нужные файлы и пути. Для общего поиска обложек выберите «Все платформы». Сначала просмотрите сомнительные варианты.

PPSSPP · Для игр PSP отдельный BIOS не нужен. Проверка BIOS только читает файлы поддерживаемых ядер на подключённой карте. Проверьте запуск на консоли.

![Инструменты → Определение игр и BIOS](docs/screenshots/ru-bios.png)

**Инструменты → Списки игр**  Выберите систему и измените названия или загрузите их из `gamelist.xml`. Меняются только имеющиеся записи штатного `cache7`. Исходный кеш сохраняется на ПК. Обновление списка на консоли может сбросить названия. Историю игр можно экспортировать в CSV или HTML, а коллекции передавать в JSON.

![Инструменты → Списки игр](docs/screenshots/ru-lists.png)

**Исправить список игр на консоли**  После копирования приложение проверяет, появились ли игры в списке. Откройте «Инструменты → Списки игр → Исправить список», выберите платформу и отметьте пропущенные игры. Нажмите «Добавить выбранные игры», затем «Добавить в список». Сначала приложение сохранит копию исходного списка на ПК. Если исправление недоступно, на консоли выберите Game → MENU → Refresh Roms.

![Исправить список игр на консоли](docs/screenshots/ru-repair.png)

**[Передача по Wi-Fi · mDNS](docs/screenshots/ru-wifi.png)**  Нажмите «Найти консоли», чтобы увидеть устройства с mDNS в той же сети Wi-Fi. Если консоли нет в списке, введите IP-адрес. Сохраните адрес и отпечаток ключа, чтобы при следующем открытии окна приложение попыталось подключиться снова. Каждый раз сверяйте отпечаток и входите вручную. После входа по SFTP откройте «Состояние консоли». Данные обновляются каждые 3 секунды. Прочерк (—) означает отсутствие данных.

Кнопками `A− / A+` в руководстве или инструментах можно изменить размер текста. Приложение запомнит настройку для обоих разделов.

</details>

Внизу слева выберите язык приложения и обоих руководств. Язык консоли не изменится. Сохранитесь и выйдите из игры. На консоли откройте App → USB Storage и подключите кабель USB для данных. Если используете картридер, полностью выключите консоль перед извлечением карты.

На снимках экрана показана тестовая библиотека.

![Игры](docs/screenshots/ru-library.png)

<details>
<summary>Подключение карты</summary>

**Подключение карты** — При запуске приложение ищет карту microSD от Smart Pro, подключённую к ПК.

1. **Подключите консоль** Сохранитесь и выйдите из игры. На консоли откройте App → USB Storage и подключите кабель USB для данных. Если используете картридер, полностью выключите консоль перед извлечением карты.
2. **Выберите карту** Если карт несколько или нужная не найдена, нажмите «Выбрать диск» сбоку. Укажите корень карты, где рядом находятся Roms и Emus.
3. **Проверьте место** Найдите надпись «Подключено», сверьте букву диска, свободное место и объём. После сканирования откройте «Игры».
4. **Безопасно отключите** Дождитесь завершения передачи и извлеките диск в Windows. Отключите кабель или выньте карту после разрешения Windows.

> **Примечание** В корне карты должны быть Roms и Emus, а также хотя бы одна из папок RetroArch или Imgs.

</details>

<details>
<summary>Знакомство с приложением</summary>

**Знакомство с приложением** — Руководство · Консоль / Приложение

1. **Выбор языка** Внизу слева выберите язык приложения и обоих руководств. Язык консоли не изменится.
2. **Управление играми** В разделе «Игры» нажмите обложку, чтобы увидеть файлы для копирования. Для возврата игры откройте «Игры на ПК».
3. **Справка** В разделах игр, эмуляторов, статистики и копий клавиша F1 открывает справку по экрану. В руководстве Ctrl+F ищет по текущей вкладке.

> **Примечание** Мало места? Прочитайте «Освободить место». О кнопках и настройках Smart Pro расскажет вкладка «Консоль».

Нажмите **Увеличить**, чтобы открыть снимок окна приложения или схему управления консолью. Нужный элемент выделен мятной рамкой. Нажмите **Ctrl+1** для исходного размера, **Ctrl+0** для подгонки по окну и **Esc** для возврата.

![Консоль](docs/screenshots/ru-guide.png)

![Инструкция по освобождению места после резервного копирования и кнопка перехода в раздел «Игры»](docs/screenshots/ru-app-guide.png)

</details>

<details>
<summary>Поиск игры · Поиск по эмулятору</summary>

**Поиск игры** — В разделе «Игры» можно найти игру или узнать, что занимает больше всего места.

1. **Поиск по имени** Нажмите Ctrl+F и введите часть названия игры или файла. Вверху показано число совпадений.
2. **Фильтры и сортировка** В меню «Все системы» выберите систему. Смените «По имени» на «По размеру», чтобы увидеть крупные игры первыми.
3. **Просмотр файлов** Нажмите обложку, чтобы увидеть систему, размер, сохранения и файлы. Наведите курсор на имя файла, чтобы узнать путь.

> **Примечание** Если результатов нет, нажмите «Сбросить фильтры», чтобы очистить поиск и увидеть все системы.

**Поиск по эмулятору** — В разделе «Эмуляторы» видны поддерживаемые системы и их игры.

1. **Выбор эмулятора** Выберите «По эмулятору» и введите название. Нажмите плитку, чтобы увидеть игры с этим эмулятором по умолчанию.
2. **Разделение систем** Вернитесь стрелкой слева вверху и выберите «По системе». Системы с одним эмулятором будут показаны отдельно.
3. **Сведения ⓘ** Нажмите ⓘ на плитке, чтобы увидеть описание системы, путь к играм, способы запуска и форматы с карты.

> **Примечание** Группы отражают стандартные настройки карты. Для отдельной игры на консоли мог быть выбран другой эмулятор.

![Эмуляторы](docs/screenshots/ru-emulators.png)

![О системе и эмуляторе](docs/screenshots/ru-emulator-info.png)

</details>

<details>
<summary>История игр</summary>

**История игр** — На трёх вкладках раздела «Статистика» можно посмотреть историю игр на карте. Нажмите на игру, чтобы узнать подробности, в том числе минимальное число подтверждённых запусков.

1. **Время игры** Видны только игры с учётом времени в RetroArch. Время может включать паузы.
2. **Недавние** Сначала идёт история консоли. Остальные игры сгруппированы по эмуляторам.
3. **Новые** Учитывается дата создания файла на карте, в том числе при восстановлении или повторном копировании.

> **Примечание** Вверху в блоке «Чаще всего запускали» показана игра с наибольшим числом запусков. В разделе «По периодам» виден прирост за выбранное время. Для обновления нажмите F5.

![История игр](docs/screenshots/ru-dashboard.png)

</details>

<details>
<summary>Добавление игры</summary>

**Добавление игры** — Проверьте свободное место сбоку. Даже после проверки испытайте игру на консоли. Запуск зависит от эмулятора и BIOS.

1. **Выбор системы** Откройте «Игры → Добавить игру» и укажите систему. В поле «Файл игры» видны допустимые расширения.
2. **Игра и обложка** Нажмите «Выбрать файл». Проверка для выбранной системы начнётся автоматически. Ниже можно добавить обложку PNG, JPG, JPEG, WebP или BMP.
3. **Результат проверки** При надписи «Копирование невозможно» исправьте причину и нажмите «Повторить». При предупреждении «Требуется проверка» выберите «Всё равно копировать», только если уверены в совместимости.
4. **Копирование** При надписи «Формат проверен» сверьте путь рядом со стрелкой и нажмите «На консоль». Не отключайте её до конца передачи.

> **Примечание** Для игры с несколькими дорожками выберите .cue, если система его поддерживает. Файлы .bin также копируются. Оставьте их по указанным в .cue путям.

![Добавление игры](docs/screenshots/ru-install.png)

![Результат проверки](docs/screenshots/ru-check.png)

</details>

<details>
<summary>Создание копии на ПК · Освободить место</summary>

**Создание копии на ПК** — Игра останется на карте. Для каждой копии на ПК создаётся отдельная папка.

1. **Выберите папку** Откройте «Игры на ПК → Управление папками → Сменить папку». Выберите папку на ПК за пределами карты и нажмите «Сохранить настройки».
2. **Проверьте сохранения** В разделе «Игры» нажмите обложку. Копируются только сохранения из списка. Остальные скопируйте отдельно.
3. **Создайте копию** Нажмите «Создать копию на ПК». После передачи сверьте название и дату в разделе «Игры на ПК».

> **Примечание** Смена папки не перемещает копии. Чтобы увидеть старые копии, снова выберите прежнюю папку.

**Освободить место** — Чтобы добавить новую игру, перенесите на ПК ту, в которую редко играете.

1. **Выберите игру** В разделе «Игры» выберите «По размеру» и нажмите обложку. Убедитесь, что нужные сохранения есть в списке и на ПК хватает места.
2. **Подтвердите удаление** Нажмите «Создать копию и удалить с консоли». Сверьте файлы и папку копий, затем нажмите ту же кнопку ещё раз.
3. **Проверьте место** Перед удалением сверяются хеши SHA-256 оригиналов и копий. Общие файлы остаются на карте. Свободное место видно сбоку.

> **Примечание** Если связи файлов неясны, удаление недоступно. Кнопкой «Создать копию на ПК» можно сохранить перечисленные файлы.

![Создание копии на ПК · Освободить место](docs/screenshots/ru-backup.png)

</details>

<details>
<summary>Восстановление игры · Возврат сохранений</summary>

**Восстановление игры** — Верните игру с сохранениями на прежнее место. Копия останется на ПК.

1. **Выберите копию** Подключите карту. Найдите игру в разделе «Игры на ПК». Если копий несколько, выберите нужную по дате.
2. **Проверьте сохранения** Перед заменой сохранения текущая игра копируется на ПК. Общие сохранения на карте останутся без изменений.
3. **Сверьте файлы** Нажмите «Восстановить игру и сохранения». Сверьте файлы и целевой диск, затем подтвердите той же кнопкой.

> **Примечание** Если по тому же пути лежит другой файл игры, восстановление остановится. Проверьте путь в сообщении и отдельно скопируйте игру с карты.

**Возврат сохранений** — Вернитесь к более раннему моменту, сохранив саму игру на карте.

1. **Выбор копии** Подключите карту и дождитесь окончания проверки. В разделе «Игры на ПК» выберите копию по дате.
2. **Проверка сохранений** При наличии сохранений нажмите «Восстановить только сохранения». Сверьте список файлов и диск.
3. **Подтверждение** Снова нажмите «Восстановить только сохранения». Перед заменой отличающегося сохранения игра копируется на ПК. Общие сохранения заменить нельзя.

> **Примечание** В исходной папке должен быть тот же файл игры. Если игра удалена, выберите «Восстановить игру и сохранения».

**Импорт сохранения** — Перенесите отдельный файл сохранения с ПК.

1. **Игра и файл** В разделе «Игры» откройте игру, нажмите «Импорт сохранения» и выберите файл для этой игры и эмулятора.
2. **Место назначения** Выберите имеющуюся ячейку или «По имени файла» для файлов RetroArch, например .sav, .srm и .state. Сверьте путь у стрелки.
3. **Импорт** Нажмите «Импорт сохранения». Если в ячейке другое сохранение, перед заменой приложение скопирует текущую игру на ПК.

> **Примечание** PSP и NDS требуют готовой ячейки. Если её нет, сохранитесь на консоли и подключитесь снова. Общие файлы выбрать нельзя.

![Восстановление игры · Возврат сохранений](docs/screenshots/ru-restore.png)

</details>

<details>
<summary>Инструменты · Избранное и заметки</summary>

**Инструменты** — Откройте «Инструменты» слева. После проверки карты можно управлять играми и сохранениями.

1. **Порядок в играх** Объединяйте игры в разделе «Мои коллекции». Добавляйте недостающие изображения через «Поиск обложек».
2. **Место и сохранения** В разделе «Хранилище» можно найти дубликаты или перейти на новую карту. В «Истории сохранений» доступны прежние версии.
3. **Подключение** Сравните версии в разделе «Консоль и прошивка». Если консоль поддерживает SFTP, откройте «Передача по Wi-Fi» для обмена файлами.

> **Примечание** Если инструмент недоступен, проверьте подключение и сообщение внизу экрана.

**Избранное и заметки** — В разделе «Игры» откройте «Все игры» и выберите избранное, недавние, пройденные игры или коллекцию.

1. **Заметки** Выберите игру и откройте «Заметки». Укажите имя в списке, оценку, прохождение или заметку и нажмите «Сохранить на ПК».
2. **Звёзды** В избранном видны отметки консоли и ПК. Снятие звезды ПК в заметках не меняет избранное на консоли.
3. **Коллекция** В разделе «Инструменты → Мои коллекции» выберите «Новая коллекция». Дайте списку имя, отметьте игры и нажмите «Сохранить на ПК».
4. **Изменения** Откройте «Статистика → По периодам» и выберите период. Учитывается прирост времени и числа запусков после первой проверки на ПК.

> **Примечание** Дата показывает, когда ПК обнаружил изменения. Вы могли играть раньше. Имя в списке не меняет имя файла.

![Инструменты](docs/screenshots/ru-tools.png)

![Мои коллекции](docs/screenshots/ru-collections.png)

![Заметки](docs/screenshots/ru-notes.png)

</details>

<details>
<summary>Добавление обложек</summary>

**Добавление обложек** — Откройте «Инструменты → Поиск обложек». Сначала приложение ищет похожие имена файлов на карте. Можно начать и с карточки игры.

1. **Просмотр** Выберите игру, чтобы увидеть предложенную обложку. Нажмите «Выбрать на ПК» для своего изображения.
2. **Поиск в сети** Укажите систему и тип картинки. Нажмите «Искать в Libretro». Каталог загружается с GitHub, картинки — при просмотре или сохранении.
3. **Версия игры** Если вариантов несколько, откройте меню под картинкой. Проверьте регион и издание. Отметьте нужные обложки или все видимые совпадения.
4. **Запись на карту** Нажмите «Сохранить выбранные» и проверьте список. Обложки добавляются в PNG. Имеющиеся файлы не меняются.

> **Примечание** Допустимо до 12 МиБ и 32 Мп. Обложки сохраняются в пределах 540 × 400 пикселей с исходными пропорциями.

![Добавление обложек](docs/screenshots/ru-art.png)

</details>

<details>
<summary>Место и копия карты</summary>

**Место и копия карты** — Откройте «Инструменты → Хранилище», чтобы освободить место, проверить файлы или перейти на карту большего объёма.

1. **Освободить место** Выберите игры, сверьте объём и нажмите «Проверить выбор». После подтверждения копии на ПК проверяются до удаления с консоли. Избранное не предлагается. Общие файлы остаются.
2. **Проверка игр** Нажмите «Начать проверку», чтобы найти дубликаты, повреждённые ZIP, ошибки ссылок на диски и недостающие обложки. У одинаковых игр бывают разные сохранения.
3. **Копия SD-карты** Выберите пустой корень новой карты или пустую папку ПК. Сверьте источник и назначение. Нажмите «Копировать и проверить».

> **Примечание** Копируются и настройки, и скрытые файлы. Исходная карта не меняется. Форматирование и изменение разделов не выполняются. Сохраняйте оригинал до проверки новой карты на консоли.

![Место и копия карты](docs/screenshots/ru-storage.png)

</details>

<details>
<summary>История сохранений</summary>

**История сохранений** — В разделе «Инструменты → История сохранений» можно хранить версии связанных с играми файлов в папке копий на ПК.

1. **Автокопирование** Включите копирование изменённых сохранений при подключении карты. Для текущих данных нажмите «Создать копию». Каждая карта настраивается отдельно.
2. **Прежняя версия** Найдите игру или файл, сверьте дату и ячейку. Для команды «Восстановить только сохранения» должны совпадать хеш файла игры и исходная ячейка.
3. **Отдельная копия** Для общих сохранений доступен только «Экспорт файла». Выберите на ПК новое имя, чтобы сохранить имеющиеся файлы.

> **Примечание** Для копии самой игры нажмите «Создать копию на ПК» в карточке игры. После смены папки вернитесь к прежней, чтобы увидеть её историю.

![История сохранений](docs/screenshots/ru-saves.png)

</details>

<details>
<summary>Проверка прошивки</summary>

**Проверка прошивки** — Откройте «Инструменты → Консоль и прошивка». Здесь можно узнать официальную версию для TG5040 и свободное место на подключённой карте.

1. **Проверьте модель** На консоли откройте Settings → Device information. Ставьте отметку в приложении, только если у вас TRIMUI SMART PRO (TG5040).
2. **Сравните версии** Введите три числа через точки, например 1.1.1. Нажмите «Проверить прошивку». Оставьте поле пустым, чтобы увидеть только последнюю официальную версию.
3. **Изучите изменения** Прочитайте список изменений. Сверьте модель и файлы на официальном сайте загрузки. Приложение прошивку не устанавливает.

> **Примечание** По одной карте установленную версию определить нельзя. С версии 1.1.0 можно обновить список игр только для нужной системы.

![Проверка прошивки](docs/screenshots/ru-device.png)

</details>

<details>
<summary>Передача по Wi-Fi</summary>

**Передача по Wi-Fi** — Экспериментальная функция для устройств в одной сети Wi-Fi. На консоли нужны SFTP и вход по паролю. Поддержки SSH может оказаться недостаточно.

1. **Подготовка** Выйдите из игры и режима USB-накопителя. Откройте «Инструменты → Передача по Wi-Fi», введите частный IPv4-адрес консоли и порт. Нажмите «Показать ключ хоста».
2. **Проверка ключа** Сверьте отпечаток SHA-256 с данными из настроек SSH консоли или от доверенного администратора. Если проверить нельзя, отключитесь. Входите только при совпадении.
3. **Один файл** Двойным щелчком откройте папку системы в Roms или папку сохранений. Скопируйте файл на ПК или консоль. Имеющиеся файлы не заменяются.
4. **Синхронизация** В папке сохранений нажмите «Синхронизация» и выберите папку ПК. Проверьте список и скопируйте недостающие файлы в обе стороны. Конфликты и вложенные папки пропускаются.

> **Примечание** Данные входа не сохраняются. Используйте USB для игр из нескольких файлов и полных копий, а также если папка /mnt/SDCARD недоступна.

![Передача по Wi-Fi](docs/screenshots/ru-wifi.png)

</details>

<details>
<summary>Обновление приложения · Проблемы в приложении</summary>

**Обновление приложения** — Обновление приложения для Windows не меняет прошивку консоли.

1. **Поиск версии** Откройте «Обновления» сбоку и нажмите «Проверить обновления». В версии EXE проверка при запуске включена по умолчанию. Здесь её можно выключить.
2. **Установка** Дождитесь завершения передачи игр. Нажмите «Обновить и перезапустить». Приложение проверит хеш SHA-256 и перезапустится. Настройки и копии останутся на месте.
3. **Если произошла ошибка** Проверьте интернет и место на диске. Можно нажать «Скачать вручную» и запустить новый EXE с GitHub из папки ПК, доступной для записи.

> **Примечание** При запуске из исходного кода доступна только ручная проверка. Для обновления скачайте свежий код с GitHub.

**Проблемы в приложении** — Найдите подходящее описание неполадки.

1. **Карта не найдена** Проверьте, виден ли диск в Проводнике Windows. Нажмите «Выбрать диск» и укажите корень с папками Roms, Emus и хотя бы одной из папок RetroArch или Imgs.
2. **Нет игры** В разделе «Игры» очистите поиск, выберите «Все системы» и нажмите F5. В разделе «Эмуляторы» через ⓘ сверьте путь к играм и форматы.
3. **Ошибка передачи** Проверьте место и право записи на целевом диске. Для копий выберите другой диск, не карту. Если файлы изменились, нажмите F5.

> **Примечание** При обрыве передачи сохраните временную папку из сообщения об ошибке. Перед повторной попыткой проверьте копию на ПК и файлы на карте.

![Обновление приложения · Проблемы в приложении](docs/screenshots/ru-update.png)

</details>

[↑ Наверх](#trimui-smart-pro-manager)

---

<a name="guide-pt"></a>

## Português (Brasil)

Confira o espaço no console, guarde jogos no PC e restaure as partidas quando quiser voltar a jogar.

**[Baixar TRIMUI-Manager.exe · Windows x64](https://github.com/poplar0713/trimui-smart-pro-manager/releases/latest/download/TRIMUI-Manager.exe)**

Clique duas vezes no arquivo para abrir o app. Não é preciso instalar o app nem o Python.

> **Para quem já usa o app no Windows** · Na versão corrigida da v1.7.3, clique em **Buscar atualizações**. O EXE baixado antes da mudança de nome do repositório não consegue buscar atualizações. Aguarde o fim das transferências, feche o app e substitua esse EXE uma vez pelo arquivo do link acima.

<a name="macos-pt"></a>

**[⬇ Baixar o DMG para macOS · Apple Silicon · v1.7.4](https://github.com/poplar0713/trimui-smart-pro-manager/releases/download/v1.7.4/TRIMUI-Manager-macOS-arm64.dmg)**

Funciona em Macs com Apple Silicon (M1 ou posterior) e macOS 26 ou posterior. Macs com processador Intel não são compatíveis.

<details>
<summary>Primeiro uso no Mac · Permissões · Atualizações</summary>

A versão para Mac não é autenticada pela Apple, então você precisa permitir que ela abra na primeira vez.

1. Abra o DMG e arraste o **TRIMUI Manager** para a pasta **Aplicativos**. Abra o app pela pasta Aplicativos, não pelo DMG.
2. Se aparecer um aviso de que o app não pode ser aberto, clique em **OK**.
3. Em seguida, abra **Ajustes do Sistema → Privacidade e Segurança**, role até **Segurança** e clique em **Abrir Mesmo Assim** (Open Anyway). Digite sua senha e clique em **Abrir Mesmo Assim** de novo. Depois disso, o app abre normalmente.
4. Se o macOS disser apenas que o app está danificado e **Abrir Mesmo Assim** não aparecer, confirme que você baixou o arquivo na seção Releases deste repositório. Depois execute o comando abaixo no Terminal e abra o app de novo.

```
xattr -dr com.apple.quarantine "/Applications/TRIMUI Manager.app"
```

**Permissões**  Quando o app ler o cartão SD pela primeira vez, o macOS vai pedir acesso aos arquivos de um volume removível. Clique em **Permitir**. Permita também o acesso à rede local ao procurar o console para transferências por Wi-Fi. Se você recusou, ative o TRIMUI Manager em **Arquivos e Pastas** e **Rede Local**, em **Ajustes do Sistema → Privacidade e Segurança**.

**Cartão SD**  O app encontra o cartão quando você o conecta. Se isso não acontecer, clique em **Selecionar unidade** e escolha a pasta raiz do cartão na barra lateral do Finder. Ejete o cartão no Finder (⏏) antes de desconectá-lo.

**Arquivos ocultos**  Copiar arquivos para o cartão pelo Finder pode criar arquivos ocultos com nomes que começam com `._`. Arquivos transferidos pelo app não recebem esses arquivos. Se esses itens aparecerem no console, execute `dot_clean -m /Volumes/NOME_DO_CARTAO` no Terminal.

**Atualizações**  O app para Mac verifica novas versões ao abrir, mas não as instala. Quando sair uma nova versão, baixe o DMG pelo link acima e substitua o app na pasta Aplicativos. Suas configurações e backups (por padrão em `TRIMUI Backups`, na sua pasta de início) continuam onde estão. Talvez seja preciso repetir os passos 2 e 3 na primeira vez que abrir a nova versão.

</details>

**v1.7.4** · Depois de instalar ou restaurar um jogo, o app verifica se ele aparece na lista do console. Em **Reparar lista**, escolha os jogos que faltam. O app salva e verifica um backup da lista original no PC antes de adicionar apenas os jogos selecionados.

<details>
<summary>Biblioteca do PC · Sincronizar · BIOS · Transferência Wi-Fi</summary>

Organize seus jogos no PC mesmo com o aparelho desconectado. Ao conectar, transfira apenas os jogos que escolher.

**Biblioteca do PC**  O caminho dos backups aparece no alto da tela. Clique em **Abrir pasta** para ver os arquivos no Explorador ou em **Gerenciar pastas** para configurar a biblioteca.

- **Pasta de backups**  Clique em **Alterar pasta** para escolher o destino ou em **Usar padrão** para voltar ao caminho inicial. Os backups anteriores permanecem na pasta de origem.
- **Arquivos de jogos no PC**  Escolha a plataforma ou mantenha a detecção automática. Use **Adicionar arquivos** ou **Adicionar pasta**. Você também pode arrastar os itens para a lista. **Remover só da lista** mantém os originais no PC.

Use pastas separadas para os backups e os jogos, sem colocar uma dentro da outra. Clique em **Salvar configurações**. Abra um jogo para editar a capa e as notas. Adicionar um jogo só registra o caminho do arquivo. Para ver os backups anteriores, selecione a pasta antiga e clique em **Salvar configurações**.

![Gerenciar pastas](docs/screenshots/pt-folders.png)

**Sincronizar**

1. Conecte o cartão e abra **Sincronizar** na barra lateral. Marque os jogos manualmente ou clique em **Sincronizar com o PC** para acrescentar à seleção os jogos visíveis com o status **Só no PC** ou **Só no aparelho**. A transferência ainda não começa.
2. `SD → PC` faz backup do jogo e dos saves encontrados. `PC → SD` instala o jogo ou restaura o backup. A sincronização não exclui jogos.
3. Se aparecer **Saves diferentes**, selecione a linha e escolha o sentido da cópia. Antes de substituir um save no cartão, o aplicativo faz backup do jogo e dos saves atuais no PC.
4. Os jogos ocultos pelos filtros continuam selecionados. Confira o espaço livre no PC e no cartão. Clique em **Revisar alterações** para ver a lista completa e em **Aplicar seleção** para iniciar a transferência.

![Sincronizar](docs/screenshots/pt-sync.png)

**Adicionar jogos**  Arraste arquivos ou pastas para Jogos ou use … → Adicionar jogos. Defina a plataforma quando houver dúvida e confira os resultados e o espaço total necessário. Os jogos que não precisam de outra verificação já vêm marcados. Desmarque os que quiser pular.

**Verificar backups**  Em Biblioteca do PC → … → Verificar backups, confira os hashes SHA-256 mesmo sem o cartão. Veja os arquivos ausentes ou danificados e a data da última verificação.

**Sugerir jogos**

Em **Liberar espaço**, clique em **Sugerir jogos** para liberar o espaço necessário. Se quiser, ative **Concluídos primeiro**. Os favoritos e os jogos usados nos últimos 30 dias ficam de fora. **+ Sem data** inclui os jogos sem data registrada. Você pode já ter jogado esses títulos, por isso confira a lista antes de confirmar o backup e a remoção.

**Ferramentas → Identificação de jogos e BIOS**  Use “Escolher arquivo do jogo” para ver o título e o ID de um jogo de PSP em ISO ou CSO sem catálogo. Para comparar as somas de verificação, escolha a plataforma e use “Baixar catálogo” para obter o catálogo do Libretro ou “Importar DAT” para abrir um DAT ou XML. Para arquivos ISO e CSO de PSP, clique em “Conferir checksum”. Com o catálogo salvo, os outros jogos são verificados automaticamente. A falta de correspondência não significa que o arquivo esteja danificado. A aba BIOS mostra os arquivos necessários e os caminhos. Ao buscar capas, selecione todas as plataformas e confira as sugestões incertas antes de marcá-las.

PPSSPP · Jogos de PSP não precisam de uma BIOS separada. A verificação de BIOS apenas lê os arquivos dos núcleos compatíveis no cartão conectado. Teste o jogo no aparelho.

![Ferramentas → Identificação de jogos e BIOS](docs/screenshots/pt-bios.png)

**Ferramentas → Listas de jogos**  Escolha um sistema e edite os nomes ou importe-os de `gamelist.xml`. Só as entradas existentes no `cache7` original são alteradas. O app salva um backup do cache no PC. Atualizar a lista no console pode redefinir os nomes. Exporte o histórico em CSV ou HTML e compartilhe coleções em JSON.

![Ferramentas → Listas de jogos](docs/screenshots/pt-lists.png)

**Reparar a lista de jogos do console**  Após a cópia, o aplicativo verifica se os jogos aparecem na lista. Abra “Ferramentas → Listas de jogos → Reparar lista”, escolha a plataforma e marque os jogos que faltam. Clique em “Adicionar jogos selecionados” e depois em “Adicionar à lista”. O aplicativo faz um backup da lista original no PC antes de alterá-la. Se o reparo não estiver disponível, escolha Game → MENU → Refresh Roms no console.

![Reparar a lista de jogos do console](docs/screenshots/pt-repair.png)

**[Transferência Wi-Fi · mDNS](docs/screenshots/pt-wifi.png)**  Buscar consoles lista os aparelhos que se anunciam por mDNS na mesma rede Wi-Fi. Se o seu não aparecer, digite o IP. Salve o endereço e a impressão digital da chave para tentar reconectar ao abrir a janela de novo. Confira a impressão digital e entre a cada conexão. Após entrar pelo SFTP, abra Estado do console. A tela é atualizada a cada 3 segundos. Um traço (—) indica que não há dados.

Use `A− / A+` no guia ou nas ferramentas para ajustar o tamanho do texto. O app salva a escolha para as duas telas.

</details>

O menu no canto inferior esquerdo muda o idioma do app e dos dois guias. O console mantém seu próprio idioma. Salve e saia do jogo, abra App → USB Storage e conecte um cabo USB de dados. Para usar um leitor, desligue o console antes de tirar o cartão.

As telas mostram uma biblioteca de exemplo.

![Jogos](docs/screenshots/pt-library.png)

<details>
<summary>Conectar o cartão</summary>

**Conectar o cartão** — Ao iniciar, o app procura um microSD do Smart Pro conectado ao PC.

1. **Conecte o console** Salve e saia do jogo, abra App → USB Storage e conecte um cabo USB de dados. Para usar um leitor, desligue o console antes de tirar o cartão.
2. **Escolha o cartão** Se houver vários cartões ou a detecção falhar, clique em Selecionar unidade e escolha a raiz que contém Roms e Emus.
3. **Confira o espaço** Verifique se aparece Conectado, a letra da unidade, o espaço livre e o total. Após a leitura, veja as capas em Jogos.
4. **Desconecte** Aguarde o fim das transferências e ejete a unidade no Windows. Retire o cabo ou o cartão após a confirmação.

> **Observação** Na raiz do cartão deve haver Roms e Emus e pelo menos uma destas pastas, RetroArch ou Imgs.

</details>

<details>
<summary>Conheça o app</summary>

**Conheça o app** — Guia de uso · Console / App para PC

1. **Escolha o idioma** O menu no canto inferior esquerdo muda o idioma do app e dos dois guias. O console mantém seu próprio idioma.
2. **Gerencie seus jogos** Em Jogos, clique na capa para conferir os arquivos do backup. Para restaurar, abra Biblioteca do PC.
3. **Peça ajuda** Pressione F1 na tela atual para abrir as instruções. No guia, Ctrl+F pesquisa na aba aberta.

> **Observação** Se o cartão estiver cheio, veja Liberar espaço. Para conhecer os botões do Smart Pro, consulte a aba Console.

Selecione **Ampliar** para ver a captura completa do aplicativo ou a ilustração do console. A borda verde-menta indica o controle. Use **Ctrl+1** para ver o tamanho real, **Ctrl+0** para ajustar à janela e **Esc** para voltar.

![Console](docs/screenshots/pt-guide.png)

![Guia para liberar espaço após o backup e botão para abrir Jogos](docs/screenshots/pt-app-guide.png)

</details>

<details>
<summary>Encontrar um jogo · Por emulador</summary>

**Encontrar um jogo** — Use Jogos para procurar um título ou descobrir o que ocupa mais espaço.

1. **Busque pelo nome** Pressione Ctrl+F e digite parte do título ou do nome do arquivo. Veja o total de resultados no alto.
2. **Filtre e ordene** Escolha um sistema em Todos os sistemas. Troque Por nome por Maiores primeiro para ver os maiores jogos.
3. **Confira os arquivos** Clique na capa para ver sistema, tamanho, partidas e arquivos. Passe o mouse sobre cada arquivo para ver o caminho.

> **Observação** Se não houver resultados, clique em Limpar filtros.

**Por emulador** — Abra Emuladores para conferir quais sistemas cada emulador atende e encontrar os jogos.

1. **Busque o emulador** Escolha Por emulador e procure pelo nome. Clique no bloco para ver os jogos que usam esse emulador por padrão.
2. **Separe os sistemas** Volte pela seta e escolha Por sistema. Assim é possível separar sistemas que usam o mesmo emulador.
3. **Veja os detalhes** Clique em ⓘ para consultar a descrição do sistema, a pasta de jogos, os formatos e as opções de início encontradas no cartão.

> **Observação** O agrupamento segue o padrão do cartão. Um jogo específico pode estar configurado no console para usar outro emulador.

![Emuladores](docs/screenshots/pt-emulators.png)

![Detalhes do sistema e do emulador](docs/screenshots/pt-emulator-info.png)

</details>

<details>
<summary>Histórico de jogos</summary>

**Histórico de jogos** — Nas três abas do Painel, consulte o histórico dos jogos do cartão. Clique em um jogo para ver os detalhes, incluindo o número mínimo de aberturas confirmadas.

1. **Tempo de jogo** Só aparece o tempo registrado pelo RetroArch, que pode incluir pausas.
2. **Recentes** A lista do console vem primeiro. Os demais jogos aparecem por emulador.
3. **Adicionados** A ordem segue a data de criação do arquivo no cartão, inclusive em restaurações e novas cópias.

> **Observação** “Mais aberturas” mostra o jogo que você abriu mais vezes. Em “Por período”, veja quantas aberturas foram registradas no intervalo escolhido. Pressione F5 para atualizar.

![Histórico de jogos](docs/screenshots/pt-dashboard.png)

</details>

<details>
<summary>Adicionar jogo</summary>

**Adicionar jogo** — Confira o espaço disponível. Teste o jogo no console, pois ele depende do emulador e da BIOS.

1. **Escolha o sistema** Em Jogos → Adicionar jogo, escolha o sistema. O campo Arquivo do jogo mostra as extensões aceitas.
2. **Escolha os arquivos** Clique em Escolher arquivo. A verificação começa automaticamente. Se quiser, adicione uma capa PNG, JPG, JPEG, WebP ou BMP.
3. **Leia o resultado** Se a cópia estiver bloqueada, corrija o problema e clique em Reverificar. Diante de um aviso, só use Copiar mesmo assim se tiver certeza da compatibilidade.
4. **Copie** Após a verificação, confira o caminho ao lado da seta e clique em Copiar para o console. Aguarde o fim da transferência.

> **Observação** Em jogos com várias faixas e suporte a CUE, escolha o .cue e mantenha os arquivos .bin nos caminhos indicados. O app os copia junto.

![Adicionar jogo](docs/screenshots/pt-install.png)

![Leia o resultado](docs/screenshots/pt-check.png)

</details>

<details>
<summary>Backup no PC · Liberar espaço</summary>

**Backup no PC** — Mantenha o jogo no cartão e guarde uma cópia em uma pasta própria no PC.

1. **Confira o destino** Acesse **Biblioteca do PC → Gerenciar pastas → Alterar pasta**. Escolha uma pasta no PC, fora do cartão, e clique em **Salvar configurações**.
2. **Revise as partidas** Em Jogos, clique na capa e confira os arquivos. Salve separadamente qualquer partida que não esteja na lista.
3. **Faça o backup** Clique em Fazer backup no PC. Ao terminar, confira o título e a data em Biblioteca do PC.

> **Observação** Alterar a pasta não move os backups anteriores. Volte à pasta antiga para vê-los.

**Liberar espaço** — Abra espaço para um jogo novo transferindo para o PC um jogo que você usa pouco.

1. **Escolha o jogo** Em Jogos, escolha Maiores primeiro e clique na capa. Confira as partidas listadas e o espaço no PC.
2. **Confirme a remoção** Clique em Fazer backup e remover do console. Confira os arquivos e o destino, depois clique de novo para confirmar.
3. **Consulte o espaço** Antes de remover os arquivos, o app compara os códigos SHA-256 dos originais e das cópias. Os compartilhados ficam no cartão. Confira a barra lateral.

> **Observação** Se houver dúvida sobre os arquivos associados, a remoção fica bloqueada. Fazer backup no PC continua disponível para os arquivos listados.

![Backup no PC · Liberar espaço](docs/screenshots/pt-backup.png)

</details>

<details>
<summary>Restaurar um jogo · Restaurar partidas</summary>

**Restaurar um jogo** — Devolva o jogo e as partidas aos caminhos originais no cartão. A cópia fica no PC.

1. **Escolha a cópia** Conecte o cartão e pesquise o título em Biblioteca do PC. Escolha pela data.
2. **Confira as partidas** Antes de substituir uma partida, o app faz backup do jogo atual no PC. Partidas compartilhadas que já estão no cartão são mantidas.
3. **Confirme** Clique em Restaurar jogo e partidas, confira a lista e a unidade e clique de novo para confirmar.

> **Observação** Se outro arquivo de jogo ocupar o mesmo caminho, a restauração para. Confira o caminho indicado e faça um backup separado do jogo no cartão.

**Restaurar partidas** — Volte a um ponto anterior sem tirar o jogo do cartão.

1. **Escolha a cópia** Conecte o cartão, aguarde a leitura e selecione a data em Biblioteca do PC.
2. **Revise a lista** Se o backup contiver partidas, clique em Restaurar só as partidas e confira os arquivos e o destino.
3. **Confirme** Clique de novo. Antes da troca, o app guarda o jogo atual no PC. Partidas compartilhadas não podem ser sobrescritas.

> **Observação** O arquivo do jogo deve ser idêntico e estar no caminho original. Se você o removeu, escolha Restaurar jogo e partidas.

**Importar partida** — Importe um arquivo de partida guardado à parte no PC.

1. **Escolha o jogo** Abra o jogo em Jogos, clique em Importar partida e selecione um arquivo compatível com o jogo e o emulador.
2. **Confira o destino** Selecione uma partida existente ou use Associar pelo nome do arquivo para .sav, .srm e .state do RetroArch. Confira a seta.
3. **Importe** Clique em Importar partida. Se já houver uma partida diferente, o app faz backup do jogo atual antes da troca.

> **Observação** PSP e NDS exigem um espaço de salvamento existente. Se necessário, salve primeiro no console e reconecte. Arquivos compartilhados não podem ser selecionados.

![Restaurar um jogo · Restaurar partidas](docs/screenshots/pt-restore.png)

</details>

<details>
<summary>Ferramentas · Favoritos e notas</summary>

**Ferramentas** — Abra Ferramentas no menu lateral. Aguarde a leitura do cartão para gerenciar jogos e partidas.

1. **Organize** Agrupe jogos em Minhas coleções. Use Buscar capas para preencher os espaços sem imagem.
2. **Gerencie o cartão** Em Armazenamento, procure duplicatas ou copie o cartão. Em Histórico de partidas, encontre versões anteriores.
3. **Conecte** Compare versões em Console e firmware. Se o console oferecer SFTP, use Transferência Wi-Fi.

> **Observação** Se uma ferramenta estiver indisponível, confira a conexão e a mensagem na parte inferior da tela.

**Favoritos e notas** — Em Jogos, abra Todos os jogos para filtrar por favoritos, atividade recente, jogos concluídos ou uma coleção.

1. **Faça anotações** Selecione o jogo e abra Notas do jogo. Edite o nome exibido, a avaliação, a conclusão e o progresso. Clique em Salvar no PC.
2. **Veja os favoritos** A lista inclui estrelas do console e do PC. Tirar a estrela do PC não altera os favoritos do console.
3. **Crie uma coleção** Em Ferramentas → Minhas coleções, clique em Nova coleção, dê um nome, marque os jogos e selecione Salvar no PC.
4. **Acompanhe o progresso** Em Painel → Por período, escolha o intervalo para ver aumentos de tempo e de aberturas desde a primeira leitura neste PC.

> **Observação** A data mostra quando o PC detectou a mudança, que pode ser posterior à partida. Alterar o nome exibido preserva o nome do arquivo.

![Ferramentas](docs/screenshots/pt-tools.png)

![Minhas coleções](docs/screenshots/pt-collections.png)

![Notas do jogo](docs/screenshots/pt-notes.png)

</details>

<details>
<summary>Capas ausentes</summary>

**Capas ausentes** — Abra Ferramentas → Buscar capas ou os detalhes de um jogo. O app procura nomes parecidos no cartão.

1. **Veja a prévia** Clique no jogo para conferir a sugestão. Use Escolher no PC para selecionar sua própria imagem.
2. **Pesquise online** Escolha o sistema e o tipo de imagem e clique em Buscar no Libretro. O catálogo vem do GitHub. Imagens são baixadas ao visualizar ou salvar.
3. **Confira a edição** Use o menu abaixo da prévia para ver opções. Confira região e edição antes de marcar uma ou todas as sugestões visíveis.
4. **Salve no cartão** Clique em Salvar seleção e revise os arquivos. O app adiciona capas PNG sem substituir as existentes.

> **Observação** O limite por imagem é 12 MiB e 32 megapixels. A capa mantém as proporções e cabe em 540 × 400 pixels.

![Capas ausentes](docs/screenshots/pt-art.png)

</details>

<details>
<summary>Espaço e cartão SD</summary>

**Espaço e cartão SD** — Em Ferramentas → Armazenamento, libere espaço, verifique arquivos ou migre para outro cartão.

1. **Libere espaço** Marque os jogos, veja o ganho estimado e clique em Revisar seleção. Após a confirmação, o app verifica os backups antes de remover os jogos. Favoritos ficam fora da lista e arquivos compartilhados ficam no cartão.
2. **Verifique a biblioteca** Em Verificar biblioteca → Iniciar verificação, procure duplicatas, ZIPs danificados, referências inválidas e capas ausentes. Jogos iguais podem ter partidas diferentes.
3. **Copie o cartão** Selecione a raiz vazia do cartão novo ou uma pasta vazia no PC. Confira origem e destino e clique em Copiar e verificar.

> **Observação** A cópia inclui ajustes e arquivos ocultos. Não formata nem altera partições. Guarde o original até testar o cartão novo no console.

![Espaço e cartão SD](docs/screenshots/pt-storage.png)

</details>

<details>
<summary>Histórico de partidas</summary>

**Histórico de partidas** — Em Ferramentas → Histórico de partidas, guarde versões dos arquivos vinculados na pasta de backups do PC.

1. **Ative por cartão** Ative o backup das partidas alteradas ao conectar este cartão. Use Fazer backup agora para guardar as atuais. Configure cada cartão separadamente.
2. **Restaure uma versão** Procure o jogo ou arquivo e confira data e espaço de salvamento. Para restaurar só as partidas, o jogo precisa ter o mesmo hash e o espaço original ainda deve existir.
3. **Exporte um arquivo** Partidas compartilhadas só podem ser exportadas. Use Exportar arquivo e escolha um nome novo no PC.

> **Observação** Para guardar também o jogo, abra os detalhes e use Fazer backup no PC. Para consultar o histórico de outra pasta, volte a selecioná-la.

![Histórico de partidas](docs/screenshots/pt-saves.png)

</details>

<details>
<summary>Firmware do console</summary>

**Firmware do console** — Em Ferramentas → Console e firmware, veja a versão oficial do TG5040 e o espaço livre do cartão conectado.

1. **Confirme o modelo** No console, abra Settings → Device Information. Só marque a caixa do app se for um TRIMUI SMART PRO (TG5040).
2. **Compare versões** Digite a versão, por exemplo 1.1.1, e clique em Verificar firmware. Deixe em branco para consultar só a versão oficial.
3. **Leia as notas** Confira as mudanças, o modelo e os arquivos na página oficial. O app não instala firmware.

> **Observação** O cartão por si só não identifica a versão instalada. A partir da versão 1.1.0, é possível atualizar a lista de um único sistema.

![Firmware do console](docs/screenshots/pt-device.png)

</details>

<details>
<summary>Transferência Wi-Fi</summary>

**Transferência Wi-Fi** — Recurso experimental para aparelhos na mesma rede Wi-Fi. O console precisa oferecer SFTP com senha. Só SSH pode não bastar.

1. **Prepare a conexão** Saia do jogo e do modo USB. Em Ferramentas → Transferência Wi-Fi, informe o IPv4 privado e a porta do console. Clique em Ver chave do servidor.
2. **Confira a chave** Compare a impressão digital SHA-256 com a dos ajustes SSH do console ou a fornecida por um administrador confiável. Só entre se forem iguais. Na dúvida, desconecte.
3. **Copie um arquivo** Clique duas vezes nas pastas para abrir um sistema em Roms ou uma pasta de partidas. Copie para o PC ou console. Arquivos existentes são preservados.
4. **Sincronize** Na pasta de partidas, clique em Sincronizar partidas e escolha a pasta do PC. Revise a lista e copie o que falta nos dois sentidos. Conflitos e subpastas ficam de fora.

> **Observação** Os dados de acesso não são salvos. Use USB para jogos com vários arquivos, backups completos ou se não houver acesso a /mnt/SDCARD.

![Transferência Wi-Fi](docs/screenshots/pt-wifi.png)

</details>

<details>
<summary>Atualizar o app · Resolver problemas</summary>

**Atualizar o app** — Atualize o app do Windows sem alterar o firmware do console.

1. **Busque atualizações** Abra Atualizações na barra lateral e clique em Buscar atualizações. O EXE faz essa consulta ao iniciar, a menos que você desative a opção.
2. **Atualize** Ao concluir as transferências, clique em Atualizar e reiniciar. O app verifica o SHA-256 e reinicia mantendo ajustes e backups.
3. **Se falhar** Confira a conexão e o espaço livre. Use Baixar manualmente para obter o EXE do GitHub e abra-o em uma pasta com permissão de gravação.

> **Observação** Se usar o código-fonte, a consulta é manual. Baixe o código mais recente no GitHub.

**Resolver problemas** — Identifique o sintoma no app antes de tentar novamente.

1. **Cartão não detectado** Confira a unidade no Explorador do Windows. Use Selecionar unidade e escolha a raiz com Roms, Emus e ao menos uma das pastas RetroArch ou Imgs.
2. **Jogo ausente** Em Jogos, limpe a busca, escolha Todos os sistemas e pressione F5. Em Emuladores, clique em ⓘ para conferir a pasta e os formatos.
3. **Falha na transferência** Verifique o espaço e as permissões no destino. Mantenha os backups em outra unidade. Se os arquivos mudaram, pressione F5.

> **Observação** Após uma interrupção, preserve a pasta temporária indicada no erro. Confira o backup no PC e os arquivos no cartão antes de tentar novamente.

![Atualizar o app · Resolver problemas](docs/screenshots/pt-update.png)

</details>

[↑ Voltar ao início](#trimui-smart-pro-manager)

---

<a name="guide-vi"></a>

## Tiếng Việt

Xem dung lượng còn lại, chuyển trò chơi sang PC rồi khôi phục cả trò lẫn bản lưu khi muốn chơi tiếp.

**[Tải xuống TRIMUI-Manager.exe · Windows x64](https://github.com/poplar0713/trimui-smart-pro-manager/releases/latest/download/TRIMUI-Manager.exe)**

Nhấp đúp vào tệp để mở ứng dụng. Không cần cài đặt ứng dụng hay Python.

> **Dành cho người đang dùng Windows** · Nếu dùng bản v1.7.3 đã sửa lỗi, hãy bấm **Kiểm tra cập nhật** trong ứng dụng. Tệp EXE tải trước khi kho mã đổi tên không thể kiểm tra cập nhật. Chờ truyền tệp xong, đóng ứng dụng rồi thay tệp EXE cũ bằng tệp tải từ liên kết trên. Bạn chỉ cần làm như vậy một lần.

<a name="macos-vi"></a>

**[⬇ Tải xuống DMG cho macOS · Apple Silicon · v1.7.4](https://github.com/poplar0713/trimui-smart-pro-manager/releases/download/v1.7.4/TRIMUI-Manager-macOS-arm64.dmg)**

Chạy trên máy Mac dùng chip Apple (M1 trở lên) với macOS 26 trở lên. Không hỗ trợ máy Mac dùng bộ xử lý Intel.

<details>
<summary>Mở lần đầu trên Mac · Quyền truy cập · Cập nhật</summary>

Bản Mac chưa được Apple công chứng, vì vậy bạn cần cho phép ứng dụng mở trong lần đầu tiên.

1. Mở tệp DMG và kéo **TRIMUI Manager** vào thư mục **Ứng dụng** (Applications). Hãy mở ứng dụng từ thư mục Ứng dụng, không mở trực tiếp từ DMG.
2. Nếu xuất hiện cảnh báo không thể mở ứng dụng, hãy bấm **Xong** (Done).
3. Ngay sau đó, mở **Cài đặt hệ thống → Quyền riêng tư & Bảo mật** (Privacy & Security), cuộn xuống mục **Bảo mật** và bấm **Vẫn mở** (Open Anyway). Nhập mật khẩu rồi bấm **Vẫn mở** thêm một lần nữa. Từ lần sau, ứng dụng sẽ mở bình thường.
4. Nếu macOS chỉ báo ứng dụng bị hỏng và không có nút **Vẫn mở**, hãy kiểm tra rằng bạn đã tải tệp từ mục Releases của kho mã này. Sau đó chạy lệnh dưới đây trong Terminal rồi mở lại ứng dụng.

```
xattr -dr com.apple.quarantine "/Applications/TRIMUI Manager.app"
```

**Quyền truy cập**  Khi ứng dụng đọc thẻ SD lần đầu, macOS sẽ hỏi quyền truy cập tệp trên ổ đĩa di động. Hãy bấm **Cho phép**. Khi tìm máy chơi game để truyền qua Wi-Fi, hãy cho phép cả quyền truy cập mạng cục bộ. Nếu lỡ từ chối, hãy bật TRIMUI Manager trong **Tệp & Thư mục** (Files & Folders) và **Mạng cục bộ** (Local Network) ở **Cài đặt hệ thống → Quyền riêng tư & Bảo mật**.

**Thẻ SD**  Ứng dụng tự tìm thẻ khi bạn kết nối. Nếu không thấy, hãy bấm **Chọn ổ đĩa** và chọn thư mục gốc của thẻ trong thanh bên của Finder. Hãy bấm đẩy ra (⏏) trong Finder trước khi rút thẻ.

**Tệp ẩn**  Khi chép tệp vào thẻ bằng Finder, các tệp ẩn có tên bắt đầu bằng `._` có thể được tạo thêm. Tệp truyền bằng ứng dụng không tạo ra các tệp này. Nếu thấy chúng trong danh sách trên máy, hãy chạy `dot_clean -m /Volumes/TEN_THE` trong Terminal.

**Cập nhật**  Bản Mac kiểm tra phiên bản mới khi khởi động nhưng không tự cài đặt. Khi có phiên bản mới, hãy tải DMG từ liên kết ở trên và thay thế ứng dụng trong thư mục Ứng dụng. Cài đặt và bản sao lưu (mặc định nằm trong `TRIMUI Backups` ở thư mục người dùng) vẫn được giữ nguyên. Khi mở phiên bản mới lần đầu, bạn có thể cần làm lại bước 2 và 3.

</details>

**v1.7.4** · Sau khi cài đặt hoặc khôi phục trò chơi, ứng dụng kiểm tra xem trò chơi đã có trong danh sách trên máy chơi game chưa. Trong mục **Sửa danh sách**, hãy chọn các trò chơi còn thiếu. Ứng dụng sẽ sao lưu danh sách gốc vào PC và kiểm tra bản sao lưu trước khi thêm các trò chơi bạn đã chọn.

<details>
<summary>Thư viện PC · Đồng bộ · BIOS · Truyền qua Wi-Fi</summary>

Bạn có thể sắp xếp trò chơi trên PC khi chưa kết nối máy chơi game. Khi kết nối, chỉ cần chép những trò bạn chọn.

**Thư viện PC**  Đường dẫn sao lưu hiện ở đầu màn hình. Bấm **Mở thư mục** để xem trong File Explorer hoặc **Quản lý thư mục** để thiết lập thư viện.

- **Thư mục sao lưu**  Bấm **Đổi thư mục** để chọn nơi lưu hoặc **Dùng mặc định** để trở về đường dẫn ban đầu. Các bản sao lưu trước đó vẫn ở vị trí cũ.
- **Tệp trò chơi trên PC**  Chọn hệ máy hoặc để ứng dụng tự nhận diện. Bấm **Thêm tệp** hoặc **Thêm thư mục**, hoặc kéo thả vào danh sách. Tùy chọn **Chỉ bỏ khỏi danh sách** giữ nguyên tệp gốc.

Chọn hai thư mục riêng cho bản sao lưu và trò chơi, không đặt thư mục này bên trong thư mục kia. Bấm **Lưu cài đặt**. Mở trò chơi để sửa ảnh bìa và ghi chú. Khi thêm trò chơi, ứng dụng chỉ ghi lại đường dẫn. Để xem các bản sao lưu trước đây, chọn lại thư mục cũ rồi bấm **Lưu cài đặt**.

![Quản lý thư mục](docs/screenshots/vi-folders.png)

**Đồng bộ**

1. Kết nối thẻ rồi mở **Đồng bộ** ở thanh bên. Đánh dấu từng trò hoặc bấm **Đồng bộ với PC** để chọn thêm các trò đang hiển thị với trạng thái **Chỉ trên PC** hoặc **Chỉ trên máy chơi game**. Lúc này ứng dụng chưa chuyển tệp.
2. `SD → PC` sao lưu trò chơi và dữ liệu lưu tìm thấy vào PC. `PC → SD` cài trò chơi hoặc khôi phục bản sao lưu. Đồng bộ không xóa trò chơi.
3. Nếu thấy **Dữ liệu lưu khác nhau**, chọn dòng đó và tự chọn hướng sao chép. Trước khi thay thế dữ liệu lưu trên thẻ, ứng dụng sao lưu trò chơi và dữ liệu lưu hiện tại vào PC.
4. Các trò bị bộ lọc ẩn vẫn được chọn. Kiểm tra dung lượng trống trên cả PC và thẻ. Bấm **Xem thay đổi** để xem toàn bộ danh sách, rồi bấm **Thực hiện mục đã chọn** để bắt đầu chuyển.

![Đồng bộ](docs/screenshots/vi-sync.png)

**Thêm nhiều trò chơi**  Thả tệp hoặc thư mục vào Trò chơi hoặc chọn … → Thêm nhiều trò chơi. Tự chọn hệ máy cho các trò chưa xác định, sau đó kiểm tra kết quả và tổng dung lượng cần thiết. Các trò không cần kiểm tra thêm được chọn sẵn. Bỏ chọn những trò bạn không muốn cài.

**Kiểm tra bản sao lưu**  Mở Thư viện PC → … → Kiểm tra bản sao lưu để đối chiếu mã SHA-256 ngay cả khi chưa cắm thẻ. Kiểm tra các tệp bị thiếu hoặc hỏng và ngày kiểm tra gần nhất.

**Gợi ý trò chơi**

Trong **Dọn bộ nhớ**, bấm **Gợi ý trò chơi** để tìm đủ chỗ trống. Bạn có thể bật **Ưu tiên đã hoàn thành**. Ứng dụng bỏ qua trò yêu thích và các trò đã chơi trong 30 ngày qua. **+ Không rõ ngày** cho phép gợi ý cả các trò không ghi ngày chơi. Có thể bạn đã chơi chúng, nên hãy xem lại danh sách trước khi sao lưu rồi gỡ khỏi thẻ.

**Công cụ → Nhận diện trò chơi và BIOS**  Bấm “Chọn tệp trò chơi” để xem tên và ID trò chơi trong tệp ISO hoặc CSO của PSP mà không cần danh mục. Để đối chiếu mã kiểm tra, hãy chọn hệ máy rồi bấm “Tải danh mục” để tải danh mục Libretro hoặc “Nhập DAT” để mở tệp DAT hoặc XML. Với tệp ISO và CSO của PSP, bấm “Đối chiếu mã kiểm tra”. Các trò chơi khác được đối chiếu tự động khi có danh mục. Không tìm thấy kết quả khớp không có nghĩa là tệp bị hỏng. Thẻ BIOS liệt kê các tệp cần thiết và đường dẫn. Khi tìm bìa, chọn tất cả hệ máy để tìm cùng lúc. Xem trước các kết quả chưa chắc chắn rồi mới chọn.

PPSSPP · Trò chơi PSP không cần BIOS riêng. Kiểm tra BIOS chỉ đọc các tệp của lõi được hỗ trợ trên thẻ đã kết nối. Hãy chạy thử trò chơi trên máy.

![Công cụ → Nhận diện trò chơi và BIOS](docs/screenshots/vi-bios.png)

**Công cụ → Danh sách trò chơi**  Chọn hệ máy rồi sửa tên hoặc nhập từ `gamelist.xml`. Ứng dụng chỉ sửa mục có sẵn trong `cache7` gốc và sao lưu bộ nhớ đệm vào PC. Làm mới danh sách trên máy có thể đặt lại tên. Bạn có thể xuất lịch sử chơi sang CSV hoặc HTML và chia sẻ bộ sưu tập bằng JSON.

![Công cụ → Danh sách trò chơi](docs/screenshots/vi-lists.png)

**Sửa danh sách trò chơi trên máy**  Sau khi sao chép, ứng dụng tự kiểm tra xem trò chơi đã có trong danh sách chưa. Mở “Công cụ → Danh sách trò chơi → Sửa danh sách”, chọn hệ máy và đánh dấu các trò chơi còn thiếu. Bấm “Thêm trò chơi đã chọn”, rồi “Thêm vào danh sách”. Ứng dụng sẽ sao lưu danh sách gốc vào PC trước khi thêm trò chơi. Nếu không thể sửa danh sách, hãy chọn Game → MENU → Refresh Roms trên máy chơi game.

![Sửa danh sách trò chơi trên máy](docs/screenshots/vi-repair.png)

**[Truyền qua Wi-Fi · mDNS](docs/screenshots/vi-wifi.png)**  Chọn Tìm máy chơi game để xem các máy thông báo qua mDNS trên cùng mạng Wi-Fi. Nếu không thấy máy, hãy nhập địa chỉ IP. Lưu địa chỉ và vân tay khóa để ứng dụng thử kết nối lại lần sau khi mở cửa sổ này. Luôn đối chiếu vân tay khóa và đăng nhập thủ công. Sau khi đăng nhập SFTP, mở Trạng thái thiết bị để xem dữ liệu cập nhật mỗi 3 giây. Dấu — cho biết không có dữ liệu.

Dùng `A− / A+` trong phần hướng dẫn hoặc công cụ để đổi cỡ chữ. Ứng dụng ghi nhớ lựa chọn này cho cả hai màn hình.

</details>

Dùng menu ở góc dưới bên trái để đổi ngôn ngữ ứng dụng và cả hai hướng dẫn. Ngôn ngữ trên máy chơi game không đổi. Lưu và thoát trò chơi. Vào App → USB Storage, cắm cáp USB truyền dữ liệu. Nếu dùng đầu đọc, tắt hẳn máy trước khi tháo thẻ.

Các ảnh chụp màn hình dùng thư viện trò chơi mẫu.

![Trò chơi](docs/screenshots/vi-library.png)

<details>
<summary>Kết nối thẻ</summary>

**Kết nối thẻ** — Khi khởi động, ứng dụng tìm thẻ microSD của Smart Pro đang kết nối với PC.

1. **Kết nối máy** Lưu và thoát trò chơi. Vào App → USB Storage, cắm cáp USB truyền dữ liệu. Nếu dùng đầu đọc, tắt hẳn máy trước khi tháo thẻ.
2. **Chọn thẻ** Nếu có nhiều thẻ hoặc ứng dụng không tìm thấy thẻ, bấm Chọn ổ đĩa rồi chọn thư mục gốc chứa cả Roms và Emus.
3. **Kiểm tra dung lượng** Tìm dòng Đã kết nối ở thanh bên. Xem ký tự ổ đĩa, dung lượng trống và tổng dung lượng. Quét xong, mở Trò chơi để xem ảnh bìa.
4. **Ngắt kết nối** Đợi truyền xong rồi chọn tháo ổ trong Windows. Chỉ rút cáp hoặc thẻ sau khi Windows báo an toàn.

> **Lưu ý** Thư mục gốc phải có Roms, Emus và ít nhất một trong hai thư mục RetroArch hoặc Imgs.

</details>

<details>
<summary>Làm quen ứng dụng</summary>

**Làm quen ứng dụng** — Hướng dẫn · Máy chơi game / Ứng dụng PC

1. **Chọn ngôn ngữ** Dùng menu ở góc dưới bên trái để đổi ngôn ngữ ứng dụng và cả hai hướng dẫn. Ngôn ngữ trên máy chơi game không đổi.
2. **Quản lý trò chơi** Trong Trò chơi, chọn ảnh bìa để xem tệp có thể sao lưu. Mở Thư viện PC để đưa trò trở lại máy.
3. **Tìm trợ giúp** Nhấn F1 để mở hướng dẫn cho màn hình hiện tại. Trong hướng dẫn, nhấn Ctrl+F để tìm trong thẻ đang mở.

> **Lưu ý** Nếu thiếu chỗ, hãy xem mục Dọn bộ nhớ. Muốn tìm hiểu nút và cài đặt Smart Pro, chọn thẻ Máy chơi game.

Chọn **Xem ảnh lớn** để xem toàn bộ ảnh chụp ứng dụng hoặc hình minh họa thao tác trên máy chơi game. Khung xanh bạc hà chỉ vị trí cần thao tác. Nhấn **Ctrl+1** để xem kích thước gốc, **Ctrl+0** để vừa cửa sổ và **Esc** để quay lại.

![Máy chơi game](docs/screenshots/vi-guide.png)

![Hướng dẫn sao lưu để giải phóng dung lượng và nút mở danh sách Trò chơi](docs/screenshots/vi-app-guide.png)

</details>

<details>
<summary>Tìm trò chơi · Theo trình giả lập</summary>

**Tìm trò chơi** — Mở Trò chơi để tìm theo tên hoặc xem trò nào chiếm nhiều dung lượng nhất.

1. **Tìm theo tên** Nhấn Ctrl+F rồi gõ một phần tên trò hoặc tên tệp. Số phía trên cho biết tổng kết quả.
2. **Lọc và sắp xếp** Chọn hệ máy trong Mọi hệ máy. Đổi Theo tên thành Lớn nhất trước để xem các trò lớn nhất.
3. **Xem tệp** Bấm ảnh bìa để xem hệ máy, dung lượng, bản lưu và danh sách tệp. Trỏ vào tên tệp để xem đường dẫn trên thẻ.

> **Lưu ý** Nếu không thấy kết quả, bấm Xóa bộ lọc để xóa từ khóa và hiện lại mọi hệ máy.

**Theo trình giả lập** — Mở Trình giả lập để xem các hệ máy được hỗ trợ và tìm trò chơi tương ứng.

1. **Tìm trình giả lập** Chọn Theo giả lập và tìm theo tên. Bấm vào ô để xem trò chơi dùng trình giả lập đó theo mặc định.
2. **Tách theo hệ máy** Dùng mũi tên quay lại rồi chọn Theo hệ máy để tách các hệ dùng chung trình giả lập.
3. **Xem chi tiết** Bấm ⓘ để xem giới thiệu hệ máy, thư mục trò chơi, cách khởi chạy và loại tệp ứng dụng tìm thấy trên thẻ.

> **Lưu ý** Các nhóm dựa vào cấu hình mặc định của thẻ. Bạn vẫn có thể đã chọn trình giả lập khác cho một trò cụ thể trên máy.

![Trình giả lập](docs/screenshots/vi-emulators.png)

![Chi tiết hệ máy và trình giả lập](docs/screenshots/vi-emulator-info.png)

</details>

<details>
<summary>Lịch sử chơi</summary>

**Lịch sử chơi** — Ba thẻ trong mục Tổng quan hiển thị lịch sử các trò trên thẻ nhớ. Bấm vào một trò để xem chi tiết, bao gồm số lần mở tối thiểu đã xác nhận.

1. **Thời gian** Chỉ hiện thời gian do RetroArch ghi lại, có thể bao gồm thời gian tạm dừng.
2. **Vừa chơi** Danh sách gần đây trên máy được ưu tiên, sau đó là các trò còn lại theo trình giả lập.
3. **Vừa thêm** Xếp theo ngày tạo tệp trên thẻ, kể cả trò đã khôi phục hoặc chép lại.

> **Lưu ý** Mục “Mở nhiều nhất” ở trên cùng hiển thị trò bạn mở thường xuyên nhất. Chọn “Theo kỳ” để xem số lần mở tăng thêm trong khoảng thời gian đã chọn. Nhấn F5 để cập nhật.

![Lịch sử chơi](docs/screenshots/vi-dashboard.png)

</details>

<details>
<summary>Thêm trò chơi</summary>

**Thêm trò chơi** — Kiểm tra dung lượng trống ở thanh bên. Hãy thử trò trên máy vì khả năng chạy còn tùy trình giả lập và BIOS.

1. **Chọn hệ máy** Vào Trò chơi → Thêm trò chơi. Ô Tệp trò chơi hiển thị các phần mở rộng phù hợp với hệ máy đã chọn.
2. **Chọn trò và ảnh** Bấm Chọn tệp. Ứng dụng tự kiểm tra tệp theo hệ máy. Bạn có thể thêm ảnh bìa PNG, JPG, JPEG, WebP hoặc BMP.
3. **Đọc kết quả** Nếu không thể chép, sửa lỗi rồi bấm Kiểm tra lại. Khi có cảnh báo, chỉ chọn Vẫn chép nếu chắc chắn tệp đúng hệ máy.
4. **Chép sang thẻ** Khi định dạng hợp lệ, kiểm tra đường dẫn cạnh mũi tên rồi bấm Chép vào máy. Giữ kết nối cho đến khi chép xong.

> **Lưu ý** Với trò nhiều rãnh đĩa trên hệ hỗ trợ CUE, chọn tệp .cue. Ứng dụng chép cả các tệp .bin được tham chiếu nên hãy giữ đúng đường dẫn.

![Thêm trò chơi](docs/screenshots/vi-install.png)

![Đọc kết quả](docs/screenshots/vi-check.png)

</details>

<details>
<summary>Sao lưu lên PC · Dọn bộ nhớ</summary>

**Sao lưu lên PC** — Giữ trò chơi trên thẻ và tạo một bản sao trong thư mục riêng trên PC.

1. **Xem nơi lưu** Mở **Thư viện PC → Quản lý thư mục → Đổi thư mục**. Chọn thư mục trên PC nằm ngoài thẻ rồi bấm **Lưu cài đặt**.
2. **Kiểm tra bản lưu** Trong Trò chơi, bấm ảnh bìa và kiểm tra danh sách tệp. Hãy tự sao lưu riêng những bản lưu ngoài danh sách.
3. **Tạo bản sao** Bấm Sao lưu lên PC. Khi truyền xong, xem lại tên và ngày trong Thư viện PC.

> **Lưu ý** Đổi thư mục không di chuyển các bản sao lưu cũ. Hãy chọn lại thư mục trước để xem chúng.

**Dọn bộ nhớ** — Chuyển một trò ít chơi sang PC để có chỗ thêm trò mới.

1. **Chọn trò** Trong Trò chơi, chọn Lớn nhất trước rồi bấm ảnh bìa. Kiểm tra đủ bản lưu cần giữ và PC còn đủ dung lượng.
2. **Xác nhận gỡ** Bấm Sao lưu rồi gỡ khỏi máy. Xem lại tệp và thư mục đích rồi bấm nút đó lần nữa.
3. **Xem dung lượng trống** Ứng dụng so mã SHA-256 của bản gốc và bản sao trước khi gỡ. Tệp dùng chung vẫn trên thẻ. Xem dung lượng trống ở thanh bên.

> **Lưu ý** Nếu không xác định chắc chắn được tệp liên quan, chức năng gỡ sẽ bị khóa. Bạn vẫn có thể chọn Sao lưu lên PC cho các tệp trong danh sách.

![Sao lưu lên PC · Dọn bộ nhớ](docs/screenshots/vi-backup.png)

</details>

<details>
<summary>Khôi phục trò chơi · Khôi phục bản lưu</summary>

**Khôi phục trò chơi** — Đưa trò và bản lưu về vị trí ban đầu trên thẻ. Bản sao trên PC vẫn được giữ lại.

1. **Chọn bản sao** Kết nối thẻ rồi tìm tên trò trong Thư viện PC. Nếu có nhiều bản, hãy xem ngày để chọn đúng bản.
2. **Kiểm tra bản lưu** Trước khi thay bản lưu, ứng dụng sao lưu trò hiện tại lên PC. Bản lưu dùng chung trên thẻ được giữ nguyên.
3. **Xác nhận** Bấm Khôi phục trò chơi và bản lưu. Kiểm tra danh sách tệp cùng ổ đích rồi bấm lần nữa.

> **Lưu ý** Nếu đường dẫn đó có tệp trò chơi khác, quá trình sẽ dừng. Kiểm tra đường dẫn báo lỗi và sao lưu riêng trò đang nằm trên thẻ.

**Khôi phục bản lưu** — Quay lại mốc đã lưu trước đó và giữ nguyên trò chơi trên thẻ.

1. **Chọn bản sao** Kết nối thẻ, đợi quét xong rồi mở Thư viện PC và chọn bản theo ngày.
2. **Kiểm tra tệp** Nếu bản sao có dữ liệu lưu, chọn Chỉ khôi phục bản lưu để xem danh sách tệp và ổ đích.
3. **Xác nhận** Bấm lại Chỉ khôi phục bản lưu. Ứng dụng sao lưu trò hiện tại trước khi thay tệp khác nội dung. Không thể ghi đè bản lưu dùng chung.

> **Lưu ý** Thẻ phải có đúng tệp trò chơi ở đường dẫn ban đầu. Nếu đã gỡ trò, hãy chọn Khôi phục trò chơi và bản lưu.

**Nhập bản lưu** — Dùng khi có một tệp lưu riêng trên PC.

1. **Chọn trò và tệp** Mở trò trong Trò chơi, chọn Nhập bản lưu rồi chọn tệp tương thích với trò và trình giả lập.
2. **Chọn đích** Chọn bản lưu sẵn có hoặc dùng Khớp theo tên tệp cho .sav, .srm và .state của RetroArch. Xem đường dẫn cạnh mũi tên.
3. **Nhập tệp** Bấm Nhập bản lưu. Nếu nơi lưu có bản khác, ứng dụng sao lưu trò hiện tại lên PC trước khi thay.

> **Lưu ý** PSP và NDS cần ô lưu đã có. Nếu chưa có, hãy lưu trên máy rồi kết nối lại. Không chọn được tệp dùng chung.

![Khôi phục trò chơi · Khôi phục bản lưu](docs/screenshots/vi-restore.png)

</details>

<details>
<summary>Các công cụ · Yêu thích và ghi chú</summary>

**Các công cụ** — Chọn Công cụ trên thanh bên. Quét thẻ xong, bạn có thể quản lý trò chơi và bản lưu.

1. **Sắp xếp trò** Nhóm trò trong Bộ sưu tập. Mở Tìm ảnh bìa để bổ sung ảnh còn thiếu.
2. **Quản lý bộ nhớ** Mở Bộ nhớ để tìm bản trùng hoặc chuyển sang thẻ mới. Mở Lịch sử bản lưu để tìm phiên bản cũ.
3. **Kết nối máy** So sánh phiên bản trong Máy và firmware. Nếu máy hỗ trợ SFTP, dùng Truyền qua Wi-Fi để trao đổi tệp.

> **Lưu ý** Nếu một công cụ chưa dùng được, hãy xem trạng thái kết nối và thông báo cuối màn hình.

**Yêu thích và ghi chú** — Trong Trò chơi, mở Tất cả để lọc theo mục yêu thích, hoạt động gần đây, trò đã phá đảo hoặc bộ sưu tập.

1. **Ghi lại tiến độ** Chọn trò rồi mở Ghi chú. Nhập tên hiển thị, đánh giá, trạng thái phá đảo hoặc tiến độ rồi chọn Lưu trên PC.
2. **Kiểm tra dấu sao** Yêu thích gồm mục đã đánh dấu trên cả máy và PC. Bỏ sao trên PC không ảnh hưởng danh sách trên máy chơi game.
3. **Tạo bộ sưu tập** Vào Công cụ → Bộ sưu tập → Tạo bộ sưu tập. Đặt tên, đánh dấu nhiều trò và bấm Lưu trên PC.
4. **Xem tiến độ** Vào Tổng quan → Theo kỳ rồi chọn khoảng thời gian để xem mức tăng thời gian và số lần mở kể từ lần quét đầu trên PC.

> **Lưu ý** Ngày hiển thị là ngày PC phát hiện thay đổi. Bạn có thể đã chơi trước đó. Tên hiển thị không làm thay đổi tên tệp gốc.

![Công cụ](docs/screenshots/vi-tools.png)

![Bộ sưu tập](docs/screenshots/vi-collections.png)

![Ghi chú](docs/screenshots/vi-notes.png)

</details>

<details>
<summary>Bổ sung ảnh bìa</summary>

**Bổ sung ảnh bìa** — Mở Công cụ → Tìm ảnh bìa hoặc bắt đầu từ chi tiết trò chơi. Ứng dụng tìm ảnh có tên tương tự trên thẻ trước.

1. **Xem trước** Chọn trò để xem ảnh gợi ý. Dùng Chọn từ PC nếu đã có ảnh riêng.
2. **Tìm trên mạng** Chọn hệ máy, loại ảnh rồi bấm Tìm trên Libretro. Ứng dụng lấy danh mục từ GitHub và tải ảnh khi xem trước hoặc lưu.
3. **Đối chiếu phiên bản** Dùng menu dưới ảnh xem trước để đổi ảnh. Kiểm tra khu vực và phiên bản rồi chọn từng ảnh hoặc tất cả gợi ý đang hiện.
4. **Lưu vào thẻ** Bấm Lưu ảnh đã chọn rồi xem danh sách tệp. Ứng dụng thêm ảnh PNG và giữ nguyên tệp cũ.

> **Lưu ý** Ảnh tối đa 12 MiB và 32 megapixel. Ảnh được giữ tỷ lệ trong khung 540 × 400 pixel.

![Bổ sung ảnh bìa](docs/screenshots/vi-art.png)

</details>

<details>
<summary>Bộ nhớ và chuyển thẻ</summary>

**Bộ nhớ và chuyển thẻ** — Vào Công cụ → Bộ nhớ để dọn chỗ, kiểm tra tệp hoặc chuyển sang thẻ SD lớn hơn.

1. **Dọn bộ nhớ** Chọn trò, xem dung lượng có thể giải phóng và bấm Xem lại. Khi bạn đồng ý, ứng dụng kiểm tra bản sao trên PC trước khi gỡ. Trò yêu thích không được đề xuất và tệp dùng chung được giữ lại.
2. **Kiểm tra thư viện** Bấm Bắt đầu kiểm tra để tìm trò trùng, ZIP hỏng, lỗi tham chiếu đĩa và ảnh bìa thiếu. Trò giống nhau có thể có bản lưu khác nhau.
3. **Sao chép thẻ SD** Chọn thư mục gốc trống trên thẻ mới hoặc thư mục trống trên PC. Kiểm tra nguồn và đích rồi bấm Chép và xác minh.

> **Lưu ý** Bản sao gồm cả tệp ẩn và cài đặt. Ứng dụng không định dạng hay sửa phân vùng. Giữ thẻ cũ đến khi thử xong thẻ mới trên máy.

![Bộ nhớ và chuyển thẻ](docs/screenshots/vi-storage.png)

</details>

<details>
<summary>Lịch sử bản lưu</summary>

**Lịch sử bản lưu** — Mở Công cụ → Lịch sử bản lưu để lưu từng phiên bản tệp liên kết với trò trong thư mục sao lưu trên PC.

1. **Bật riêng cho từng thẻ** Bật sao lưu các bản lưu đã thay đổi khi kết nối thẻ này. Chọn Sao lưu ngay để lưu trạng thái hiện tại.
2. **Khôi phục bản cũ** Tìm theo tên trò hoặc tên tệp, kiểm tra ngày và ô lưu. Chỉ khôi phục bản lưu khi mã băm trò đang cài trùng khớp và ô gốc còn tồn tại.
3. **Giữ bản riêng** Với bản lưu dùng chung, bạn chỉ có thể dùng Xuất tệp. Chọn tên mới trên PC để giữ nguyên tệp cũ.

> **Lưu ý** Muốn giữ cả trò, chọn Sao lưu lên PC trong phần chi tiết. Nếu đổi thư mục sao lưu, chọn lại thư mục trước để xem lịch sử cũ.

![Lịch sử bản lưu](docs/screenshots/vi-saves.png)

</details>

<details>
<summary>Kiểm tra firmware</summary>

**Kiểm tra firmware** — Mở Công cụ → Máy và firmware để xem phiên bản chính thức của TG5040 và dung lượng trống nếu đã kết nối thẻ.

1. **Xác nhận kiểu máy** Trên máy, vào Settings → Device Information. Chỉ đánh dấu xác nhận nếu đúng là TRIMUI SMART PRO (TG5040).
2. **So sánh phiên bản** Nhập ba số cách nhau bằng dấu chấm, ví dụ 1.1.1, rồi bấm Kiểm tra firmware. Để trống nếu chỉ muốn xem bản chính thức mới nhất.
3. **Xem thay đổi** Đọc ghi chú phát hành và kiểm tra kiểu máy, tệp trên trang tải chính thức. Ứng dụng không cài firmware.

> **Lưu ý** Chỉ dựa vào thẻ SD không thể biết bản đã cài. Từ firmware 1.1.0, bạn có thể làm mới riêng hệ máy vừa thêm trò.

![Kiểm tra firmware](docs/screenshots/vi-device.png)

</details>

<details>
<summary>Truyền qua Wi-Fi</summary>

**Truyền qua Wi-Fi** — Tính năng thử nghiệm dùng cùng mạng Wi-Fi. Máy phải hỗ trợ SFTP và đăng nhập bằng mật khẩu. Chỉ có SSH có thể chưa đủ.

1. **Chuẩn bị** Thoát trò chơi và chế độ lưu trữ USB. Trong Công cụ → Truyền qua Wi-Fi, nhập IPv4 riêng và cổng của máy. Bấm Xem khóa máy chủ.
2. **Xác minh khóa** So sánh dấu vân tay SHA-256 với thông tin trong cài đặt SSH của máy hoặc do quản trị viên tin cậy cung cấp. Chỉ đăng nhập nếu khớp. Không xác minh được thì ngắt kết nối.
3. **Chép một tệp** Nhấp đúp để mở thư mục hệ máy trong Roms hoặc thư mục bản lưu. Chép tệp sang PC hoặc máy chơi game. Tệp cũ không bị ghi đè.
4. **Đồng bộ bản lưu** Trong thư mục bản lưu, chọn Đồng bộ bản lưu và chọn thư mục PC. Xem danh sách rồi chép tệp còn thiếu theo hai chiều. Thư mục con và tệp xung đột được bỏ qua.

> **Lưu ý** Không lưu thông tin đăng nhập. Dùng USB cho trò nhiều tệp, sao lưu đầy đủ hoặc khi không truy cập được /mnt/SDCARD.

![Truyền qua Wi-Fi](docs/screenshots/vi-wifi.png)

</details>

<details>
<summary>Cập nhật ứng dụng · Xử lý sự cố</summary>

**Cập nhật ứng dụng** — Cập nhật ứng dụng Windows mà không thay đổi firmware máy chơi game.

1. **Tìm bản mới** Chọn Cập nhật → Kiểm tra cập nhật. Theo mặc định, bản EXE sẽ kiểm tra khi khởi động. Bạn có thể tắt tại đây.
2. **Cập nhật và mở lại** Khi đã truyền xong, chọn Cập nhật và mở lại. Ứng dụng kiểm tra SHA-256 rồi khởi động lại, giữ nguyên cài đặt và bản sao lưu.
3. **Nếu cài đặt lỗi** Kiểm tra mạng và dung lượng trống. Bạn có thể chọn Tải thủ công để lấy EXE mới nhất trên GitHub và chạy trong thư mục cho phép ghi trên PC.

> **Lưu ý** Nếu chạy từ mã nguồn, bạn chỉ có thể kiểm tra thủ công. Lấy mã nguồn mới nhất từ GitHub để cập nhật.

**Xử lý sự cố** — Hãy bắt đầu từ dấu hiệu bạn thấy trong ứng dụng.

1. **Không nhận thẻ** Kiểm tra ổ đĩa trong File Explorer của Windows. Dùng Chọn ổ đĩa để chọn thư mục gốc có Roms, Emus và ít nhất một trong hai thư mục RetroArch hoặc Imgs.
2. **Không thấy trò** Trong Trò chơi, xóa từ khóa, chọn Mọi hệ máy và nhấn F5. Trong Trình giả lập, bấm ⓘ để kiểm tra thư mục và loại tệp.
3. **Truyền thất bại** Kiểm tra chỗ trống và quyền ghi trên ổ đích. Lưu bản sao trên ổ khác với thẻ. Nhấn F5 nếu tệp đã thay đổi.

> **Lưu ý** Nếu truyền bị gián đoạn, hãy giữ thư mục tạm ghi trong thông báo lỗi. Kiểm tra cả bản sao trên PC và tệp trên thẻ trước khi thử lại.

![Cập nhật ứng dụng · Xử lý sự cố](docs/screenshots/vi-update.png)

</details>

[↑ Về đầu trang](#trimui-smart-pro-manager)

---

<a name="guide-th"></a>

## ไทย

ดูพื้นที่ว่าง ย้ายเกมลงพีซี แล้วกู้คืนพร้อมเซฟเมื่อต้องการเล่นอีกครั้ง

**[ดาวน์โหลด TRIMUI-Manager.exe · Windows x64](https://github.com/poplar0713/trimui-smart-pro-manager/releases/latest/download/TRIMUI-Manager.exe)**

ดับเบิลคลิกไฟล์เพื่อเปิดแอปได้เลย ไม่ต้องติดตั้งแอปหรือ Python

> **สำหรับผู้ใช้ Windows** · หากใช้ v1.7.3 รุ่นแก้ไข ให้กด “ตรวจหาอัปเดต” ในแอป ไฟล์ EXE ที่ดาวน์โหลดก่อนเปลี่ยนชื่อคลังโค้ดจะตรวจหาอัปเดตไม่ได้ ให้รอจนโอนไฟล์เสร็จ ปิดแอป แล้วแทนที่ไฟล์ EXE ด้วยไฟล์จากลิงก์ด้านบนเพียงครั้งเดียว

<a name="macos-th"></a>

**[⬇ ดาวน์โหลด DMG สำหรับ macOS · Apple Silicon · v1.7.4](https://github.com/poplar0713/trimui-smart-pro-manager/releases/download/v1.7.4/TRIMUI-Manager-macOS-arm64.dmg)**

ใช้งานได้บน Mac ที่ใช้ชิป Apple (M1 ขึ้นไป) และ macOS 26 ขึ้นไป ไม่รองรับ Mac ที่ใช้โปรเซสเซอร์ Intel

<details>
<summary>เปิดครั้งแรกบน Mac · สิทธิ์การเข้าถึง · การอัปเดต</summary>

เวอร์ชัน Mac ยังไม่ผ่านการรับรอง (notarization) จาก Apple จึงต้องอนุญาตให้เปิดเองในครั้งแรก

1. เปิดไฟล์ DMG แล้วลาก **TRIMUI Manager** ไปไว้ในโฟลเดอร์ **แอปพลิเคชัน** (Applications) โปรดเปิดแอปจากโฟลเดอร์แอปพลิเคชัน ไม่ใช่จาก DMG
2. หากมีคำเตือนว่าเปิดแอปไม่ได้ ให้คลิก **เสร็จสิ้น** (Done)
3. จากนั้นเปิด **การตั้งค่าระบบ → ความเป็นส่วนตัวและความปลอดภัย** (Privacy & Security) เลื่อนลงไปที่ **ความปลอดภัย** แล้วคลิก **Open Anyway** ป้อนรหัสผ่านแล้วคลิก **Open Anyway** อีกครั้ง ครั้งต่อไปจะเปิดแอปได้ทันที
4. หาก macOS แจ้งเพียงว่าแอปเสียหายและไม่มีปุ่ม **Open Anyway** ให้ตรวจสอบว่าดาวน์โหลดไฟล์จาก Releases ของที่เก็บนี้ จากนั้นเรียกใช้คำสั่งด้านล่างใน Terminal แล้วเปิดแอปอีกครั้ง

```
xattr -dr com.apple.quarantine "/Applications/TRIMUI Manager.app"
```

**สิทธิ์การเข้าถึง**  เมื่อแอปอ่านการ์ด SD ครั้งแรก macOS จะขอสิทธิ์เข้าถึงไฟล์บนวอลุ่มแบบถอดได้ ให้คลิก **อนุญาต** และอนุญาตการเข้าถึงเครือข่ายเฉพาะที่เมื่อค้นหาเครื่องเพื่อส่งไฟล์ผ่าน Wi-Fi หากเผลอปฏิเสธ ให้เปิด TRIMUI Manager ใน **ไฟล์และโฟลเดอร์** (Files & Folders) และ **เครือข่ายเฉพาะที่** (Local Network) ที่ **การตั้งค่าระบบ → ความเป็นส่วนตัวและความปลอดภัย**

**การ์ด SD**  แอปจะค้นหาการ์ดให้เองเมื่อเชื่อมต่อ หากไม่พบ ให้คลิก **เลือกไดรฟ์** แล้วเลือกโฟลเดอร์บนสุดของการ์ดจากแถบด้านข้างของ Finder ก่อนถอดการ์ด ให้คลิกดีดออก (⏏) ใน Finder

**ไฟล์ที่ซ่อนอยู่**  การคัดลอกไฟล์ลงการ์ดด้วย Finder อาจสร้างไฟล์ซ่อนที่ชื่อขึ้นต้นด้วย `._` เพิ่มขึ้นมา ไฟล์ที่ส่งผ่านแอปจะไม่มีไฟล์เหล่านี้ หากเห็นรายการดังกล่าวบนเครื่อง ให้เรียกใช้ `dot_clean -m /Volumes/CARD_NAME` ใน Terminal

**การอัปเดต**  แอปบน Mac จะตรวจหาเวอร์ชันใหม่เมื่อเปิดแอป แต่จะไม่ติดตั้งให้เอง เมื่อมีเวอร์ชันใหม่ ให้ดาวน์โหลด DMG จากลิงก์ด้านบนแล้วแทนที่แอปในโฟลเดอร์แอปพลิเคชัน การตั้งค่าและข้อมูลสำรอง (ค่าเริ่มต้นอยู่ที่ `TRIMUI Backups` ในโฟลเดอร์บ้าน) จะยังอยู่เหมือนเดิม เมื่อเปิดเวอร์ชันใหม่ครั้งแรกอาจต้องทำขั้นตอนที่ 2 และ 3 อีกครั้ง

</details>

**v1.7.4** · หลังติดตั้งหรือกู้คืนเกม แอปจะตรวจว่าเกมปรากฏในรายการบนเครื่องเกมหรือยัง เลือกเกมที่ขาดไปใน “ซ่อมรายการ” แอปจะสำรองรายการเดิมไว้ในพีซีและตรวจสอบสำเนาก่อนเพิ่มเฉพาะเกมที่เลือก

<details>
<summary>คลังเกมบนพีซี · ซิงค์ · BIOS · โอนผ่าน Wi-Fi</summary>

จัดเกมบนพีซีได้โดยไม่ต้องเชื่อมต่อเครื่องเกม เมื่อเชื่อมต่อแล้วให้โอนเฉพาะเกมที่เลือก

**คลังเกมบนพีซี**  ตำแหน่งเก็บข้อมูลสำรองจะแสดงที่ด้านบน กด “เปิดโฟลเดอร์” เพื่อดูไฟล์ใน File Explorer หรือ “จัดการโฟลเดอร์” เพื่อตั้งค่าคลังเกม

- **โฟลเดอร์สำรอง**  กด “เปลี่ยนโฟลเดอร์” เพื่อเลือกที่เก็บ หรือ “ใช้ค่าเริ่มต้น” เพื่อกลับไปใช้ตำแหน่งเริ่มต้น ข้อมูลสำรองเดิมจะยังอยู่ที่เดิม
- **ไฟล์เกมบนพีซี**  เลือกระบบหรือให้แอปตรวจหาอัตโนมัติ กด “เพิ่มไฟล์” หรือ “เพิ่มโฟลเดอร์” หรือลากมาวางในรายการ เมื่อกด “นำออกจากรายการเท่านั้น” ไฟล์ต้นฉบับจะยังอยู่ที่เดิม

แยกโฟลเดอร์สำรองกับโฟลเดอร์เกมออกจากกันโดยไม่วางซ้อนกัน แล้วกด “บันทึกการตั้งค่า” เปิดเกมเพื่อแก้ไขปกและบันทึกย่อ การเพิ่มเกมจะบันทึกเฉพาะตำแหน่งไฟล์ หากต้องการดูข้อมูลสำรองเก่า ให้เลือกโฟลเดอร์เดิมแล้วกด “บันทึกการตั้งค่า”

![จัดการโฟลเดอร์](docs/screenshots/th-folders.png)

**ซิงค์**

1. เชื่อมต่อการ์ดแล้วเปิด “ซิงค์” ในแถบด้านข้าง ติ๊กเลือกทีละเกมหรือกด “ซิงค์กับพีซี” เพื่อเลือกเกมที่แสดงสถานะ “เฉพาะบนพีซี” หรือ “เฉพาะบนเครื่องเกม” ในรายการปัจจุบันเพิ่ม ขั้นตอนนี้ยังไม่เริ่มโอน
2. `SD → PC` ใช้สำรองเกมและไฟล์เซฟที่ตรวจพบไปยังพีซี ส่วน `PC → SD` ใช้ติดตั้งเกมหรือกู้คืนข้อมูลสำรอง การซิงค์จะไม่ลบเกม
3. หากเห็น “เซฟต่างกัน” ให้เลือกแถวนั้นแล้วกำหนดทิศทางการโอนเอง ก่อนแทนที่ไฟล์เซฟในการ์ด แอปจะสำรองเกมและไฟล์เซฟปัจจุบันไว้ในพีซี
4. เกมที่เลือกไว้ยังคงถูกเลือกแม้ตัวกรองจะซ่อนไว้ ตรวจพื้นที่ว่างทั้งในพีซีและการ์ด กด “ตรวจสอบการเปลี่ยนแปลง” เพื่อดูรายการทั้งหมด แล้วกด “ดำเนินการตามที่เลือก” เพื่อเริ่มโอน

![ซิงค์](docs/screenshots/th-sync.png)

**เพิ่มหลายเกม**  ลากไฟล์หรือโฟลเดอร์ไปวางใน เกม หรือเลือก … → เพิ่มหลายเกม ระบุระบบเองเมื่อผลไม่ชัดเจน แล้วตรวจสอบผลและพื้นที่ทั้งหมดที่ต้องใช้ เกมที่ไม่ต้องตรวจสอบเพิ่มเติมจะถูกเลือกไว้แล้ว เอาเครื่องหมายออกจากเกมที่ไม่ต้องการติดตั้ง

**ตรวจสอบข้อมูลสำรอง**  เปิด คลังเกมบนพีซี → … → ตรวจสอบข้อมูลสำรอง เพื่อเทียบค่า SHA-256 ได้แม้ไม่ได้เสียบการ์ด ดูไฟล์ที่หายไปหรือเสียหายและวันที่ตรวจสอบครั้งล่าสุด

**แนะนำเกม**

ใน “เพิ่มพื้นที่ว่าง” กด “แนะนำเกม” เพื่อหาพื้นที่ให้พอ จะเปิด “เกมที่จบแล้วก่อน” ด้วยก็ได้ ระบบจะข้ามเกมโปรดและเกมที่เล่นในช่วง 30 วันที่ผ่านมา เปิด “+ ไม่มีวันที่” เพื่อรวมเกมที่ไม่มีวันที่เล่น คุณอาจเคยเล่นเกมเหล่านี้แล้ว โปรดตรวจรายการก่อนยืนยันการสำรองและนำเกมออก

**เครื่องมือ → ระบุเกมและตรวจ BIOS**  กด “เลือกไฟล์เกม” แล้วเลือกไฟล์ ISO หรือ CSO ของ PSP เพื่อดูชื่อและ ID เกมได้โดยไม่ต้องมีแค็ตตาล็อก หากต้องการเปรียบเทียบค่าเช็กซัม ให้เลือกระบบเกมแล้วกด “ดาวน์โหลดแค็ตตาล็อก” เพื่อรับแค็ตตาล็อก Libretro หรือ “นำเข้า DAT” เพื่อเปิดไฟล์ DAT หรือ XML สำหรับไฟล์ ISO และ CSO ของ PSP ให้กด “ตรวจสอบค่าเช็กซัม” ส่วนเกมอื่นจะตรวจสอบอัตโนมัติเมื่อมีแค็ตตาล็อก หากไม่พบรายการที่ตรงกันก็ไม่ได้หมายความว่าไฟล์เสียหาย แท็บ BIOS แสดงไฟล์ที่จำเป็นและเส้นทาง เมื่อต้องการค้นหาปกพร้อมกันให้เลือกทุกระบบ ดูตัวอย่างปกที่ไม่แน่ใจก่อนเลือก

PPSSPP · เกม PSP ไม่ต้องใช้ไฟล์ BIOS แยก การตรวจ BIOS จะอ่านเฉพาะไฟล์ของคอร์ที่รองรับในการ์ดที่เชื่อมต่ออยู่ ลองเปิดเกมบนเครื่องเกมเพื่อยืนยัน

![เครื่องมือ → ระบุเกมและตรวจ BIOS](docs/screenshots/th-bios.png)

**เครื่องมือ → รายชื่อเกม**  เลือกระบบแล้วแก้ไขชื่อหรือนำเข้าจาก `gamelist.xml` แอปจะแก้ไขเฉพาะรายการเดิมใน `cache7` ของระบบเดิม และสำรองแคชไว้ในพีซี การรีเฟรชรายการบนเครื่องเกมอาจรีเซ็ตชื่อได้ ส่งออกประวัติการเล่นเป็น CSV หรือ HTML และแชร์คอลเลกชันด้วย JSON

![เครื่องมือ → รายชื่อเกม](docs/screenshots/th-lists.png)

**ซ่อมรายการเกมบนเครื่อง**  หลังคัดลอกเกม แอปจะตรวจสอบอัตโนมัติว่าเกมอยู่ในรายการหรือยัง เปิด “เครื่องมือ → รายชื่อเกม → ซ่อมรายการ” เลือกระบบและเกมที่ตกหล่น กด “เพิ่มเกมที่เลือก” แล้วกด “เพิ่มลงในรายการ” แอปจะสำรองรายการเดิมไว้บนพีซีก่อนเพิ่มเกม หากระบบไม่รองรับการซ่อม ให้เลือก Game → MENU → Refresh Roms บนเครื่องเกม

![ซ่อมรายการเกมบนเครื่อง](docs/screenshots/th-repair.png)

**[โอนผ่าน Wi-Fi · mDNS](docs/screenshots/th-wifi.png)**  เลือก “ค้นหาเครื่องเกม” เพื่อดูเครื่องที่ประกาศผ่าน mDNS บน Wi-Fi เดียวกัน หากไม่พบให้ป้อนที่อยู่ IP เลือกจดจำที่อยู่และลายนิ้วมือคีย์เพื่อให้แอปลองเชื่อมต่ออีกครั้งเมื่อเปิดหน้าต่างนี้ในครั้งถัดไป ตรวจสอบลายนิ้วมือคีย์และเข้าสู่ระบบด้วยตนเองทุกครั้ง หลังเชื่อมต่อ SFTP ให้เปิด “สถานะเครื่องเกม” ข้อมูลจะอัปเดตทุก 3 วินาที เครื่องหมาย — หมายถึงไม่มีข้อมูล

ใช้ `A− / A+` ในคู่มือหรือเครื่องมือเพื่อปรับขนาดตัวอักษร แอปจะจำค่าที่เลือกไว้สำหรับทั้งสองหน้าจอ

</details>

เมนูท้ายแถบด้านข้างเปลี่ยนภาษาแอปและคู่มือทั้งสอง โดยไม่เปลี่ยนภาษาของเครื่องเกม เซฟแล้วออกจากเกม เปิด App → USB Storage และต่อสายข้อมูล USB ถ้าใช้ตัวอ่านการ์ดให้ปิดเครื่องก่อนถอดการ์ด

ภาพหน้าจอใช้ข้อมูลเกมตัวอย่าง

![เกม](docs/screenshots/th-library.png)

<details>
<summary>เชื่อมต่อการ์ด</summary>

**เชื่อมต่อการ์ด** — เมื่อเปิดแอป ระบบจะค้นหาการ์ด microSD ของ Smart Pro ที่เชื่อมต่อกับพีซี

1. **ต่อเครื่องเกม** เซฟแล้วออกจากเกม เปิด App → USB Storage และต่อสายข้อมูล USB ถ้าใช้ตัวอ่านการ์ดให้ปิดเครื่องก่อนถอดการ์ด
2. **เลือกการ์ด** ถ้าพบหลายใบหรือไม่พบ ให้กด “เลือกไดรฟ์” แล้วเลือกโฟลเดอร์ระดับบนสุดที่มี Roms และ Emus อยู่ด้วยกัน
3. **ตรวจพื้นที่** ดูสถานะ “เชื่อมต่อแล้ว” อักษรไดรฟ์ พื้นที่ว่าง และความจุรวม เมื่อสแกนเสร็จ เปิดหน้าเกมเพื่อดูปก
4. **ถอดอย่างปลอดภัย** รอให้โอนเสร็จ สั่งนำไดรฟ์ออกใน Windows แล้วรอจนแจ้งว่าปลอดภัยจึงถอดสายหรือการ์ด

> **หมายเหตุ** การ์ดต้องมี Roms และ Emus ที่ระดับบนสุด พร้อม RetroArch หรือ Imgs อย่างน้อยหนึ่งโฟลเดอร์

</details>

<details>
<summary>รู้จักแอป</summary>

**รู้จักแอป** — คู่มือ · เครื่องเกม / แอปพีซี

1. **เลือกภาษา** เมนูท้ายแถบด้านข้างเปลี่ยนภาษาแอปและคู่มือทั้งสอง โดยไม่เปลี่ยนภาษาของเครื่องเกม
2. **จัดการเกม** ในหน้าเกม กดปกเพื่อดูไฟล์ที่จะสำรอง หากต้องการกู้คืนให้เปิดคลังเกมบนพีซี
3. **หาคำแนะนำ** กด F1 ในหน้าเกม อีมูเลเตอร์ แดชบอร์ด หรือคลังเกมบนพีซีเพื่อดูวิธีใช้ กด Ctrl+F ในคู่มือเพื่อค้นในแท็บ

> **หมายเหตุ** พื้นที่ไม่พอให้ดูหัวข้อเพิ่มพื้นที่ว่าง หากต้องการดูปุ่มและการตั้งค่า Smart Pro ให้เปิดแท็บเครื่องเกม

กด **ดูภาพขยาย** เพื่อดูภาพหน้าจอแอปแบบเต็มหรือภาพประกอบวิธีใช้เครื่องเกม กรอบสีเขียวมิ้นต์ระบุตำแหน่งที่ต้องกด ใช้ **Ctrl+1** เพื่อดูขนาดจริง **Ctrl+0** เพื่อปรับให้พอดีกับหน้าต่าง และ **Esc** เพื่อกลับไปที่คู่มือ

![เครื่องเกม](docs/screenshots/th-guide.png)

![วิธีสำรองข้อมูลเพื่อเพิ่มพื้นที่ว่างและปุ่มเปิดรายการเกม](docs/screenshots/th-app-guide.png)

</details>

<details>
<summary>ค้นหาเกม · ดูตามอีมูเลเตอร์</summary>

**ค้นหาเกม** — เปิดหน้าเกมเพื่อค้นชื่อหรือดูว่าเกมไหนใช้พื้นที่มากที่สุด

1. **ค้นชื่อ** กด Ctrl+F พิมพ์บางส่วนของชื่อเกมหรือชื่อไฟล์ จำนวนที่พบจะแสดงด้านบน
2. **กรองและเรียง** เลือกระบบจาก “ทุกระบบ” เปลี่ยน “ตามชื่อ” เป็น “ใหญ่สุดก่อน” เพื่อดูเกมขนาดใหญ่
3. **ตรวจไฟล์** กดปกเพื่อดูระบบ ขนาด เซฟ และไฟล์ เลื่อนเมาส์เหนือชื่อไฟล์เพื่อดูตำแหน่งบนการ์ด

> **หมายเหตุ** ถ้าไม่พบให้กด “ล้างตัวกรอง” เพื่อล้างคำค้นและแสดงทุกระบบ

**ดูตามอีมูเลเตอร์** — เปิดหน้าอีมูเลเตอร์เพื่อดูระบบที่รองรับและเกมของแต่ละระบบ

1. **ค้นหา** เลือก “ตามอีมูเลเตอร์” ค้นชื่อแล้วกดแผ่นป้ายเพื่อดูเกมที่ใช้อีมูเลเตอร์นั้นเป็นค่าเริ่มต้น
2. **แยกระบบ** กดลูกศรย้อนกลับด้านบนแล้วเลือก “ตามระบบ” เพื่อแยกแม้แต่ระบบที่ใช้อีมูเลเตอร์เดียวกัน
3. **ข้อมูล ⓘ** กด ⓘ เพื่อดูคำอธิบายระบบ โฟลเดอร์เกม ตัวเลือกการเปิด และชนิดไฟล์ที่พบในการ์ด

> **หมายเหตุ** กลุ่มอิงค่าเริ่มต้นบนการ์ด คุณอาจเลือกอีมูเลเตอร์อื่นให้บางเกมไว้บนเครื่อง

![อีมูเลเตอร์](docs/screenshots/th-emulators.png)

![ข้อมูลระบบและอีมูเลเตอร์](docs/screenshots/th-emulator-info.png)

</details>

<details>
<summary>ดูประวัติการเล่น</summary>

**ดูประวัติการเล่น** — ดูประวัติเกมบนการ์ดได้จากสามแท็บในแดชบอร์ด กดที่เกมเพื่อดูรายละเอียดและจำนวนครั้งขั้นต่ำที่ยืนยันได้ว่าเปิดเกม

1. **เวลาเล่น** แสดงเฉพาะเวลาที่ RetroArch บันทึก ซึ่งอาจรวมเวลาที่พักเกม
2. **เล่นล่าสุด** แสดงรายการล่าสุดจากเครื่องเกมก่อน แล้วจัดเกมที่เหลือตามอีมูเลเตอร์
3. **เพิ่มล่าสุด** เรียงตามวันที่สร้างไฟล์บนการ์ด รวมเกมที่กู้คืนหรือคัดลอกซ้ำ

> **หมายเหตุ** ดูเกมที่เปิดบ่อยที่สุดได้ที่ “เปิดบ่อยที่สุด” ด้านบน เลือก “สถิติตามช่วงเวลา” เพื่อดูจำนวนครั้งที่เปิดเกมเพิ่มขึ้นในช่วงที่เลือก กด F5 เพื่อรีเฟรช

![ดูประวัติการเล่น](docs/screenshots/th-dashboard.png)

</details>

<details>
<summary>เพิ่มเกม</summary>

**เพิ่มเกม** — ตรวจพื้นที่ว่างก่อน แม้ไฟล์ผ่านการตรวจ ก็ควรลองเล่นบนเครื่อง เพราะขึ้นอยู่กับอีมูเลเตอร์และ BIOS

1. **เลือกระบบ** เปิด เกม → เพิ่มเกม แล้วเลือกระบบ ช่องไฟล์เกมจะแสดงนามสกุลที่รองรับ
2. **เลือกเกมและปก** กด “เลือกไฟล์” แอปจะตรวจเกมอัตโนมัติ เพิ่มปก PNG, JPG, JPEG, WebP หรือ BMP ได้
3. **ดูผล** ถ้าคัดลอกไม่ได้ให้แก้ปัญหาแล้วกด “ตรวจอีกครั้ง” หากขึ้น “ควรตรวจสอบ” เลือก “ยังคงคัดลอก” เฉพาะเมื่อมั่นใจว่าไฟล์ตรงระบบ
4. **คัดลอก** เมื่อผ่านการตรวจรูปแบบ ให้ตรวจเส้นทางข้างลูกศรแล้วกด “คัดลอกไปยังเครื่องเกม” รอจนโอนเสร็จก่อนถอดสาย

> **หมายเหตุ** เกมหลายแทร็กให้เลือก .cue หากระบบรองรับ แอปจะคัดลอกไฟล์ .bin ที่อ้างถึงด้วย คงไฟล์ไว้ตามตำแหน่งที่ระบุใน .cue

![เพิ่มเกม](docs/screenshots/th-install.png)

![ดูผล](docs/screenshots/th-check.png)

</details>

<details>
<summary>สำรองลงพีซี · เพิ่มพื้นที่ว่าง</summary>

**สำรองลงพีซี** — เก็บเกมบนการ์ดและทำสำเนาลงพีซี แต่ละครั้งจะแยกโฟลเดอร์กัน

1. **ตรวจปลายทาง** ไปที่ “คลังเกมบนพีซี → จัดการโฟลเดอร์ → เปลี่ยนโฟลเดอร์” เลือกโฟลเดอร์บนพีซีนอกการ์ด แล้วกด “บันทึกการตั้งค่า”
2. **ตรวจเซฟ** กดปกในหน้าเกมแล้วตรวจรายการ แอปจะสำรองเฉพาะเซฟในรายการ ให้สำรองที่เหลือแยกเอง
3. **สำรอง** กด “สำรองลงพีซี” เมื่อเสร็จแล้วตรวจชื่อและวันที่ในคลังเกมบนพีซี

> **หมายเหตุ** การเปลี่ยนโฟลเดอร์ไม่ย้ายข้อมูลสำรองเดิม เลือกโฟลเดอร์เดิมเพื่อดูอีกครั้ง

**เพิ่มพื้นที่ว่าง** — ย้ายเกมที่ไม่ค่อยเล่นลงพีซีเพื่อให้มีที่สำหรับเกมใหม่

1. **เลือกเกม** เรียง “ใหญ่สุดก่อน” แล้วกดปก ตรวจว่ามีเซฟที่ต้องการครบและพีซีมีพื้นที่พอ
2. **ยืนยันการลบ** กด “สำรองแล้วลบออกจากเครื่องเกม” ตรวจไฟล์และโฟลเดอร์สำรองแล้วกดปุ่มเดิมอีกครั้ง
3. **ตรวจพื้นที่ว่าง** แอปเทียบค่า SHA-256 ของต้นฉบับกับสำเนาก่อนลบ ไฟล์ที่ใช้ร่วมกันจะอยู่บนการ์ด ดูพื้นที่ว่างที่แถบด้านข้าง

> **หมายเหตุ** ถ้าระบุไฟล์ที่เกี่ยวข้องได้ไม่ครบ แอปจะปิดการลบ แต่ยังกด “สำรองลงพีซี” เพื่อเก็บไฟล์ที่แสดงได้

![สำรองลงพีซี · เพิ่มพื้นที่ว่าง](docs/screenshots/th-backup.png)

</details>

<details>
<summary>กู้คืนเกม · กู้คืนเฉพาะเซฟ</summary>

**กู้คืนเกม** — นำเกมและเซฟกลับตำแหน่งเดิมบนการ์ด ข้อมูลสำรองยังอยู่บนพีซี

1. **เลือกสำเนา** เชื่อมต่อการ์ดแล้วค้นเกมใน “คลังเกมบนพีซี” หากมีหลายชุดให้เลือกตามวันที่
2. **ตรวจเซฟ** ก่อนแทนที่เซฟ แอปจะสำรองเกมปัจจุบันลงพีซี เซฟที่ใช้ร่วมกันบนการ์ดจะคงเดิม
3. **ยืนยัน** กด “กู้คืนเกมและเซฟ” ตรวจไฟล์กับไดรฟ์ปลายทางแล้วกดปุ่มเดิมเพื่อยืนยัน

> **หมายเหตุ** ถ้ามีไฟล์เกมอื่นที่ตำแหน่งเดียวกัน แอปจะหยุดกู้คืน ตรวจเส้นทางในข้อความผิดพลาดแล้วสำรองเกมบนการ์ดแยกไว้

**กู้คืนเฉพาะเซฟ** — ย้อนกลับไปเล่นจากจุดเดิมโดยคงไฟล์เกมบนการ์ดไว้

1. **เลือกสำเนา** เชื่อมต่อการ์ด รอให้สแกนเสร็จ เปิดคลังเกมบนพีซีแล้วเลือกตามวันที่
2. **ตรวจเซฟ** ถ้าสำเนามีเซฟ ให้กด “กู้คืนเฉพาะเซฟ” แล้วตรวจไฟล์และไดรฟ์ปลายทาง
3. **ยืนยัน** กดปุ่มเดิมอีกครั้ง แอปจะสำรองเกมปัจจุบันลงพีซีก่อนแทนที่เซฟที่ต่างกัน โดยไม่เขียนทับเซฟที่ใช้ร่วมกัน

> **หมายเหตุ** ต้องมีไฟล์เกมเดิมที่ตำแหน่งเดิม ถ้าลบเกมแล้วให้เลือก “กู้คืนเกมและเซฟ”

**นำเข้าเซฟ** — ใช้กับไฟล์เซฟเดี่ยวที่เก็บแยกไว้บนพีซี

1. **เลือกเกมและไฟล์** เปิดเกมในหน้าเกม กด “นำเข้าเซฟ” เลือกไฟล์ที่ใช้กับเกมและอีมูเลเตอร์นั้นได้
2. **เลือกปลายทาง** เลือกเซฟเดิมหรือ “จับคู่ตามชื่อไฟล์” สำหรับ RetroArch เช่น .sav, .srm และ .state ตรวจเส้นทางข้างลูกศร
3. **นำเข้า** กด “นำเข้าเซฟ” หากเซฟปลายทางต่างกัน แอปจะสำรองเกมปัจจุบันลงพีซีก่อนแทนที่เซฟ

> **หมายเหตุ** PSP และ NDS ต้องมีช่องเซฟเดิม ถ้าไม่มี ให้เซฟบนเครื่องแล้วเชื่อมต่อใหม่ ไฟล์ที่ใช้ร่วมกันจะเลือกไม่ได้

![กู้คืนเกม · กู้คืนเฉพาะเซฟ](docs/screenshots/th-restore.png)

</details>

<details>
<summary>รู้จักเครื่องมือ · รายการโปรดและบันทึก</summary>

**รู้จักเครื่องมือ** — เปิด “เครื่องมือ” บนแถบด้านข้าง เมื่อสแกนการ์ดเสร็จจะจัดการเกมและเซฟได้

1. **จัดเกม** รวมเกมไว้ใน “คอลเลกชันของฉัน” ใช้ “ค้นหาปกเกม” เพื่อเติมปกที่ขาด
2. **พื้นที่และเซฟ** เปิด “พื้นที่จัดเก็บ” เพื่อตรวจเกมซ้ำหรือย้ายการ์ด เปิด “ประวัติไฟล์เซฟ” เพื่อดูรุ่นก่อน
3. **เชื่อมต่อ** เทียบรุ่นใน “เครื่องและเฟิร์มแวร์” ถ้าเครื่องรองรับ SFTP ใช้ “โอนผ่าน Wi-Fi” เพื่อรับส่งไฟล์ได้

> **หมายเหตุ** ถ้าใช้เครื่องมือไม่ได้ ให้ตรวจการเชื่อมต่อและข้อความด้านล่างหน้าจอ

**รายการโปรดและบันทึก** — เปิด “เกมทั้งหมด” ในหน้าเกมเพื่อดูรายการโปรด เกมล่าสุด เกมที่จบ หรือคอลเลกชัน

1. **จดบันทึก** เลือกเกม เปิด “บันทึกเกม” ใส่ชื่อที่แสดง คะแนน สถานะเล่นจบ และความคืบหน้า แล้วกด “บันทึกบนพีซี”
2. **ดูดาว** รายการโปรดรวมดาวจากเครื่องเกมและพีซี การเอาดาวพีซีออกในบันทึกเกมไม่เปลี่ยนรายการโปรดบนเครื่องเกม
3. **สร้างกลุ่ม** ในเครื่องมือ เปิด “คอลเลกชันของฉัน” กด “สร้างคอลเลกชัน” ตั้งชื่อ ติ๊กเกมแล้วกด “บันทึกบนพีซี”
4. **ดูความคืบหน้า** เปิด “สถิติตามช่วงเวลา” ในแดชบอร์ด เลือกช่วงเพื่อดูเวลาและจำนวนครั้งที่เพิ่มขึ้นตั้งแต่สแกนครั้งแรกบนพีซีนี้

> **หมายเหตุ** วันที่คือวันที่พีซีตรวจพบการเปลี่ยนแปลง อาจช้ากว่าวันที่เล่นจริง การเปลี่ยนชื่อที่แสดงไม่เปลี่ยนชื่อไฟล์

![เครื่องมือ](docs/screenshots/th-tools.png)

![คอลเลกชันของฉัน](docs/screenshots/th-collections.png)

![บันทึกเกม](docs/screenshots/th-notes.png)

</details>

<details>
<summary>เติมปกที่ขาด</summary>

**เติมปกที่ขาด** — ในเครื่องมือ เปิด “ค้นหาปกเกม” เพื่อหาชื่อไฟล์ที่คล้ายกันบนการ์ดก่อน หรือเริ่มจากรายละเอียดเกม

1. **ดูตัวอย่าง** เลือกเกมเพื่อดูปกที่แนะนำ กด “เลือกจากพีซี” ถ้าต้องการใช้ภาพเอง
2. **ค้นออนไลน์** เลือกระบบและชนิดภาพ กด “ค้นใน Libretro” แอปโหลดรายการจาก GitHub และดาวน์โหลดภาพเมื่อดูตัวอย่างหรือบันทึก
3. **ตรวจรุ่น** ถ้ามีหลายภาพ เลือกจากเมนูใต้ตัวอย่าง ตรวจภูมิภาคและรุ่น แล้วติ๊กทีละปกหรือทั้งหมดที่แสดง
4. **บันทึกลงการ์ด** กด “บันทึกที่เลือก” แล้วตรวจไฟล์ แอปเพิ่มภาพ PNG โดยเก็บไฟล์เดิมไว้

> **หมายเหตุ** ภาพต้องไม่เกิน 12 MiB และ 32 ล้านพิกเซล ปกจะถูกย่อให้พอดี 540 × 400 พิกเซลโดยคงสัดส่วน

![เติมปกที่ขาด](docs/screenshots/th-art.png)

</details>

<details>
<summary>พื้นที่และการย้ายการ์ด</summary>

**พื้นที่และการย้ายการ์ด** — เปิด “พื้นที่จัดเก็บ” ในเครื่องมือเพื่อเพิ่มพื้นที่ ตรวจไฟล์ หรือย้ายลงการ์ดใหญ่ขึ้น

1. **เพิ่มพื้นที่ว่าง** เลือกเกม ดูพื้นที่ที่จะได้คืน กด “ทบทวนที่เลือก” เมื่อยืนยัน แอปจะตรวจสำเนาบนพีซีก่อนลบเกม ไม่รวมเกมโปรดและเก็บไฟล์ที่ใช้ร่วมกันไว้
2. **ตรวจคลังเกม** กด “เริ่มตรวจ” เพื่อหาเกมซ้ำ ZIP เสีย ลิงก์ดิสก์เสีย และปกที่ขาด เกมเหมือนกันอาจมีเซฟต่างกัน
3. **คัดลอกการ์ด SD** เลือกระดับบนสุดของการ์ดใหม่ที่ว่างหรือโฟลเดอร์ว่างบนพีซี ตรวจต้นทางและปลายทาง กด “คัดลอกและตรวจสอบ”

> **หมายเหตุ** รวมไฟล์ซ่อนและการตั้งค่า ไม่แก้ต้นฉบับ ไม่ฟอร์แมตหรือเปลี่ยนพาร์ทิชัน เก็บการ์ดเดิมไว้จนทดสอบใบใหม่บนเครื่องแล้ว

![พื้นที่และการย้ายการ์ด](docs/screenshots/th-storage.png)

</details>

<details>
<summary>ประวัติไฟล์เซฟ</summary>

**ประวัติไฟล์เซฟ** — เปิด “ประวัติไฟล์เซฟ” ในเครื่องมือเพื่อเก็บเซฟของเกมแต่ละรุ่นในโฟลเดอร์สำรองบนพีซี

1. **เปิดการสำรอง** เปิดสำรองเซฟที่เปลี่ยนไปเมื่อเชื่อมต่อการ์ด ตั้งค่าแยกแต่ละใบ กด “สำรองตอนนี้” เพื่อเก็บเซฟปัจจุบัน
2. **กู้คืนรุ่นก่อน** ค้นชื่อเกมหรือไฟล์ ตรวจวันที่และช่องเซฟ การ “กู้คืนเฉพาะเซฟ” ต้องมีไฟล์เกมค่าแฮชตรงกันและช่องเดิมยังอยู่
3. **เก็บแยก** เซฟที่ใช้ร่วมกันใช้ได้เฉพาะ “ส่งออกไฟล์” เลือกชื่อใหม่บนพีซีเพื่อรักษาไฟล์เดิม

> **หมายเหตุ** ถ้าต้องการเก็บตัวเกม ให้กด “สำรองลงพีซี” ในรายละเอียดเกม หากเปลี่ยนโฟลเดอร์สำรอง ให้เลือกโฟลเดอร์เดิมเพื่อดูประวัติเก่า

![ประวัติไฟล์เซฟ](docs/screenshots/th-saves.png)

</details>

<details>
<summary>ตรวจเฟิร์มแวร์</summary>

**ตรวจเฟิร์มแวร์** — เปิด เครื่องมือ → เครื่องและเฟิร์มแวร์ เพื่อดูรุ่นทางการของ TG5040 และพื้นที่ว่างบนการ์ดที่เชื่อมต่อ

1. **ยืนยันรุ่น** เปิด Settings → Device information บนเครื่อง ติ๊กช่องในแอปเฉพาะเมื่อเป็น TRIMUI SMART PRO (TG5040)
2. **เปรียบเทียบ** ใส่เวอร์ชันสามส่วนคั่นด้วยจุด เช่น 1.1.1 แล้วกด “ตรวจเฟิร์มแวร์” เว้นว่างเพื่อดูเฉพาะรุ่นทางการล่าสุด
3. **อ่านบันทึก** อ่านการเปลี่ยนแปลง ตรวจรุ่นเครื่องและไฟล์บนหน้าดาวน์โหลดทางการ แอปไม่ติดตั้งเฟิร์มแวร์

> **หมายเหตุ** การ์ด SD อย่างเดียวบอกรุ่นที่ติดตั้งไม่ได้ ตั้งแต่ 1.1.0 รีเฟรชเฉพาะระบบที่เพิ่มเกมได้

![ตรวจเฟิร์มแวร์](docs/screenshots/th-device.png)

</details>

<details>
<summary>โอนผ่าน Wi-Fi</summary>

**โอนผ่าน Wi-Fi** — คุณสมบัติทดลองนี้ใช้ Wi-Fi เดียวกัน เครื่องเกมต้องมี SFTP และเข้าสู่ระบบด้วยรหัสผ่านได้ รองรับ SSH อย่างเดียวอาจไม่พอ

1. **เตรียมเชื่อมต่อ** ออกจากเกมและโหมดที่เก็บข้อมูล USB เปิด เครื่องมือ → โอนผ่าน Wi-Fi ใส่ IPv4 ส่วนตัวและพอร์ตของเครื่องเกม กด “แสดงคีย์โฮสต์”
2. **ตรวจคีย์** เทียบลายนิ้วมือ SHA-256 กับค่าใน SSH ของเครื่องหรือจากผู้ดูแลที่ไว้ใจได้ หากตรวจไม่ได้ให้ตัดการเชื่อมต่อ เข้าสู่ระบบเมื่อค่าตรงกันเท่านั้น
3. **คัดลอกไฟล์** ดับเบิลคลิกโฟลเดอร์ระบบใน Roms หรือโฟลเดอร์เซฟ เลือกคัดลอกไฟล์ลงพีซีหรือเครื่องเกม แอปไม่เขียนทับไฟล์เดิม
4. **ซิงก์เซฟ** ในโฟลเดอร์เซฟ กด “ซิงก์เซฟ” เลือกโฟลเดอร์บนพีซี ตรวจรายการแล้วคัดลอกไฟล์ที่ขาดทั้งสองทาง ข้ามโฟลเดอร์ย่อยและไฟล์ที่ขัดแย้งกัน

> **หมายเหตุ** แอปไม่เก็บข้อมูลเข้าสู่ระบบ ใช้ USB สำหรับเกมหลายไฟล์ การสำรองทั้งเกม หรือเมื่อเข้า /mnt/SDCARD ไม่ได้

![โอนผ่าน Wi-Fi](docs/screenshots/th-wifi.png)

</details>

<details>
<summary>อัปเดตแอป · แก้ปัญหาในแอป</summary>

**อัปเดตแอป** — อัปเดตแอป Windows โดยไม่เปลี่ยนเฟิร์มแวร์เครื่องเกม

1. **ตรวจรุ่นใหม่** เปิด “อัปเดต” ในแถบด้านข้างแล้วกด “ตรวจหาอัปเดต” ไฟล์ EXE จะตรวจเมื่อเปิดแอปโดยอัตโนมัติ ปิดได้ที่นี่
2. **ติดตั้ง** รอให้โอนเกมเสร็จแล้วกด “อัปเดตแล้วเปิดแอปใหม่” แอปตรวจ SHA-256 ก่อนเปิดใหม่และเก็บการตั้งค่ากับข้อมูลสำรองไว้
3. **ติดตั้งไม่ได้** ตรวจอินเทอร์เน็ตและพื้นที่ว่าง หรือกด “ดาวน์โหลดเอง” เพื่อรับ EXE ล่าสุดจาก GitHub แล้วเปิดจากโฟลเดอร์ที่เขียนได้

> **หมายเหตุ** ถ้าเปิดจากซอร์สโค้ด จะตรวจอัปเดตได้ด้วยตนเองเท่านั้น ให้นำโค้ดล่าสุดจาก GitHub มาใช้อัปเดต

**แก้ปัญหาในแอป** — เริ่มตรวจตามอาการที่เห็นในแอป

1. **ไม่พบการ์ด** ดูไดรฟ์ใน File Explorer ของ Windows กด “เลือกไดรฟ์” แล้วเลือกโฟลเดอร์ระดับบนสุดที่มี Roms และ Emus พร้อม RetroArch หรือ Imgs
2. **ไม่พบเกม** ในหน้าเกม ล้างคำค้น เลือก “ทุกระบบ” แล้วกด F5 ในหน้าอีมูเลเตอร์กด ⓘ เพื่อตรวจโฟลเดอร์และชนิดไฟล์ที่รองรับ
3. **โอนไม่สำเร็จ** ตรวจพื้นที่และสิทธิ์เขียนที่ปลายทาง เก็บข้อมูลสำรองบนไดรฟ์อื่นที่ไม่ใช่การ์ด หากไฟล์เปลี่ยนให้กด F5

> **หมายเหตุ** ถ้าโอนขัดข้องให้เก็บโฟลเดอร์ชั่วคราวที่ข้อความผิดพลาดระบุ ตรวจสำเนาบนพีซีและไฟล์ในการ์ดก่อนลองใหม่

![อัปเดตแอป · แก้ปัญหาในแอป](docs/screenshots/th-update.png)

</details>

[↑ กลับไปด้านบน](#trimui-smart-pro-manager)

---

<a name="guide-ar"></a>

## العربية

<div dir="rtl">

اعرف المساحة المتاحة وانقل الألعاب إلى الكمبيوتر أو أعدها مع ملفات حفظها.

**[تنزيل TRIMUI-Manager.exe · Windows x64](https://github.com/poplar0713/trimui-smart-pro-manager/releases/latest/download/TRIMUI-Manager.exe)**

انقر مرتين على الملف لتشغيل التطبيق دون تثبيت برامج إضافية.

> **لمستخدمي Windows** · في النسخة المصححة من v1.7.3، اضغط على «التحقق من التحديثات» داخل التطبيق. لا يمكن لملف EXE الذي نزّلته قبل تغيير اسم المستودع البحث عن تحديثات. انتظر انتهاء نقل الملفات، ثم أغلق التطبيق واستبدل ملف EXE مرة واحدة بالملف المتاح من الرابط أعلاه.

<a name="macos-ar"></a>

**[⬇ تنزيل ملف DMG لنظام macOS · Apple Silicon · v1.7.4](https://github.com/poplar0713/trimui-smart-pro-manager/releases/download/v1.7.4/TRIMUI-Manager-macOS-arm64.dmg)**

يعمل على أجهزة Mac المزوّدة بشريحة Apple ‏(M1 أو أحدث) مع macOS 26 أو أحدث. أجهزة Mac بمعالج Intel غير مدعومة.

<details>
<summary>التشغيل الأول على Mac · الأذونات · التحديثات</summary>

إصدار Mac غير موثّق من Apple، لذا يجب السماح بفتحه بنفسك في المرة الأولى.

1. افتح ملف DMG واسحب **TRIMUI Manager** إلى مجلد **التطبيقات** (Applications). افتح التطبيق من مجلد التطبيقات، لا من داخل DMG.
2. إذا ظهر تحذير بأنه لا يمكن فتح التطبيق، فانقر **تم** (Done).
3. بعد ذلك مباشرة افتح **إعدادات النظام ← الخصوصية والأمن** (Privacy & Security)، ومرّر إلى قسم **الأمن** وانقر **فتح على أي حال** (Open Anyway). أدخل كلمة السر ثم انقر **فتح على أي حال** مرة أخرى. بعدها سيفتح التطبيق مباشرة.
4. إذا ذكر macOS فقط أن التطبيق تالف ولم يظهر زر **فتح على أي حال**، فتأكد من أنك نزّلت الملف من قسم Releases في هذا المستودع. ثم نفّذ الأمر التالي في تطبيق Terminal وافتح التطبيق مجددًا.

```
xattr -dr com.apple.quarantine "/Applications/TRIMUI Manager.app"
```

**الأذونات**  عندما يقرأ التطبيق بطاقة SD لأول مرة، يطلب macOS إذنًا للوصول إلى الملفات على وحدة تخزين قابلة للإزالة. انقر **سماح**. واسمح أيضًا بالوصول إلى الشبكة المحلية عند البحث عن الجهاز للنقل عبر Wi-Fi. إذا رفضت الإذن، فشغّل TRIMUI Manager في **الملفات والمجلدات** (Files & Folders) و**الشبكة المحلية** (Local Network) ضمن **إعدادات النظام ← الخصوصية والأمن**.

**بطاقة SD**  يعثر التطبيق على البطاقة عند توصيلها. إذا لم يعثر عليها، فانقر **اختيار محرك الأقراص** واختر المجلد الرئيسي للبطاقة من الشريط الجانبي في Finder. أخرج البطاقة من Finder ‏(⏏) قبل فصلها.

**الملفات المخفية**  قد يؤدي نسخ الملفات إلى البطاقة عبر Finder إلى إنشاء ملفات مخفية تبدأ أسماؤها بـ `._`. لا تُنشأ هذه الملفات عند النقل باستخدام التطبيق. إذا ظهرت هذه العناصر في قائمة الجهاز، فنفّذ `dot_clean -m /Volumes/CARD_NAME` في Terminal.

**التحديثات**  يتحقق تطبيق Mac من وجود إصدار جديد عند بدء التشغيل لكنه لا يثبّته بنفسه. عند صدور إصدار جديد، نزّل ملف DMG من الرابط أعلاه واستبدل التطبيق في مجلد التطبيقات. تبقى الإعدادات والنسخ الاحتياطية (افتراضيًا في `TRIMUI Backups` داخل مجلد المستخدم) كما هي. قد تحتاج إلى تكرار الخطوتين 2 و3 عند فتح الإصدار الجديد أول مرة.

</details>

**v1.7.4** · بعد تثبيت لعبة أو استعادتها، يتحقق التطبيق من ظهورها في قائمة الألعاب على الجهاز. اختر الألعاب المفقودة من «إصلاح القائمة». يحفظ التطبيق نسخة احتياطية من القائمة الأصلية على الكمبيوتر ويتحقق منها قبل إضافة الألعاب التي اخترتها فقط.

<details>
<summary>مكتبة الكمبيوتر · مزامنة · BIOS · النقل عبر Wi-Fi</summary>

رتّب ألعابك على الكمبيوتر دون توصيل جهاز الألعاب، ثم وصّله لنقل الألعاب التي تختارها فقط.

**مكتبة الكمبيوتر**  يظهر مسار النسخ الاحتياطية في الأعلى. اضغط «فتح المجلد» لعرض الملفات في مستكشف الملفات أو «إدارة المجلدات» لإعداد المكتبة.

- **مجلد النسخ الاحتياطية**  اضغط «تغيير المجلد» لاختيار مكان الحفظ أو «استخدام الافتراضي» للعودة إلى المسار الأصلي. تبقى النسخ السابقة في مكانها.
- **ملفات الألعاب على الكمبيوتر**  اختر المنصة أو اترك التطبيق يتعرّف عليها تلقائيًا. اضغط «إضافة ملفات» أو «إضافة مجلد»، أو اسحب العناصر إلى القائمة. يحتفظ خيار «إزالة من القائمة فقط» بالملفات الأصلية في مكانها.

اختر مجلدين منفصلين للألعاب والنسخ الاحتياطية، وتجنّب وضع أحدهما داخل الآخر. اضغط «حفظ الإعدادات». افتح اللعبة لتعديل الغلاف والملاحظات. إضافة لعبة تسجّل مسار ملفها فقط. لعرض النسخ الاحتياطية القديمة، اختر المجلد السابق مجددًا واضغط «حفظ الإعدادات».

![إدارة المجلدات](docs/screenshots/ar-folders.png)

**مزامنة**

1. وصّل البطاقة وافتح «مزامنة» من الشريط الجانبي. حدّد الألعاب يدويًا أو اضغط «مزامنة مع الكمبيوتر» لإضافة الألعاب الظاهرة بحالة «على الكمبيوتر فقط» أو «على الجهاز فقط» إلى التحديد الحالي. لا يبدأ النقل في هذه الخطوة.
2. ينشئ `SD → PC` نسخة احتياطية من اللعبة وملفات الحفظ المكتشفة على الكمبيوتر. يثبّت `PC → SD` اللعبة أو يستعيد نسخة احتياطية. لا تحذف المزامنة أي لعبة.
3. إذا ظهرت «ملفات حفظ مختلفة»، فاختر الصف وحدّد اتجاه النقل يدويًا. قبل استبدال ملف حفظ على البطاقة، ينسخ التطبيق اللعبة وملفات الحفظ الحالية احتياطيًا إلى الكمبيوتر.
4. تبقى الألعاب محدّدة حتى عند إخفائها باستخدام المرشّحات. تحقّق من المساحة المتاحة على الكمبيوتر والبطاقة. اضغط «مراجعة التغييرات» لمراجعة القائمة كاملة، ثم «تنفيذ المحدد» لبدء النقل.

![مزامنة](docs/screenshots/ar-sync.png)

**إضافة عدة ألعاب**  اسحب الملفات أو المجلدات إلى «الألعاب» أو اختر «… ← إضافة عدة ألعاب». حدّد المنصة يدويًا عند الشك ثم راجع النتائج والمساحة الإجمالية المطلوبة. يحدّد التطبيق تلقائيًا الألعاب التي لا تحتاج إلى مراجعة إضافية. ألغِ تحديد الألعاب التي تريد تخطّيها.

**فحص النسخ الاحتياطية**  افتح «مكتبة الكمبيوتر ← … ← فحص النسخ الاحتياطية» لمقارنة بصمات SHA-256 حتى دون توصيل البطاقة. راجع الملفات المفقودة أو التالفة وتاريخ آخر فحص.

**اقتراح ألعاب**

من «تحرير مساحة» اضغط «اقتراح ألعاب» لتوفير المساحة المطلوبة. يمكنك تفعيل «المكتملة أولًا». تُستبعد الألعاب المفضلة وما لعبته خلال آخر 30 يومًا. فعّل «+ التاريخ غير متاح» لإدراج الألعاب التي لا يُعرف تاريخ تشغيلها. ربما لعبتها من قبل، لذا راجع القائمة قبل تأكيد النسخ الاحتياطي والإزالة.

**الأدوات ← تحديد الألعاب وفحص BIOS**  اضغط على «اختر ملف اللعبة» لعرض اسم اللعبة ومعرّفها من ملف ISO أو CSO لألعاب PSP دون فهرس. لمقارنة المجاميع الاختبارية، اختر المنصة ثم اضغط على «تنزيل الفهرس» لتنزيل فهرس Libretro أو «استيراد DAT» لفتح ملف DAT أو XML. لملفات ISO وCSO الخاصة بألعاب PSP، اضغط على «فحص المجموع الاختباري». تُفحص الألعاب الأخرى تلقائيًا عند توفر الفهرس. عدم وجود تطابق لا يعني أن الملف تالف. تعرض علامة BIOS الملفات اللازمة ومساراتها. عند البحث عن الأغلفة، اختر كل المنصات للبحث فيها معًا. عاين النتائج غير المؤكدة قبل تحديدها.

PPSSPP · لا تحتاج ألعاب PSP إلى ملف BIOS منفصل. يقتصر فحص BIOS على قراءة ملفات أنوية المحاكاة المدعومة من البطاقة المتصلة. جرّب تشغيل اللعبة على الجهاز.

![الأدوات ← تحديد الألعاب وفحص BIOS](docs/screenshots/ar-bios.png)

**الأدوات ← قوائم الألعاب**  اختر نظامًا وعدّل الأسماء أو استوردها من `gamelist.xml`. تتغير فقط العناصر الموجودة في `cache7` الأصلي، ويحتفظ الكمبيوتر بنسخة احتياطية. قد يؤدي تحديث القائمة على الجهاز إلى إعادة ضبط الأسماء. صدّر سجل اللعب بصيغة CSV أو HTML وشارك المجموعات بصيغة JSON.

![الأدوات ← قوائم الألعاب](docs/screenshots/ar-lists.png)

**إصلاح قائمة الألعاب على الجهاز**  بعد نسخ الألعاب، يتحقق التطبيق تلقائيًا من ظهورها في القائمة. افتح «الأدوات ← قوائم الألعاب ← إصلاح القائمة» واختر المنصة وحدّد الألعاب الناقصة. اضغط على «إضافة الألعاب المحددة» ثم «إضافة إلى القائمة». يحفظ التطبيق أولًا نسخة احتياطية من القائمة الأصلية على الكمبيوتر. إذا لم يتوفر الإصلاح، فاختر ⁦Game → MENU → Refresh Roms⁩ على جهاز الألعاب.

![إصلاح قائمة الألعاب على الجهاز](docs/screenshots/ar-repair.png)

**[النقل عبر Wi-Fi · mDNS](docs/screenshots/ar-wifi.png)**  يعرض «البحث عن الأجهزة» أجهزة الألعاب التي تعلن عن نفسها عبر mDNS على شبكة Wi-Fi نفسها. إذا لم يظهر جهازك، فأدخل عنوان IP. احفظ العنوان وبصمة المفتاح ليحاول التطبيق الاتصال مجددًا عند فتح النافذة في المرة القادمة. طابق البصمة وسجّل الدخول بنفسك في كل مرة. بعد الاتصال عبر SFTP افتح «حالة الجهاز». تتجدد القراءات كل 3 ثوانٍ وتشير الشرطة (—) إلى عدم توفر القراءة.

استخدم `A− / A+` في الدليل أو الأدوات لتغيير حجم النص. يحفظ التطبيق اختيارك للشاشتين معًا.

</details>

تغيّر القائمة أسفل الشريط الجانبي لغة التطبيق والدليلين دون تغيير لغة جهاز الألعاب. احفظ واخرج. افتح App ثم USB Storage ووصّل كابل بيانات USB. لاستخدام قارئ بطاقات أطفئ الجهاز قبل نزع البطاقة.

تعرض لقطات الشاشة مكتبة ألعاب تجريبية.

![الألعاب](docs/screenshots/ar-library.png)

<details>
<summary>توصيل البطاقة</summary>

**توصيل البطاقة** — عند فتح التطبيق يبحث عن بطاقة Smart Pro المتصلة بالكمبيوتر.

1. **توصيل الجهاز** احفظ واخرج. افتح App ثم USB Storage ووصّل كابل بيانات USB. لاستخدام قارئ بطاقات أطفئ الجهاز قبل نزع البطاقة.
2. **اختيار البطاقة** إذا ظهرت عدة بطاقات أو لم تظهر بطاقتك، اضغط «اختيار محرك الأقراص» واختر المجلد الجذري الذي يضم Roms وEmus.
3. **مراجعة المساحة** ابحث عن «متصل» وتحقق من حرف محرك الأقراص والمساحة المتاحة والإجمالية. بعد الفحص افتح «الألعاب».
4. **الفصل بأمان** انتظر انتهاء النقل، ثم أخرج القرص من Windows وانتظر رسالة السماح قبل فصل الكابل أو نزع البطاقة.

> **ملاحظة** يتطلب التعرف على البطاقة وجود Roms وEmus في الجذر ومعهما RetroArch أو Imgs على الأقل.

</details>

<details>
<summary>جولة في التطبيق</summary>

**جولة في التطبيق** — دليل الاستخدام · جهاز الألعاب / التطبيق

1. **اللغة** تغيّر القائمة أسفل الشريط الجانبي لغة التطبيق والدليلين دون تغيير لغة جهاز الألعاب.
2. **الألعاب** في «الألعاب» انقر على غلاف لمراجعة ملفات النسخ الاحتياطي. للاستعادة افتح «مكتبة الكمبيوتر».
3. **المساعدة** اضغط F1 في الألعاب أو المحاكيات أو لوحة المعلومات أو مكتبة الكمبيوتر لشرح الشاشة. ابحث في تبويب الدليل عبر Ctrl+F.

> **ملاحظة** إذا ضاقت المساحة راجع «تحرير مساحة». لشرح أزرار الجهاز وإعداداته افتح تبويب «جهاز الألعاب».

اختر **عرض مكبّر** لرؤية لقطة شاشة التطبيق كاملة أو الرسم التوضيحي للجهاز. يبيّن الإطار الأخضر موضع عنصر التحكم. اضغط على **Ctrl+1** للحجم الأصلي، و**Ctrl+0** لملاءمة النافذة، و**Esc** للعودة.

![جهاز الألعاب](docs/screenshots/ar-guide.png)

![خطوات إخلاء مساحة بعد النسخ الاحتياطي وزر فتح قائمة الألعاب](docs/screenshots/ar-app-guide.png)

</details>

<details>
<summary>البحث عن لعبة · التصفح حسب المحاكي</summary>

**البحث عن لعبة** — افتح «الألعاب» للبحث بالاسم أو لمعرفة أكبر الألعاب حجمًا.

1. **البحث** اضغط Ctrl+F واكتب جزءًا من العنوان أو اسم الملف. يظهر عدد النتائج في الأعلى.
2. **التصفية والترتيب** اختر منصة من «كل المنصات». بدّل «حسب الاسم» إلى «الأكبر أولًا» لترتيب الألعاب بالحجم.
3. **مراجعة الملفات** انقر الغلاف لمعرفة المنصة والحجم والحفظ والملفات. مرّر المؤشر فوق اسم الملف لعرض مساره.

> **ملاحظة** إذا لم تجد اللعبة اضغط «مسح عوامل التصفية» لمسح البحث وعرض كل المنصات.

**التصفح حسب المحاكي** — افتح «المحاكيات» لمعرفة منصات كل محاكي وألعابه.

1. **البحث عن محاكي** اختر «حسب المحاكي» وابحث بالاسم. انقر بطاقته لعرض الألعاب المرتبطة به افتراضيًا.
2. **فصل المنصات** انقر سهم الرجوع بالأعلى واختر «حسب المنصة» لفصل المنصات حتى إن استخدمت المحاكي نفسه.
3. **لوحة المعلومات ⓘ** انقر ⓘ لعرض وصف المنصة ومجلد الألعاب وخيارات التشغيل والصيغ المكتشفة على البطاقة.

> **ملاحظة** تتبع المجموعات إعدادات البطاقة الافتراضية وقد تختار محاكيًا آخر للعبة معينة على الجهاز.

![المحاكيات](docs/screenshots/ar-emulators.png)

![تفاصيل المنصة والمحاكي](docs/screenshots/ar-emulator-info.png)

</details>

<details>
<summary>سجل اللعب</summary>

**سجل اللعب** — تصفّح سجل الألعاب الموجودة على البطاقة في علامات التبويب الثلاث في «لوحة المعلومات». انقر على لعبة لعرض تفاصيلها، بما فيها الحد الأدنى المؤكد لمرات التشغيل.

1. **وقت اللعب** يظهر ما سجّله RetroArch فقط، وقد يشمل الوقت فترات التوقف المؤقت.
2. **لُعبت مؤخرًا** يظهر سجل الجهاز أولًا ثم الألعاب الأخرى حسب المحاكي.
3. **أُضيفت مؤخرًا** الترتيب حسب تاريخ إنشاء الملف على البطاقة، ويشمل الألعاب المستعادة أو المنسوخة مجددًا.

> **ملاحظة** تظهر اللعبة التي شغّلتها أكثر من غيرها في «الأكثر تشغيلًا» أعلى الصفحة. افتح «الإحصاءات» لمعرفة عدد مرات التشغيل المسجّلة خلال الفترة المحددة. اضغط F5 للتحديث.

![سجل اللعب](docs/screenshots/ar-dashboard.png)

</details>

<details>
<summary>إضافة لعبة</summary>

**إضافة لعبة** — راجع المساحة أولًا. جرّب اللعبة على الجهاز بعد النسخ لأن التشغيل يعتمد على المحاكي وBIOS.

1. **اختيار المنصة** من «الألعاب» اختر «إضافة لعبة» وحدّد المنصة. يعرض حقل ملف اللعبة الامتدادات المقبولة.
2. **اللعبة والغلاف** اضغط «اختيار ملف» ليبدأ الفحص التلقائي. يمكنك إضافة غلاف PNG أو JPG أو JPEG أو WebP أو BMP.
3. **مراجعة النتيجة** عند تعذر النسخ أصلح المشكلة واضغط «إعادة الفحص». إذا لزم التدقيق فلا تختر «نسخ على أي حال» إلا إذا تأكدت من توافق الملف.
4. **النسخ** بعد اجتياز فحص التنسيق راجع المسار بجانب السهم واضغط «نسخ إلى الجهاز». انتظر اكتمال النقل قبل الفصل.

> **ملاحظة** للألعاب متعددة المسارات اختر ملف .cue إن دعمته المنصة. ينسخ التطبيق ملفات .bin المشار إليها أيضًا، فأبقها في مساراتها المحددة.

![إضافة لعبة](docs/screenshots/ar-install.png)

![مراجعة النتيجة](docs/screenshots/ar-check.png)

</details>

<details>
<summary>نسخ احتياطي إلى الكمبيوتر · تحرير مساحة</summary>

**نسخ احتياطي إلى الكمبيوتر** — احتفظ باللعبة على البطاقة وأنشئ نسخة على الكمبيوتر في مجلد مستقل لكل عملية.

1. **الوجهة** افتح «مكتبة الكمبيوتر ← إدارة المجلدات ← تغيير المجلد». اختر مجلدًا على الكمبيوتر خارج البطاقة، ثم اضغط «حفظ الإعدادات».
2. **ملفات الحفظ** انقر الغلاف في «الألعاب» وراجع القائمة. تُنسخ الملفات المدرجة فقط، فانسخ الباقي على حدة.
3. **النسخ** اضغط «نسخ احتياطي إلى الكمبيوتر». بعد النقل راجع اسم اللعبة والتاريخ في «مكتبة الكمبيوتر».

> **ملاحظة** لا ينقل تغيير المجلد النسخ القديمة. اختر المجلد السابق لعرضها من جديد.

**تحرير مساحة** — انقل لعبة نادرًا ما تلعبها إلى الكمبيوتر لإفساح المجال للعبة جديدة.

1. **اختيار اللعبة** رتّب «الألعاب» باختيار «الأكبر أولًا» وانقر الغلاف. راجع ملفات الحفظ والمساحة على الكمبيوتر.
2. **تأكيد الإزالة** اضغط «نسخ احتياطي وإزالة من الجهاز». راجع الملفات ومجلد النسخ ثم اضغط الزر نفسه للتأكيد.
3. **المساحة المتاحة** يقارن التطبيق بصمات SHA-256 للأصول والنسخ قبل إزالة الملفات. تبقى الملفات المشتركة على البطاقة. راجع المساحة في الشريط الجانبي.

> **ملاحظة** إذا تعذّر تحديد الملفات المرتبطة تُعطّل الإزالة. يظل بإمكانك نسخ الملفات الظاهرة احتياطيًا إلى الكمبيوتر.

![نسخ احتياطي إلى الكمبيوتر · تحرير مساحة](docs/screenshots/ar-backup.png)

</details>

<details>
<summary>استعادة لعبة · استعادة ملفات الحفظ فقط</summary>

**استعادة لعبة** — أعد اللعبة وملفات حفظها إلى مواقعها الأصلية، مع إبقاء النسخة على الكمبيوتر.

1. **اختيار النسخة** وصّل البطاقة وابحث عن اللعبة في «مكتبة الكمبيوتر». اختر النسخة حسب التاريخ.
2. **مراجعة الحفظ** قبل استبدال ملف حفظ ينسخ التطبيق اللعبة الحالية احتياطيًا إلى الكمبيوتر. يحتفظ بملفات الحفظ المشتركة الموجودة على البطاقة.
3. **التأكيد** اضغط «استعادة اللعبة وملفات الحفظ» وراجع الملفات ومحرك الأقراص ثم اضغط الزر مجددًا للتأكيد.

> **ملاحظة** تتوقف الاستعادة إذا شغل ملف لعبة مختلف المسار نفسه. راجع مسار الخطأ وانسخ اللعبة على البطاقة احتياطيًا على حدة.

**استعادة ملفات الحفظ فقط** — عد إلى نقطة سابقة دون تغيير ملف اللعبة على البطاقة.

1. **اختيار النسخة** وصّل البطاقة وانتظر اكتمال الفحص. افتح «مكتبة الكمبيوتر» واختر نسخة حسب التاريخ.
2. **مراجعة الملفات** إن تضمنت النسخة ملفات حفظ فاختر «استعادة ملفات الحفظ فقط» وراجع الملفات ومحرك الأقراص الوجهة.
3. **التأكيد** اضغط الزر نفسه مجددًا. ينسخ التطبيق اللعبة الحالية احتياطيًا قبل استبدال أي حفظ مختلف، ولا يستبدل ملفات الحفظ المشتركة.

> **ملاحظة** يجب أن يكون ملف اللعبة نفسه في مساره الأصلي. إذا أزلته اختر «استعادة اللعبة وملفات الحفظ».

**استيراد ملف حفظ** — استورد ملف حفظ منفردًا من الكمبيوتر.

1. **اختيار اللعبة والملف** افتح اللعبة في «الألعاب» واختر «استيراد ملف حفظ» ثم ملفًا متوافقًا مع اللعبة والمحاكي.
2. **تحديد الوجهة** اختر حفظًا موجودًا أو «مطابقة باسم الملف» لملفات RetroArch مثل .sav و.srm و.state. راجع المسار بجوار السهم.
3. **الاستيراد** اضغط «استيراد ملف حفظ». قبل استبدال حفظ مختلف في الوجهة ينسخ التطبيق اللعبة الحالية احتياطيًا إلى الكمبيوتر.

> **ملاحظة** تتطلب PSP وNDS خانة موجودة. إذا لم تظهر فاحفظ على الجهاز وأعد التوصيل. لا يمكن اختيار الملفات المشتركة.

![استعادة لعبة · استعادة ملفات الحفظ فقط](docs/screenshots/ar-restore.png)

</details>

<details>
<summary>جولة في الأدوات · المفضلة والملاحظات</summary>

**جولة في الأدوات** — افتح «الأدوات» من الشريط الجانبي. بعد فحص البطاقة يمكنك إدارة الألعاب وملفات الحفظ.

1. **تنظيم الألعاب** اجمع الألعاب في «مجموعاتي» واستخدم «البحث عن أغلفة» لإضافة الصور الناقصة.
2. **المساحة والحفظ** افتح «التخزين» لفحص التكرار أو النقل إلى بطاقة أخرى. راجع «سجل الحفظ» للنسخ السابقة.
3. **الاتصال** قارن الإصدارات في «الجهاز والبرنامج الثابت». إذا كان جهازك يدعم SFTP فتبادل الملفات عبر «النقل عبر Wi-Fi».

> **ملاحظة** إذا كانت أداة غير متاحة فتحقق من الاتصال والرسالة أسفل الشاشة.

**المفضلة والملاحظات** — من «الألعاب» افتح «كل الألعاب» لعرض المفضلة أو الألعاب الأخيرة أو المكتملة أو مجموعة معينة.

1. **التدوين** اختر لعبة ثم «ملاحظات اللعبة». أدخل اسم عرض وتقييمًا وحالة الإكمال وملاحظات التقدم ثم اختر «حفظ على الكمبيوتر».
2. **النجوم** تشمل «المفضلة» نجوم الجهاز والكمبيوتر. إلغاء نجمة الكمبيوتر من الملاحظات لا يغيّر مفضلة الجهاز.
3. **إنشاء مجموعة** من «الأدوات» افتح «مجموعاتي» ثم «مجموعة جديدة». سمّها وحدّد الألعاب واضغط «حفظ على الكمبيوتر».
4. **متابعة التقدم** افتح «الإحصاءات» في «لوحة المعلومات» واختر فترة لعرض الزيادة في الوقت ومرات التشغيل منذ أول فحص على هذا الكمبيوتر.

> **ملاحظة** يعرض التاريخ يوم رصد التغييرات وقد يختلف عن يوم اللعب. لا يغيّر اسم العرض اسم الملف.

![الأدوات](docs/screenshots/ar-tools.png)

![مجموعاتي](docs/screenshots/ar-collections.png)

![ملاحظات اللعبة](docs/screenshots/ar-notes.png)

</details>

<details>
<summary>إضافة الأغلفة الناقصة</summary>

**إضافة الأغلفة الناقصة** — من «الأدوات» افتح «البحث عن أغلفة» لمقارنة أسماء الملفات على البطاقة، أو ابدأ من تفاصيل اللعبة.

1. **المعاينة** حدّد اللعبة لمعاينة الغلاف المقترح. لاستخدام صورتك اضغط «اختيار من الكمبيوتر».
2. **البحث عبر الإنترنت** اختر المنصة ونوع الصورة ثم «بحث في Libretro». يجلب التطبيق الفهرس من GitHub وينزّل الصورة عند المعاينة أو الحفظ.
3. **اختيار الإصدار** عند تعدد الصور استخدم القائمة أسفل المعاينة. تحقق من المنطقة والإصدار ثم حدّد صورًا منفردة أو كل الاقتراحات الظاهرة.
4. **الحفظ على البطاقة** اختر «حفظ المحدد» وراجع الملفات. يضيف التطبيق صور PNG ويحافظ على الملفات الموجودة.

> **ملاحظة** الحد الأقصى للصورة 12 MiB و32 ميغابكسل. تُحفظ الأبعاد ضمن 540 × 400 بكسل مع الحفاظ على النسب.

![إضافة الأغلفة الناقصة](docs/screenshots/ar-art.png)

</details>

<details>
<summary>المساحة ونسخ البطاقة</summary>

**المساحة ونسخ البطاقة** — افتح «التخزين» في «الأدوات» لتحرير مساحة أو فحص الملفات أو نقلها إلى بطاقة أكبر.

1. **تحرير مساحة** حدّد الألعاب وراجع المساحة المتوقعة واضغط «مراجعة التحديد». بعد التأكيد تُفحص النسخ على الكمبيوتر قبل الإزالة. تُستثنى المفضلة وتبقى الملفات المشتركة.
2. **فحص المكتبة** اضغط «بدء الفحص» لكشف التكرار وتلف ZIP ومراجع الأقراص المعطلة والأغلفة الناقصة. قد تختلف ملفات حفظ الألعاب المتطابقة.
3. **نسخ بطاقة SD** اختر جذر بطاقة جديدة فارغة أو مجلدًا فارغًا على الكمبيوتر. راجع المصدر والوجهة ثم اضغط «نسخ وتحقّق».

> **ملاحظة** يشمل النسخ الملفات المخفية والإعدادات دون تهيئة أو تغيير الأقسام. احتفظ بالبطاقة الأصلية حتى تجرّب الجديدة على الجهاز.

![المساحة ونسخ البطاقة](docs/screenshots/ar-storage.png)

</details>

<details>
<summary>سجل الحفظ</summary>

**سجل الحفظ** — افتح «سجل الحفظ» في «الأدوات» للاحتفاظ بإصدارات ملفات الحفظ في مجلد النسخ على الكمبيوتر.

1. **تفعيل النسخ** فعّل نسخ ملفات الحفظ المتغيرة عند توصيل البطاقة. اضغط «نسخ احتياطي الآن» لحفظ النسخة الحالية. اضبط كل بطاقة على حدة.
2. **استعادة إصدار سابق** ابحث باسم اللعبة أو الملف وراجع التاريخ والخانة. تتطلب «استعادة ملفات الحفظ فقط» تطابق بصمة ملف اللعبة ووجود الخانة الأصلية.
3. **نسخة مستقلة** للملفات المشتركة استخدم «تصدير الملف» فقط. اختر اسمًا جديدًا على الكمبيوتر لتجنّب استبدال ملف موجود.

> **ملاحظة** لحفظ اللعبة نفسها اضغط «نسخ احتياطي إلى الكمبيوتر» في تفاصيلها. لعرض سجل مجلد سابق اختره من جديد.

![سجل الحفظ](docs/screenshots/ar-saves.png)

</details>

<details>
<summary>فحص البرنامج الثابت</summary>

**فحص البرنامج الثابت** — من «الأدوات» افتح «الجهاز والبرنامج الثابت» لفحص إصدار TG5040 الرسمي والمساحة المتاحة على البطاقة المتصلة.

1. **تأكيد الطراز** افتح Settings ثم Device information على الجهاز. علّم المربع في التطبيق فقط إذا كان جهازك TRIMUI SMART PRO (TG5040).
2. **مقارنة الإصدارات** أدخل ثلاثة أرقام مفصولة بنقاط مثل 1.1.1 ثم اضغط «فحص البرنامج الثابت». اترك الحقل فارغًا لعرض أحدث إصدار رسمي فقط.
3. **ملاحظات الإصدار** اقرأ التغييرات وراجع الطراز والملفات في «التنزيلات الرسمية». لا يثبّت التطبيق البرنامج الثابت.

> **ملاحظة** لا تكفي البطاقة لتحديد الإصدار المثبّت. من الإصدار 1.1.0 يمكن تحديث قائمة المنصة التي أضفت ألعابًا إليها فقط.

![فحص البرنامج الثابت](docs/screenshots/ar-device.png)

</details>

<details>
<summary>النقل عبر Wi-Fi</summary>

**النقل عبر Wi-Fi** — ميزة تجريبية تتطلب شبكة Wi-Fi واحدة ودعم SFTP والدخول بكلمة مرور على الجهاز. قد لا يكفي SSH وحده.

1. **التجهيز** أغلق اللعبة ووضع تخزين USB. من «الأدوات» افتح «النقل عبر Wi-Fi»، وأدخل عنوان IPv4 الخاص بالجهاز ومنفذه ثم اضغط «عرض مفتاح المضيف».
2. **فحص المفتاح** قارن بصمة SHA-256 بما في إعدادات SSH للجهاز أو بما قدّمه مسؤول موثوق. إن تعذر التحقق فاقطع الاتصال. سجّل الدخول فقط عند التطابق.
3. **نسخ ملف** انقر مرتين لفتح مجلد منصة داخل Roms أو مجلد حفظ. انسخ ملفًا إلى الكمبيوتر أو الجهاز. لن تُستبدل الملفات الموجودة.
4. **مزامنة الحفظ** من مجلد الحفظ اضغط «مزامنة الحفظ» واختر مجلد الكمبيوتر. راجع القائمة وانسخ الناقص في الاتجاهين. تُتخطى المجلدات الفرعية والملفات المتعارضة.

> **ملاحظة** لا تُحفظ بيانات الدخول. استخدم USB للألعاب متعددة الملفات والنسخ الكاملة أو عند تعذّر الوصول إلى /mnt/SDCARD.

![النقل عبر Wi-Fi](docs/screenshots/ar-wifi.png)

</details>

<details>
<summary>تحديث التطبيق · حل مشكلات التطبيق</summary>

**تحديث التطبيق** — حدّث تطبيق Windows دون تغيير البرنامج الثابت للجهاز.

1. **البحث عن إصدار** افتح «التحديثات» في الشريط الجانبي واضغط «التحقق من التحديثات». يفحص ملف EXE تلقائيًا عند التشغيل ويمكنك تعطيل ذلك هنا.
2. **التثبيت** بعد انتهاء النقل اضغط «تحديث وإعادة التشغيل». يتحقق التطبيق من بصمة SHA-256 للملف ثم يعيد التشغيل مع الاحتفاظ بالإعدادات والنسخ الاحتياطية.
3. **إذا تعذر التثبيت** راجع اتصال الإنترنت والمساحة المتاحة أو اختر «تنزيل يدوي» لجلب أحدث EXE من GitHub وتشغيله من مجلد قابل للكتابة.

> **ملاحظة** عند التشغيل من الشفرة المصدرية لا يتوفر إلا الفحص اليدوي. نزّل أحدث شفرة من GitHub للتحديث.

**حل مشكلات التطبيق** — ابدأ بالعَرَض الذي يظهر في التطبيق.

1. **البطاقة غير ظاهرة** تأكد من ظهورها في مستكشف Windows. اضغط «اختيار محرك الأقراص» وحدّد جذر البطاقة الذي يحتوي Roms وEmus ومعهما RetroArch أو Imgs.
2. **لعبة مفقودة** في «الألعاب» امسح البحث واختر «كل المنصات» واضغط F5. في «المحاكيات» افتح ⓘ لمراجعة المجلد والصيغ المدعومة.
3. **فشل النقل** راجع المساحة وإذن الكتابة في الوجهة. احفظ النسخ على قرص مختلف عن البطاقة. إن تغيّرت الملفات فاضغط F5.

> **ملاحظة** بعد انقطاع النقل احتفظ بالمجلد المؤقت المذكور في الخطأ. راجع النسخة على الكمبيوتر وملفات البطاقة قبل المحاولة مجددًا.

![تحديث التطبيق · حل مشكلات التطبيق](docs/screenshots/ar-update.png)

</details>

[↑ العودة إلى أعلى الصفحة](#trimui-smart-pro-manager)

</div>

---

<a name="guide-fr"></a>

## Français

Consultez l’espace libre, déplacez des jeux sur le PC et remettez-les sur la console avec vos sauvegardes.

**[Télécharger TRIMUI-Manager.exe · Windows x64](https://github.com/poplar0713/trimui-smart-pro-manager/releases/latest/download/TRIMUI-Manager.exe)**

Double-cliquez sur le fichier pour lancer l’application. Aucune installation n’est nécessaire.

> **Si vous utilisez déjà l’application sous Windows** · Dans la version corrigée de la v1.7.3, cliquez sur « Rechercher une mise à jour ». Le fichier EXE téléchargé avant le changement de nom du dépôt ne peut plus rechercher de mises à jour. Attendez la fin des transferts, fermez l’application et remplacez une seule fois ce fichier par celui du lien ci-dessus.

<a name="macos-fr"></a>

**[⬇ Télécharger le DMG pour macOS · Apple Silicon · v1.7.4](https://github.com/poplar0713/trimui-smart-pro-manager/releases/download/v1.7.4/TRIMUI-Manager-macOS-arm64.dmg)**

Fonctionne sur les Mac avec puce Apple (M1 ou ultérieure) et macOS 26 ou ultérieur. Les Mac à processeur Intel ne sont pas pris en charge.

<details>
<summary>Premier lancement sur Mac · Autorisations · Mises à jour</summary>

La version Mac n’est pas notarisée par Apple. Vous devez donc autoriser son ouverture la première fois.

1. Ouvrez le DMG et faites glisser **TRIMUI Manager** dans le dossier **Applications**. Ouvrez l’app depuis Applications, pas depuis le DMG.
2. Si un avertissement indique que l’app ne peut pas être ouverte, cliquez sur **OK**.
3. Juste après, ouvrez **Réglages Système → Confidentialité et sécurité**, faites défiler jusqu’à **Sécurité** et cliquez sur **Ouvrir quand même**. Saisissez votre mot de passe, puis cliquez de nouveau sur **Ouvrir quand même**. L’app s’ouvrira ensuite directement.
4. Si macOS indique seulement que l’app est endommagée et que **Ouvrir quand même** n’apparaît pas, vérifiez que vous l’avez téléchargée depuis les Releases de ce dépôt. Exécutez ensuite la commande ci-dessous dans Terminal, puis rouvrez l’app.

```
xattr -dr com.apple.quarantine "/Applications/TRIMUI Manager.app"
```

**Autorisations**  Lorsque l’app lit la carte SD pour la première fois, macOS demande l’accès aux fichiers d’un volume amovible. Cliquez sur **Autoriser**. Autorisez aussi l’accès au réseau local lorsque vous recherchez la console pour un transfert Wi-Fi. Si vous avez refusé, activez TRIMUI Manager dans **Fichiers et dossiers** et **Réseau local**, sous **Réglages Système → Confidentialité et sécurité**.

**Carte SD**  L’app détecte la carte dès que vous la connectez. Sinon, cliquez sur **Choisir le lecteur** et sélectionnez le dossier racine de la carte dans la barre latérale du Finder. Éjectez la carte dans le Finder (⏏) avant de la débrancher.

**Fichiers cachés**  Copier des fichiers sur la carte avec le Finder peut créer des fichiers cachés dont le nom commence par `._`. Les fichiers transférés avec l’app n’en créent pas. Si ces éléments apparaissent sur la console, exécutez `dot_clean -m /Volumes/NOM_DE_LA_CARTE` dans Terminal.

**Mises à jour**  L’app Mac recherche les nouvelles versions au démarrage, mais ne les installe pas. Lorsqu’une nouvelle version paraît, téléchargez le DMG avec le lien ci-dessus et remplacez l’app dans Applications. Vos réglages et sauvegardes (par défaut dans `TRIMUI Backups`, dans votre dossier de départ) sont conservés. Il faudra peut-être refaire les étapes 2 et 3 à la première ouverture de la nouvelle version.

</details>

**v1.7.4** · Après une installation ou une restauration, l’application vérifie si le jeu figure dans la liste de la console. Dans « Réparer la liste », sélectionnez les jeux manquants. L’application sauvegarde la liste d’origine sur le PC et vérifie la copie avant d’ajouter uniquement les jeux sélectionnés.

<details>
<summary>Bibliothèque PC · Synchroniser · BIOS · Transfert Wi-Fi</summary>

Organisez vos jeux sur le PC sans brancher la console. Une fois celle-ci connectée, transférez uniquement les jeux de votre choix.

**Bibliothèque PC**  Le chemin des copies apparaît en haut. Cliquez sur **Ouvrir le dossier** pour l’afficher dans l’Explorateur de fichiers ou sur **Gérer les dossiers** pour configurer la bibliothèque.

- **Dossier des copies**  Cliquez sur **Changer de dossier** pour choisir la destination ou sur **Par défaut** pour rétablir le chemin initial. Les anciennes copies restent à leur emplacement.
- **Fichiers de jeux sur ce PC**  Choisissez une console ou gardez la détection automatique. Utilisez **Ajouter des fichiers** ou **Ajouter un dossier**. Vous pouvez aussi faire glisser les éléments dans la liste. **Retirer de la liste uniquement** préserve les originaux.

Choisissez des dossiers distincts pour les copies et les jeux, sans placer l’un dans l’autre. Cliquez sur **Enregistrer les réglages**. Ouvrez un jeu pour modifier sa jaquette ou vos notes. L’ajout d’un jeu enregistre uniquement son emplacement. Pour retrouver vos anciennes copies, sélectionnez à nouveau le dossier précédent et cliquez sur **Enregistrer les réglages**.

![Gérer les dossiers](docs/screenshots/fr-folders.png)

**Synchroniser**

1. Connectez la carte et ouvrez **Synchroniser** dans la barre latérale. Cochez les jeux un à un ou cliquez sur **Synchroniser avec le PC** pour ajouter à la sélection les jeux affichés avec la mention « Sur PC uniquement » ou « Sur console uniquement ». Le transfert ne démarre pas encore.
2. `SD → PC` copie le jeu et les sauvegardes détectées sur le PC. `PC → SD` installe un jeu ou restaure une copie. La synchronisation ne supprime aucun jeu.
3. Si vous voyez **Sauvegardes différentes**, sélectionnez la ligne et choisissez le sens du transfert. Avant de remplacer une sauvegarde sur la carte, l’application copie le jeu et les sauvegardes actuelles sur le PC.
4. Les jeux masqués par les filtres restent sélectionnés. Vérifiez l’espace libre sur le PC et la carte. Cliquez sur **Vérifier les changements** pour vérifier toute la liste, puis sur **Appliquer la sélection** pour lancer le transfert.

![Synchroniser](docs/screenshots/fr-sync.png)

**Ajouter des jeux**  Déposez les fichiers ou dossiers dans Jeux ou choisissez … → Ajouter des jeux. Précisez la console en cas de doute. Vérifiez les résultats et l’espace total requis. Les jeux qui ne nécessitent aucune autre vérification sont présélectionnés. Décochez ceux que vous souhaitez ignorer.

**Vérifier les sauvegardes**  Ouvrez Bibliothèque PC → … → Vérifier les sauvegardes pour comparer les empreintes SHA-256 même sans la carte. Vérifiez les fichiers manquants ou endommagés et la date du dernier contrôle.

**Suggérer des jeux**

Dans **Libérer de la place**, cliquez sur **Suggérer des jeux** pour récupérer l’espace nécessaire. Vous pouvez activer **Jeux terminés en premier**. Les favoris et les jeux lancés dans les 30 derniers jours sont exclus. **+ Date inconnue** ajoute les jeux sans date enregistrée. Vous y avez peut-être déjà joué, alors vérifiez la liste avant de confirmer la copie puis la suppression.

**Outils → Identification des jeux et BIOS**  Avec « Choisir un fichier de jeu », consultez le titre et l’identifiant d’un jeu PSP au format ISO ou CSO sans catalogue. Pour comparer les sommes de contrôle, choisissez une plateforme, puis « Télécharger le catalogue » pour le catalogue Libretro ou « Importer un DAT » pour un fichier DAT ou XML. Pour les ISO et CSO PSP, cliquez sur « Vérifier la somme de contrôle ». Les autres jeux sont vérifiés automatiquement si un catalogue est disponible. L’absence de correspondance ne signifie pas que le fichier est endommagé. L’onglet BIOS indique les fichiers nécessaires et leurs chemins. Pour les couvertures, recherchez sur toutes les consoles et prévisualisez les résultats incertains avant de les cocher.

PPSSPP · Les jeux PSP ne nécessitent pas de BIOS distinct. Le contrôle du BIOS lit uniquement les fichiers des cœurs pris en charge sur la carte connectée. Essayez le jeu sur la console.

![Outils → Identification des jeux et BIOS](docs/screenshots/fr-bios.png)

**Outils → Listes de jeux**  Choisissez un système et modifiez les noms ou importez-les depuis `gamelist.xml`. Seules les entrées du `cache7` d’origine sont modifiées. Le cache est sauvegardé sur le PC. Actualiser la liste sur la console peut réinitialiser les noms. Exportez l’historique en CSV ou HTML et partagez les collections en JSON.

![Outils → Listes de jeux](docs/screenshots/fr-lists.png)

**Réparer la liste des jeux de la console**  Après la copie, l’application vérifie si les jeux figurent dans la liste. Ouvrez « Outils → Listes de jeux → Réparer la liste », choisissez la plateforme et cochez les jeux manquants. Cliquez sur « Ajouter la sélection », puis sur « Ajouter à la liste ». L’application sauvegarde au préalable la liste d’origine sur le PC. Si la réparation est indisponible, choisissez Game → MENU → Refresh Roms sur la console.

![Réparer la liste des jeux de la console](docs/screenshots/fr-repair.png)

**[Transfert Wi-Fi · mDNS](docs/screenshots/fr-wifi.png)**  Rechercher des consoles affiche les appareils qui se signalent via mDNS sur le même réseau Wi-Fi. Si le vôtre n’apparaît pas, saisissez son adresse IP. Mémorisez l’adresse et l’empreinte pour tenter une reconnexion à la prochaine ouverture. Vérifiez l’empreinte et identifiez-vous à chaque fois. Après connexion SFTP, ouvrez État de la console. Les mesures sont actualisées toutes les 3 secondes. Un tiret (—) indique une donnée indisponible.

Réglez la taille du texte avec `A− / A+` dans le guide ou les outils. L’application mémorise ce réglage pour les deux écrans.

</details>

Le menu en bas à gauche règle la langue de l’application et des deux guides. La console garde sa propre langue. Sauvegardez et quittez le jeu. Ouvrez App → USB Storage sur la console et branchez un câble USB de données. Pour utiliser un lecteur, éteignez complètement la console avant de retirer la carte.

Les captures montrent une bibliothèque de démonstration.

![Jeux](docs/screenshots/fr-library.png)

<details>
<summary>Connecter la carte</summary>

**Connecter la carte** — Au démarrage, l’application cherche une carte microSD de Smart Pro connectée au PC.

1. **Brancher la console** Sauvegardez et quittez le jeu. Ouvrez App → USB Storage sur la console et branchez un câble USB de données. Pour utiliser un lecteur, éteignez complètement la console avant de retirer la carte.
2. **Choisir la carte** Si l’application détecte plusieurs cartes ou ne trouve pas la vôtre, cliquez sur Choisir le lecteur à gauche. Sélectionnez la racine contenant Roms et Emus.
3. **Vérifier la capacité** À gauche, vérifiez la mention « Connectée », la lettre du lecteur, l’espace libre et la capacité totale. Après l’analyse, ouvrez Jeux.
4. **Déconnecter** Attendez la fin des transferts et éjectez le lecteur dans Windows. Retirez la carte ou débranchez le câble après confirmation.

> **À savoir** La racine doit contenir Roms et Emus, ainsi qu’au moins l’un des dossiers RetroArch ou Imgs.

</details>

<details>
<summary>Découvrir l’application</summary>

**Découvrir l’application** — Guide · Console / Application PC

1. **Changer de langue** Le menu en bas à gauche règle la langue de l’application et des deux guides. La console garde sa propre langue.
2. **Gérer les jeux** Dans Jeux, cliquez sur une jaquette pour voir les fichiers à copier. Pour restaurer un jeu, ouvrez Bibliothèque PC.
3. **Trouver de l’aide** Depuis Jeux, Émulateurs, Tableau de bord ou Bibliothèque PC, appuyez sur F1 pour obtenir de l’aide. Dans le guide, Ctrl+F recherche dans l’onglet actif.

> **À savoir** Manque de place ? Consultez « Libérer de la place ». Pour les boutons et les réglages de la Smart Pro, ouvrez Console.

Cliquez sur **Agrandir** pour voir la capture complète de l’application ou le schéma de la console. Le cadre vert menthe indique la commande à utiliser. Appuyez sur **Ctrl+1** pour la taille réelle, **Ctrl+0** pour ajuster à la fenêtre et **Échap** pour revenir au guide.

![Console](docs/screenshots/fr-guide.png)

![Étapes pour libérer de l’espace après une sauvegarde et bouton pour ouvrir les jeux](docs/screenshots/fr-app-guide.png)

</details>

<details>
<summary>Trouver un jeu · Parcourir par émulateur</summary>

**Trouver un jeu** — Ouvrez Jeux pour chercher un titre ou voir lesquels occupent le plus de place.

1. **Recherche** Appuyez sur Ctrl+F et saisissez une partie du titre ou du nom de fichier. Le nombre en haut indique les résultats.
2. **Filtres et tri** Choisissez un système dans Tous les systèmes. Passez de Par nom à Taille décroissante pour voir les plus gros jeux en premier.
3. **Fichiers associés** Cliquez sur la jaquette pour voir le système, la taille, les sauvegardes et les fichiers. Survolez un fichier pour lire son chemin.

> **À savoir** Aucun résultat ? Cliquez sur Effacer les filtres pour vider la recherche et réafficher tous les systèmes.

**Parcourir par émulateur** — Dans Émulateurs, consultez les systèmes pris en charge par chaque émulateur et leurs jeux.

1. **Rechercher** Choisissez Par émulateur et saisissez le nom. Cliquez sur une vignette pour voir les jeux associés par défaut.
2. **Séparer les systèmes** Cliquez sur la flèche de retour en haut à gauche, puis sur Par système pour distinguer les systèmes qui partagent un émulateur.
3. **Consulter les détails** Le bouton ⓘ d’une vignette décrit le système, son dossier de jeux, les options de lancement et les formats trouvés sur la carte.

> **À savoir** Les groupes suivent les réglages par défaut de la carte. La console peut utiliser un autre émulateur pour un jeu donné.

![Émulateurs](docs/screenshots/fr-emulators.png)

![Détails du système et de l’émulateur](docs/screenshots/fr-emulator-info.png)

</details>

<details>
<summary>Lire l’historique</summary>

**Lire l’historique** — Les trois onglets du Tableau de bord présentent l’historique des jeux de la carte. Cliquez sur un jeu pour en voir les détails et le nombre minimal de lancements confirmés.

1. **Temps de jeu** Seuls les jeux dont RetroArch a enregistré la durée sont listés. Les pauses peuvent être incluses.
2. **Jeux récents** La liste récente de la console s’affiche d’abord. Les autres jeux sont regroupés par émulateur.
3. **Ajouts récents** Le tri suit la date de création des fichiers sur la carte, y compris les jeux restaurés ou recopiés.

> **À savoir** « Le plus lancé » indique le jeu que vous avez ouvert le plus souvent. « Évolution » affiche les lancements enregistrés sur la période choisie. Appuyez sur F5 pour actualiser.

![Lire l’historique](docs/screenshots/fr-dashboard.png)

</details>

<details>
<summary>Ajouter un jeu</summary>

**Ajouter un jeu** — Vérifiez l’espace libre à gauche. Même après validation du format, testez le jeu sur la console. Son fonctionnement dépend de l’émulateur et du BIOS.

1. **Choisir un système** Ouvrez Jeux → Ajouter un jeu et choisissez le système. Le champ Fichier du jeu indique les extensions acceptées.
2. **Jeu et jaquette** Cliquez sur « Choisir ». Le jeu est vérifié en arrière-plan pour ce système. Ajoutez si vous le souhaitez une image PNG, JPG, JPEG, WebP ou BMP.
3. **Vérifier le résultat** Si la copie est impossible, corrigez le problème puis cliquez sur Revérifier. En cas d’avertissement, ne cliquez sur Copier quand même que si le jeu convient au système.
4. **Copier** Après « Format vérifié », contrôlez le chemin près de la flèche et cliquez sur Copier sur la console. Attendez la fin du transfert avant de débrancher.

> **À savoir** Pour un jeu à plusieurs pistes, sélectionnez le .cue si le système l’accepte. Les fichiers .bin seront copiés aussi. Conservez-les aux chemins indiqués dans le .cue.

![Ajouter un jeu](docs/screenshots/fr-install.png)

![Vérifier le résultat](docs/screenshots/fr-check.png)

</details>

<details>
<summary>Copier sur le PC · Libérer de la place</summary>

**Copier sur le PC** — Créez une copie dans un dossier distinct sur le PC, en gardant le jeu sur la carte.

1. **Vérifier la destination** Ouvrez **Bibliothèque PC → Gérer les dossiers → Changer de dossier**. Choisissez un dossier sur le PC, en dehors de la carte, puis cliquez sur **Enregistrer les réglages**.
2. **Vérifier les sauvegardes** Dans Jeux, cliquez sur la jaquette et vérifiez les fichiers. Seules les sauvegardes listées seront copiées. Copiez les autres séparément.
3. **Copier** Cliquez sur Copier sur le PC. Après le transfert, vérifiez le titre et la date dans Bibliothèque PC.

> **À savoir** Changer de dossier ne déplace pas les copies existantes. Sélectionnez l’ancien dossier pour les retrouver.

**Libérer de la place** — Déplacez vers le PC un jeu auquel vous jouez peu pour en ajouter un autre.

1. **Choisir le jeu** Dans Jeux, triez par Taille décroissante et cliquez sur une jaquette. Vérifiez les sauvegardes listées et l’espace libre du PC.
2. **Confirmer le retrait** Cliquez sur Copier sur le PC et retirer de la console. Vérifiez les fichiers et le dossier des copies, puis cliquez de nouveau sur le même bouton.
3. **Vérifier l’espace** L’application compare les empreintes SHA-256 avant le retrait. Les fichiers partagés restent sur la carte. L’espace libre s’affiche à gauche.

> **À savoir** Si des fichiers associés restent indéterminés, le retrait est désactivé. Copier sur le PC permet toujours de conserver les fichiers listés.

![Copier sur le PC · Libérer de la place](docs/screenshots/fr-backup.png)

</details>

<details>
<summary>Restaurer un jeu · Restaurer les sauvegardes</summary>

**Restaurer un jeu** — Le jeu et les sauvegardes retrouvent leurs chemins d’origine sur la carte. La copie reste sur le PC.

1. **Choisir la copie** Connectez la carte et cherchez le titre dans Bibliothèque PC. Comparez les dates avant d’ouvrir la copie voulue.
2. **Contrôler les sauvegardes** Avant tout remplacement de sauvegarde, le jeu actuel est copié sur le PC. Les sauvegardes partagées de la carte restent intactes.
3. **Confirmer les fichiers** Cliquez sur Restaurer le jeu et les sauvegardes. Vérifiez les fichiers et le lecteur de destination. Confirmez avec le même bouton.

> **À savoir** Un autre fichier de jeu au même endroit bloque la restauration. Vérifiez le chemin indiqué et copiez séparément le jeu présent sur la carte.

**Restaurer les sauvegardes** — Revenez à un point antérieur sans retirer le jeu de la carte.

1. **Choisir la copie** Connectez la carte et attendez la fin de l’analyse. Dans Bibliothèque PC, choisissez une copie selon sa date.
2. **Vérifier les sauvegardes** Si la copie en contient, cliquez sur Restaurer les sauvegardes seules pour vérifier les fichiers et le lecteur de destination.
3. **Confirmer** Cliquez de nouveau sur Restaurer les sauvegardes seules. Le jeu actuel est copié sur le PC avant tout remplacement. Les sauvegardes partagées sont protégées.

> **À savoir** Le jeu doit être identique et au même chemin sur la carte. S’il a été retiré, choisissez Restaurer le jeu et les sauvegardes.

**Importer une sauvegarde** — Importez un seul fichier de sauvegarde conservé à part sur le PC.

1. **Choisir le jeu et le fichier** Dans Jeux, ouvrez le titre et cliquez sur Importer une sauvegarde. Choisissez un fichier compatible avec le jeu et son émulateur.
2. **Choisir l’emplacement** Sélectionnez une sauvegarde existante ou utilisez Associer par nom de fichier pour les fichiers RetroArch .sav, .srm ou .state. Vérifiez le chemin indiqué.
3. **Importer** Cliquez sur Importer une sauvegarde. Si une autre sauvegarde occupe cet emplacement, le jeu actuel sera copié sur le PC avant remplacement.

> **À savoir** Sur PSP et NDS, il faut un emplacement existant. Au besoin, sauvegardez d’abord sur la console et reconnectez-la. Les fichiers partagés sont exclus.

![Restaurer un jeu · Restaurer les sauvegardes](docs/screenshots/fr-restore.png)

</details>

<details>
<summary>Découvrir les outils · Favoris et notes</summary>

**Découvrir les outils** — Cliquez sur Outils à gauche. Une fois la carte analysée, gérez les jeux et les sauvegardes.

1. **Organiser** Regroupez des jeux dans Mes collections. Avec Chercher des jaquettes, complétez les images manquantes.
2. **Stockage et sauvegardes** Stockage permet de repérer les doublons et de copier une carte. Le suivi des sauvegardes donne accès aux versions antérieures.
3. **Connecter la console** Comparez les versions dans Console et firmware. Si SFTP est disponible sur la console, utilisez Transfert Wi-Fi pour échanger des fichiers.

> **À savoir** Si un outil est indisponible, vérifiez la connexion et le message au bas de l’écran.

**Favoris et notes** — Dans Jeux → Tous les jeux, filtrez par favoris, activité récente, jeux terminés ou collection.

1. **Prendre des notes** Ouvrez Notes de jeu depuis un titre. Indiquez un nom, une note, votre progression ou si vous avez terminé le jeu. Cliquez sur Enregistrer sur le PC.
2. **Gérer les étoiles** Les favoris incluent les étoiles de la console et du PC. Retirer une étoile PC dans Notes de jeu ne change pas les favoris de la console.
3. **Créer une collection** Ouvrez Outils → Mes collections → Nouvelle collection. Nommez la liste, cochez les jeux et cliquez sur Enregistrer sur le PC.
4. **Suivre son activité** Dans Tableau de bord → Évolution, choisissez la période pour voir les hausses du temps de jeu et des lancements depuis la première analyse sur ce PC.

> **À savoir** La date indique quand le PC a détecté le changement. Vous avez pu jouer plus tôt. Le nom affiché ne modifie pas le fichier.

![Outils](docs/screenshots/fr-tools.png)

![Mes collections](docs/screenshots/fr-collections.png)

![Notes de jeu](docs/screenshots/fr-notes.png)

</details>

<details>
<summary>Ajouter des jaquettes</summary>

**Ajouter des jaquettes** — Ouvrez Outils → Chercher des jaquettes ou la fiche d’un jeu. L’application cherche d’abord sur la carte des images de nom voisin.

1. **Aperçu** Cliquez sur le jeu pour voir la suggestion. Le bouton Choisir sur le PC permet d’utiliser votre propre image.
2. **Recherche en ligne** Choisissez un système, un type d’image et Chercher sur Libretro. Le catalogue provient de GitHub. Les images sont téléchargées à l’aperçu ou à l’enregistrement.
3. **Vérifier l’édition** En cas de choix multiple, utilisez le menu sous l’aperçu. Vérifiez région et édition, puis cochez les images voulues ou toutes les suggestions visibles.
4. **Enregistrer** Cliquez sur Enregistrer la sélection et vérifiez les fichiers. Les PNG sont ajoutés sans écraser les fichiers existants.

> **À savoir** Chaque image est limitée à 12 Mio et 32 mégapixels. Les jaquettes conservent leurs proportions dans un cadre de 540 × 400 pixels.

![Ajouter des jaquettes](docs/screenshots/fr-art.png)

</details>

<details>
<summary>Stockage et copie de carte</summary>

**Stockage et copie de carte** — Ouvrez Outils → Stockage pour libérer de la place, vérifier vos fichiers ou changer de carte SD.

1. **Libérer de la place** Sélectionnez des jeux, vérifiez le gain et cliquez sur Vérifier la sélection. Après confirmation, les copies PC sont vérifiées avant le retrait. Les favoris sont exclus et les fichiers partagés restent sur la carte.
2. **Vérifier la bibliothèque** Cliquez sur « Lancer la vérification » pour repérer les doublons, ZIP endommagés, liens de disque rompus et jaquettes absentes. Des jeux identiques peuvent avoir des sauvegardes distinctes.
3. **Copier la carte SD** Choisissez la racine vide de la nouvelle carte ou un dossier vide du PC. Contrôlez les deux chemins et cliquez sur Copier et vérifier.

> **À savoir** Les réglages et fichiers cachés sont inclus. La copie ne modifie ni la source ni les partitions et ne formate rien. Gardez l’original jusqu’au test de la nouvelle carte sur la console.

![Stockage et copie de carte](docs/screenshots/fr-storage.png)

</details>

<details>
<summary>Suivi des sauvegardes</summary>

**Suivi des sauvegardes** — Ouvrez Outils → Suivi des sauvegardes pour conserver les versions des sauvegardes associées aux jeux dans le dossier des copies du PC.

1. **Activer la copie automatique** Activez la copie des sauvegardes modifiées à la connexion de cette carte. Cliquez sur Copier maintenant pour les sauvegardes actuelles. Réglez chaque carte séparément.
2. **Restaurer une version** Cherchez le jeu ou le fichier et vérifiez la date et l’emplacement. Restaurer les sauvegardes seules nécessite le même fichier de jeu, vérifié par empreinte, et l’emplacement d’origine.
3. **Exporter sur le PC** Les sauvegardes partagées peuvent uniquement être exportées. Choisissez Exporter le fichier et utilisez un nouveau nom pour conserver les fichiers existants.

> **À savoir** Pour conserver le jeu lui-même, cliquez sur Copier sur le PC dans sa fiche. Si vous changez de dossier, sélectionnez l’ancien pour revoir son historique.

![Suivi des sauvegardes](docs/screenshots/fr-saves.png)

</details>

<details>
<summary>Vérifier le firmware</summary>

**Vérifier le firmware** — Ouvrez Outils → Console et firmware pour consulter la version officielle de la TG5040 et l’espace libre de la carte connectée.

1. **Confirmer le modèle** Sur la console, ouvrez Settings → Device information. Cochez la case uniquement si vous avez une TRIMUI SMART PRO (TG5040).
2. **Comparer les versions** Saisissez les trois nombres séparés par des points, par exemple 1.1.1, et cliquez sur Vérifier le firmware. Laissez vide pour voir la dernière version seule.
3. **Lire les notes** Consultez les modifications, puis vérifiez le modèle et les fichiers dans les téléchargements officiels. L’application n’installe aucun firmware.

> **À savoir** La carte seule ne révèle pas la version installée. Dès la version 1.1.0, vous pouvez actualiser la liste du seul système modifié.

![Vérifier le firmware](docs/screenshots/fr-device.png)

</details>

<details>
<summary>Transfert Wi-Fi</summary>

**Transfert Wi-Fi** — Cette fonction expérimentale exige le même réseau Wi-Fi, SFTP sur la console et une connexion par mot de passe. SSH seul ne suffit pas toujours.

1. **Préparer** Quittez le jeu et le mode stockage USB. Dans Outils → Transfert Wi-Fi, indiquez l’IPv4 privée et le port de la console. Cliquez sur Afficher la clé d’hôte.
2. **Vérifier la clé** Comparez l’empreinte SHA-256 aux réglages SSH de la console ou à celle fournie par un administrateur fiable. Connectez-vous uniquement si elle correspond. Sinon, déconnectez-vous.
3. **Copier un fichier** Ouvrez par double-clic le système sous Roms ou un dossier de sauvegardes. Copiez un fichier sur le PC ou la console. Aucun fichier existant ne sera écrasé.
4. **Synchroniser** Dans un dossier de sauvegardes, cliquez sur Synchroniser et choisissez le dossier du PC. Vérifiez la liste, puis copiez les fichiers manquants dans les deux sens. Les conflits et sous-dossiers sont ignorés.

> **À savoir** Vos identifiants ne sont jamais enregistrés. Utilisez l’USB pour les jeux en plusieurs fichiers, les copies complètes ou si /mnt/SDCARD est inaccessible.

![Transfert Wi-Fi](docs/screenshots/fr-wifi.png)

</details>

<details>
<summary>Mettre à jour l’application · Dépanner l’application</summary>

**Mettre à jour l’application** — Actualisez l’application Windows sans modifier le firmware de la console.

1. **Vérifier** À gauche, ouvrez Mises à jour → Rechercher une mise à jour. Vous pouvez y désactiver la recherche automatique au démarrage de l’EXE.
2. **Installer** Après les transferts, cliquez sur Mettre à jour et redémarrer. L’application vérifie l’empreinte SHA-256 du nouveau fichier et redémarre en conservant vos réglages et copies.
3. **En cas d’échec** Vérifiez Internet et l’espace disponible. Télécharger manuellement permet d’obtenir le dernier EXE sur GitHub. Lancez-le dans un dossier accessible en écriture.

> **À savoir** Avec les sources, seule la recherche manuelle est disponible. Récupérez le code à jour sur GitHub.

**Dépanner l’application** — Repérez le problème rencontré dans l’application.

1. **Carte non détectée** Vérifiez sa présence dans l’Explorateur Windows. Cliquez sur Choisir le lecteur et sélectionnez la racine contenant Roms, Emus et au moins l’un des dossiers RetroArch ou Imgs.
2. **Jeu absent** Dans Jeux, videz la recherche, sélectionnez Tous les systèmes et appuyez sur F5. Dans Émulateurs, vérifiez les dossiers et formats via ⓘ.
3. **Échec du transfert** Vérifiez l’espace libre et les droits d’écriture sur la destination. Stockez vos copies sur un lecteur distinct de la carte. Appuyez sur F5 si des fichiers ont changé.

> **À savoir** Après une interruption, conservez tout dossier temporaire indiqué dans le message d’erreur. Vérifiez la copie PC et les fichiers de la carte avant de réessayer.

![Mettre à jour l’application · Dépanner l’application](docs/screenshots/fr-update.png)

</details>

[↑ Haut de page](#trimui-smart-pro-manager)

---

<a name="guide-de"></a>

## Deutsch

Prüfe den freien Platz, verschiebe Spiele auf den PC und hole sie mit ihren Spielständen zurück.

**[Herunterladen TRIMUI-Manager.exe · Windows x64](https://github.com/poplar0713/trimui-smart-pro-manager/releases/latest/download/TRIMUI-Manager.exe)**

Starte die Datei per Doppelklick. Du brauchst weder die App noch Python zu installieren.

> **Für bisherige Windows-Nutzer** · Klicke in der korrigierten Version v1.7.3 auf „Nach Updates suchen“. Eine vor der Umbenennung des Repositorys heruntergeladene EXE kann keine Updates suchen. Warte, bis alle Übertragungen abgeschlossen sind, schließe die App und ersetze die alte EXE einmalig durch die Datei aus dem Link oben.

<a name="macos-de"></a>

**[⬇ DMG für macOS herunterladen · Apple Silicon · v1.7.4](https://github.com/poplar0713/trimui-smart-pro-manager/releases/download/v1.7.4/TRIMUI-Manager-macOS-arm64.dmg)**

Läuft auf Mac-Computern mit Apple Chip (M1 oder neuer) und macOS 26 oder neuer. Mac-Computer mit Intel-Prozessor werden nicht unterstützt.

<details>
<summary>Erster Start auf dem Mac · Berechtigungen · Updates</summary>

Die Mac-Version ist nicht von Apple beglaubigt. Beim ersten Start musst du das Öffnen deshalb selbst erlauben.

1. Öffne das DMG und ziehe **TRIMUI Manager** in den Ordner **Programme**. Öffne die App aus dem Ordner „Programme“, nicht direkt aus dem DMG.
2. Wenn eine Warnung meldet, dass die App nicht geöffnet werden kann, klicke auf **Fertig**.
3. Öffne direkt danach **Systemeinstellungen → Datenschutz & Sicherheit**, scrolle zu **Sicherheit** und klicke auf **Dennoch öffnen**. Gib dein Passwort ein und klicke erneut auf **Dennoch öffnen**. Danach öffnet sich die App direkt.
4. Meldet macOS nur, dass die App beschädigt ist, und **Dennoch öffnen** erscheint nicht, prüfe, ob du die Datei aus den Releases dieses Repositorys geladen hast. Führe dann den folgenden Befehl im Terminal aus und öffne die App erneut.

```
xattr -dr com.apple.quarantine "/Applications/TRIMUI Manager.app"
```

**Berechtigungen**  Wenn die App die SD-Karte zum ersten Mal liest, fragt macOS nach dem Zugriff auf Dateien auf einem Wechselmedium. Klicke auf **Erlauben**. Erlaube auch den Zugriff auf das lokale Netzwerk, wenn du den Handheld für die WLAN-Übertragung suchst. Falls du abgelehnt hast, aktiviere TRIMUI Manager unter **Dateien und Ordner** und **Lokales Netzwerk** in **Systemeinstellungen → Datenschutz & Sicherheit**.

**SD-Karte**  Die App findet die Karte, sobald du sie anschließt. Falls nicht, klicke auf **Laufwerk wählen** und wähle den obersten Ordner der Karte in der Finder-Seitenleiste. Wirf die Karte im Finder aus (⏏), bevor du sie trennst.

**Versteckte Dateien**  Wenn du Dateien mit dem Finder auf die Karte kopierst, können versteckte Dateien entstehen, deren Namen mit `._` beginnen. Mit der App übertragene Dateien erzeugen keine. Wenn solche Einträge auf dem Handheld erscheinen, führe im Terminal `dot_clean -m /Volumes/KARTENNAME` aus.

**Updates**  Die Mac-App sucht beim Start nach neuen Versionen, installiert sie aber nicht selbst. Wenn eine neue Version erscheint, lade das DMG über den Link oben und ersetze die App im Ordner „Programme“. Deine Einstellungen und Sicherungen (standardmäßig in `TRIMUI Backups` in deinem Benutzerordner) bleiben erhalten. Beim ersten Öffnen der neuen Version sind die Schritte 2 und 3 eventuell noch einmal nötig.

</details>

**v1.7.4** · Nach der Installation oder Wiederherstellung prüft die App, ob das Spiel auf dem Handheld aufgelistet ist. Wähle unter „Liste reparieren“ die fehlenden Spiele aus. Die App sichert die ursprüngliche Liste auf dem PC, prüft die Sicherung und fügt dann nur die ausgewählten Spiele hinzu.

<details>
<summary>PC-Bibliothek · Abgleichen · BIOS · WLAN-Transfer</summary>

Ordne deine Spiele auf dem PC, auch wenn die Konsole nicht angeschlossen ist. Verbinde sie, um nur die ausgewählten Spiele zu übertragen.

**PC-Bibliothek**  Oben siehst du den aktuellen Sicherungspfad. Mit „Ordner öffnen“ öffnest du ihn im Explorer. Unter „Ordner verwalten“ richtest du die Bibliothek ein.

- **Sicherungsordner**  Mit „Ordner wechseln“ wählst du das Ziel. Mit „Standardordner“ kehrst du zum ursprünglichen Pfad zurück. Vorhandene Sicherungen bleiben an ihrem bisherigen Speicherort.
- **Spieldateien auf dem PC**  Wähle eine Plattform oder nutze die automatische Erkennung. Klicke auf „Dateien hinzufügen“ oder „Ordner hinzufügen“ oder ziehe die Einträge in die Liste. „Nur aus Liste entfernen“ lässt die Originale unberührt.

Lege Spiele und Sicherungen in getrennten Ordnern ab, die nicht ineinander liegen. Klicke auf „Einstellungen speichern“. Öffne ein Spiel, um Cover und Notizen zu bearbeiten. Beim Hinzufügen wird nur der Pfad zum Original gespeichert. Wenn ältere Sicherungen fehlen, wähle wieder den bisherigen Ordner und klicke auf **Einstellungen speichern**.

![Ordner verwalten](docs/screenshots/de-folders.png)

**Abgleichen**

1. Schließe die Karte an und öffne **Abgleichen** in der Seitenleiste. Markiere einzelne Spiele oder klicke auf **Mit PC synchronisieren**. Damit ergänzt du deine Auswahl um die sichtbaren Spiele mit dem Status „Nur auf PC“ oder „Nur auf Gerät“. Die Übertragung startet noch nicht.
2. `SD → PC` sichert das Spiel und die erkannten Spielstände auf dem PC. `PC → SD` installiert ein Spiel oder stellt eine Sicherung wieder her. Beim Abgleich werden keine Spiele gelöscht.
3. Bei **Spielstände weichen ab** klickst du auf die Zeile und wählst die Richtung selbst. Vor dem Ersetzen eines Spielstands auf der Karte sichert die App das Spiel und die aktuellen Spielstände auf dem PC.
4. Auch ausgeblendete Spiele bleiben ausgewählt. Prüfe den freien Platz auf PC und Karte. Wähle **Änderungen prüfen**, kontrolliere die gesamte Liste und starte die Übertragung mit **Auswahl ausführen**.

![Abgleichen](docs/screenshots/de-sync.png)

**Spiele hinzufügen**  Ziehe Dateien oder Ordner auf „Spiele“ oder wähle „… → Spiele hinzufügen“. Lege die Plattform bei unklaren Treffern selbst fest und prüfe das Ergebnis und den gesamten Platzbedarf. Spiele, die keine weitere Prüfung benötigen, sind bereits markiert. Entferne das Häkchen bei Spielen, die du überspringen möchtest.

**Backups prüfen**  Über „PC-Bibliothek → … → Backups prüfen“ kannst du SHA-256-Prüfsummen auch ohne Karte vergleichen. Prüfe, ob Dateien fehlen oder beschädigt sind und wann die letzte Prüfung stattfand.

**Spiele vorschlagen**

Wähle unter **Platz schaffen** die Option **Spiele vorschlagen**. Bei Bedarf kannst du **Durchgespielte zuerst** aktivieren. Favoriten und in den letzten 30 Tagen gespielte Titel bleiben außen vor. Mit **+ Datum unbekannt** werden auch Spiele ohne erfasstes Spieldatum berücksichtigt. Du hast sie vielleicht schon gespielt. Prüfe die Liste vor dem Sichern und Entfernen.

**Werkzeuge → Spielerkennung und BIOS**  Mit „Spieldatei wählen“ kannst du Titel und ID einer PSP-Datei (ISO oder CSO) ohne Katalog anzeigen. Zum Abgleich der Prüfsummen wählst du ein System und dann „Katalog laden“ für den Libretro-Katalog oder „DAT importieren“ für eine DAT- oder XML-Datei. Klicke bei PSP-Dateien im ISO- oder CSO-Format auf „Prüfsumme ermitteln“. Andere Spiele werden automatisch geprüft, wenn ein Katalog vorliegt. Ein fehlender Treffer bedeutet nicht, dass die Datei beschädigt ist. Der Reiter BIOS zeigt benötigte Dateien und Pfade. Bei der Coversuche kannst du alle Plattformen gemeinsam durchsuchen. Sieh dir unsichere Treffer vor der Auswahl in der Vorschau an.

PPSSPP · PSP-Spiele benötigen kein separates BIOS. Die BIOS-Prüfung liest nur Dateien unterstützter Kerne auf der angeschlossenen Karte. Prüfe am Gerät, ob das Spiel startet.

![Werkzeuge → Spielerkennung und BIOS](docs/screenshots/de-bios.png)

**Werkzeuge → Spielelisten**  Wähle ein System und bearbeite die Namen oder importiere sie aus `gamelist.xml`. Nur vorhandene Einträge im originalen `cache7` ändern sich. Der Cache wird auf dem PC gesichert. Das Aktualisieren der Liste auf der Konsole kann die Namen zurücksetzen. Exportiere den Spielverlauf als CSV oder HTML und teile Sammlungen per JSON.

![Werkzeuge → Spielelisten](docs/screenshots/de-lists.png)

**Spieleliste auf dem Handheld reparieren**  Nach dem Kopieren prüft die App, ob die Spiele in der Liste stehen. Öffne „Werkzeuge → Spielelisten → Liste reparieren“, wähle das System und markiere die fehlenden Spiele. Klicke auf „Ausgewählte Spiele hinzufügen“ und dann auf „Zur Liste hinzufügen“. Die App sichert die ursprüngliche Liste vorab auf dem PC. Falls die Reparatur nicht verfügbar ist, wähle auf dem Handheld Game → MENU → Refresh Roms.

![Spieleliste auf dem Handheld reparieren](docs/screenshots/de-repair.png)

**[WLAN-Transfer · mDNS](docs/screenshots/de-wifi.png)**  „Konsolen suchen“ zeigt Geräte an, die sich im selben WLAN per mDNS melden. Fehlt deine Konsole, gib ihre IP-Adresse ein. Speichere Adresse und Fingerabdruck, damit die App beim nächsten Öffnen dieses Fensters die Verbindung erneut aufbaut. Prüfe jedes Mal den Fingerabdruck und melde dich an. Öffne nach der SFTP-Anmeldung „Gerätestatus“. Die Werte werden alle 3 Sekunden aktualisiert. Ein Strich (—) steht für einen fehlenden Messwert.

Mit `A− / A+` passt du die Textgröße in der Anleitung und den Werkzeugen an. Die App speichert deine Wahl für beide Ansichten.

</details>

Das Menü unten links ändert die Sprache der App und beider Anleitungen. Die Gerätesprache bleibt unverändert. Speichere und beende das Spiel. Öffne App → USB Storage und verbinde das Gerät per USB-Datenkabel. Für einen Kartenleser schalte das Gerät vor der Entnahme ganz aus.

Die Bilder zeigen eine Beispielbibliothek.

![Spiele](docs/screenshots/de-library.png)

<details>
<summary>Karte verbinden</summary>

**Karte verbinden** — Die App sucht beim Start nach einer mit dem PC verbundenen Smart-Pro-microSD-Karte.

1. **Gerät anschließen** Speichere und beende das Spiel. Öffne App → USB Storage und verbinde das Gerät per USB-Datenkabel. Für einen Kartenleser schalte das Gerät vor der Entnahme ganz aus.
2. **Karte wählen** Bei mehreren Karten oder fehlender Erkennung klicke links auf Laufwerk wählen. Wähle das Stammverzeichnis mit Roms und Emus.
3. **Speicher prüfen** Prüfe links den Status „Verbunden“, den Laufwerksbuchstaben und den freien und gesamten Speicherplatz. Öffne nach der Erfassung Spiele.
4. **Sicher trennen** Warte auf alle Übertragungen. Wirf das Laufwerk in Windows aus und trenne Kabel oder Karte erst nach der Freigabe.

> **Hinweis** Im Stammverzeichnis müssen Roms und Emus sowie mindestens einer der Ordner RetroArch oder Imgs liegen.

</details>

<details>
<summary>Die App im Überblick</summary>

**Die App im Überblick** — Anleitung · Gerät / PC-App

1. **Sprache wählen** Das Menü unten links ändert die Sprache der App und beider Anleitungen. Die Gerätesprache bleibt unverändert.
2. **Spiele verwalten** Klicke unter Spiele auf ein Cover, um die zu sichernden Dateien zu sehen. Öffne zum Wiederherstellen PC-Bibliothek.
3. **Hilfe finden** F1 öffnet in Spiele, Emulatoren, Übersicht oder PC-Bibliothek die passende Anleitung. Strg+F durchsucht den aktuellen Reiter.

> **Hinweis** Zu wenig Platz? Lies „Platz schaffen“. Tasten und Geräteeinstellungen findest du im Reiter Gerät.

Wähle **Vergrößern**, um den ganzen Screenshot der App oder die Abbildung zur Konsole zu sehen. Der mintgrüne Rahmen markiert das Bedienelement. Mit **Strg+1** siehst du die Originalgröße, mit **Strg+0** passt du das Bild ans Fenster an und mit **Esc** kehrst du zurück.

![Gerät](docs/screenshots/de-guide.png)

![Anleitung zum Freigeben von Speicherplatz nach dem Sichern und Schaltfläche zum Öffnen der Spieleliste](docs/screenshots/de-app-guide.png)

</details>

<details>
<summary>Spiel finden · Nach Emulator suchen</summary>

**Spiel finden** — Unter Spiele kannst du einen Titel suchen oder die größten Spiele ermitteln.

1. **Suchen** Drücke Strg+F und gib einen Teil des Titels oder Dateinamens ein. Oben steht die Trefferzahl.
2. **Filtern und sortieren** Wähle unter Alle Systeme ein System aus. Wechsle von Nach Name zu Größte zuerst, um große Spiele zu finden.
3. **Dateien prüfen** Klicke auf ein Cover für System, Größe, Spielstände und Dateiliste. Fahre mit der Maus über einen Namen, um den Pfad zu sehen.

> **Hinweis** Keine Treffer? Mit Filter zurücksetzen leerst du die Suche und siehst wieder alle Systeme.

**Nach Emulator suchen** — Unter Emulatoren siehst du unterstützte Systeme und ihre Spiele.

1. **Emulator suchen** Wähle Nach Emulator und suche nach dem Namen. Klicke auf eine Kachel, um die standardmäßig zugeordneten Spiele zu sehen.
2. **Systeme trennen** Klicke oben links auf den Zurück-Pfeil und wähle Nach System. So trennst du auch Systeme mit demselben Emulator.
3. **Details öffnen** Über ⓘ auf der Kachel findest du eine Systembeschreibung, den Spieleordner und die erkannten Startoptionen und Formate.

> **Hinweis** Die Gruppen folgen den Standardwerten der Karte. Für einzelne Spiele kann am Gerät ein anderer Emulator gewählt sein.

![Emulatoren](docs/screenshots/de-emulators.png)

![Details zu System und Emulator](docs/screenshots/de-emulator-info.png)

</details>

<details>
<summary>Spielverlauf lesen</summary>

**Spielverlauf lesen** — Die drei Tabs der Übersicht zeigen den Verlauf der Spiele auf der Karte. Klicke auf ein Spiel, um Details und die Mindestzahl der bestätigten Starts zu sehen.

1. **Spielzeit** Hier erscheinen Spiele mit erfasster RetroArch-Zeit. Pausen können enthalten sein.
2. **Letzte Spiele** Zuerst erscheint der Geräteverlauf. Die übrigen Spiele sind nach Emulator gruppiert.
3. **Neuzugänge** Maßgeblich ist das Erstellungsdatum auf der Karte. Auch erneut kopierte oder wiederhergestellte Spiele können erscheinen.

> **Hinweis** Unter „Häufigste Starts“ siehst du, welches Spiel du am häufigsten gestartet hast. „Verlauf“ zeigt die Zunahme der Starts im gewählten Zeitraum. Mit F5 aktualisierst du die Anzeige.

![Spielverlauf lesen](docs/screenshots/de-dashboard.png)

</details>

<details>
<summary>Spiel hinzufügen</summary>

**Spiel hinzufügen** — Prüfe links den freien Platz. Teste das Spiel auch nach erfolgreicher Prüfung am Gerät. Es hängt von Emulator und BIOS ab, ob es läuft.

1. **System wählen** Öffne Spiele → Spiel hinzufügen und wähle das System. Im Feld Spieldatei stehen die unterstützten Endungen.
2. **Spiel und Cover** Klicke auf Datei wählen. Die App prüft im Hintergrund, ob das Spiel zum System passt. Ergänze bei Bedarf ein Cover als PNG, JPG, JPEG, WebP oder BMP.
3. **Ergebnis prüfen** Bei „Kopieren nicht möglich“ behebe das Problem und wähle Erneut prüfen. Bei einer Warnung nutze Trotzdem kopieren nur, wenn die Datei sicher zum System passt.
4. **Kopieren** Prüfe nach „Formatprüfung bestanden“ den Pfad am Pfeil. Wähle „Auf Gerät kopieren“ und lasse das Gerät bis zum Abschluss angeschlossen.

> **Hinweis** Wähle bei mehreren Spuren die .cue-Datei, sofern unterstützt. Die App kopiert die verknüpften .bin-Dateien mit. Belasse sie an den in der .cue-Datei genannten Pfaden.

![Spiel hinzufügen](docs/screenshots/de-install.png)

![Ergebnis prüfen](docs/screenshots/de-check.png)

</details>

<details>
<summary>Auf PC sichern · Platz schaffen</summary>

**Auf PC sichern** — Jede Sicherung erhält einen eigenen PC-Ordner. Das Spiel bleibt auf der Karte.

1. **Ziel prüfen** Öffne „PC-Bibliothek → Ordner verwalten → Ordner wechseln“. Wähle einen Ordner auf dem PC außerhalb der SD-Karte und klicke auf „Einstellungen speichern“.
2. **Spielstände prüfen** Klicke unter Spiele auf das Cover und prüfe die Liste. Nur aufgeführte Spielstände werden kopiert. Sichere andere separat.
3. **Kopie anlegen** Wähle „Auf PC sichern“. Prüfe anschließend unter PC-Bibliothek Titel und Datum.

> **Hinweis** Ein Ordnerwechsel verschiebt keine Sicherungen. Wähle den bisherigen Ordner, um sie wieder anzuzeigen.

**Platz schaffen** — Verschiebe ein selten gespieltes Spiel auf den PC, um Platz für ein neues zu schaffen.

1. **Spiel wählen** Sortiere unter Spiele nach Größte zuerst und klicke auf ein Cover. Prüfe die aufgeführten Spielstände und den freien Platz auf dem PC.
2. **Entfernen bestätigen** Klicke auf Sichern und vom Gerät entfernen. Prüfe Dateien und Zielordner und bestätige mit derselben Schaltfläche.
3. **Platz prüfen** Die App vergleicht vor dem Entfernen die SHA-256-Prüfsummen. Gemeinsame Dateien bleiben auf der Karte. Links siehst du den freien Platz.

> **Hinweis** Sind zugehörige Dateien unklar, ist das Entfernen gesperrt. Mit „Auf PC sichern“ kannst du die aufgelisteten Dateien dennoch kopieren.

![Auf PC sichern · Platz schaffen](docs/screenshots/de-backup.png)

</details>

<details>
<summary>Spiel wiederherstellen · Spielstände wiederherstellen</summary>

**Spiel wiederherstellen** — Spiel und Spielstände kehren an ihre ursprünglichen Orte auf der Karte zurück. Die Kopie bleibt auf dem PC.

1. **Sicherung wählen** Verbinde die Karte und suche den Titel unter PC-Bibliothek. Vergleiche die Daten und öffne die gewünschte Kopie.
2. **Spielstände prüfen** Vor dem Ersetzen eines Spielstands sichert die App das aktuelle Spiel auf dem PC. Gemeinsame Spielstände auf der Karte bleiben erhalten.
3. **Dateien bestätigen** Wähle Spiel und Spielstände wiederherstellen. Prüfe Dateien und Ziellaufwerk und bestätige mit derselben Schaltfläche.

> **Hinweis** Bei abweichender Spieldatei am selben Pfad stoppt die Wiederherstellung. Prüfe den angezeigten Pfad und sichere das Spiel auf der Karte separat.

**Spielstände wiederherstellen** — Kehre zu einem früheren Spielstand zurück. Das Spiel bleibt auf der Karte.

1. **Sicherung wählen** Verbinde die Karte und warte auf die Erfassung. Wähle unter PC-Bibliothek eine Kopie anhand des Datums.
2. **Spielstände prüfen** Sind Spielstände enthalten, wähle Nur Spielstände wiederherstellen. Prüfe Dateien und Ziellaufwerk.
3. **Bestätigen** Wähle erneut „Nur Spielstände wiederherstellen“. Vor dem Ersetzen sichert die App das aktuelle Spiel auf dem PC. Gemeinsame Spielstände sind geschützt.

> **Hinweis** Die identische Spieldatei muss am ursprünglichen Pfad liegen. Fehlt sie, wähle Spiel und Spielstände wiederherstellen.

**Spielstand importieren** — Importiere eine einzelne, separat auf dem PC gespeicherte Spielstanddatei.

1. **Spiel und Datei wählen** Öffne unter Spiele den Titel und wähle Spielstand importieren. Die Datei muss zum Spiel und zum Emulator passen.
2. **Ziel wählen** Wähle einen vorhandenen Spielstand oder für RetroArch-Dateien wie .sav, .srm und .state die Option Nach Dateinamen zuordnen. Prüfe den Pfad am Pfeil.
3. **Importieren** Wähle Spielstand importieren. Vor dem Ersetzen eines abweichenden Spielstands sichert die App das aktuelle Spiel auf dem PC.

> **Hinweis** Für PSP und NDS muss ein Speicherplatz vorhanden sein. Speichere ggf. zuerst am Gerät und verbinde es erneut. Gemeinsame Dateien sind nicht auswählbar.

![Spiel wiederherstellen · Spielstände wiederherstellen](docs/screenshots/de-restore.png)

</details>

<details>
<summary>Werkzeuge im Überblick · Favoriten und Notizen</summary>

**Werkzeuge im Überblick** — Öffne links Werkzeuge. Nach der Kartenerfassung kannst du Spiele und Spielstände verwalten.

1. **Spiele ordnen** Fasse Spiele in Meine Sammlungen zusammen. Ergänze fehlende Bilder über Cover suchen.
2. **Speicher und Spielstände** Finde unter Speicher Duplikate oder kopiere die Karte. Im Spielstandverlauf findest du frühere Versionen.
3. **Gerät verbinden** Vergleiche Versionen unter Gerät und Firmware. Unterstützt dein Gerät SFTP, tausche Dateien über WLAN-Transfer aus.

> **Hinweis** Ist ein Werkzeug nicht verfügbar, prüfe die Verbindung und die Meldung unten auf dem Bildschirm.

**Favoriten und Notizen** — Unter Spiele → Alle Spiele kannst du nach Favoriten, letzter Aktivität, abgeschlossenen Spielen oder Sammlung filtern.

1. **Notizen führen** Wähle das Spiel und öffne Spielnotizen. Gib Anzeigename, Bewertung, Abschluss oder Fortschritt an und wähle Auf PC speichern.
2. **Sterne prüfen** Favoriten umfasst Sterne von Gerät und PC. Entfernst du in Spielnotizen einen PC-Stern, bleiben die Gerätefavoriten erhalten.
3. **Sammlung erstellen** Öffne Werkzeuge → Meine Sammlungen → Neue Sammlung. Gib einen Namen ein, markiere Spiele und wähle Auf PC speichern.
4. **Aktivität verfolgen** Wähle unter Übersicht → Verlauf einen Zeitraum für die Zuwächse bei Spielzeit und Starts seit der ersten Erfassung auf diesem PC.

> **Hinweis** Das Datum gibt an, wann der PC die Änderung erkannt hat. Gespielt hast du eventuell früher. Der Anzeigename ändert den Dateinamen nicht.

![Werkzeuge](docs/screenshots/de-tools.png)

![Meine Sammlungen](docs/screenshots/de-collections.png)

![Spielnotizen](docs/screenshots/de-notes.png)

</details>

<details>
<summary>Fehlende Cover ergänzen</summary>

**Fehlende Cover ergänzen** — Öffne Werkzeuge → Cover suchen oder die Spieldetails. Die App sucht zuerst auf der Karte nach ähnlichen Dateinamen.

1. **Vorschau** Klicke auf ein Spiel, um den Vorschlag zu sehen. Mit Vom PC wählen nutzt du ein eigenes Bild.
2. **Online suchen** Wähle System, Bildtyp und Libretro durchsuchen. Der Katalog kommt von GitHub. Bilder lädt die App beim Anzeigen oder Speichern.
3. **Ausgabe prüfen** Nutze bei mehreren Vorschlägen das Menü unter der Vorschau. Prüfe Region und Ausgabe und markiere einzelne Cover oder alle sichtbaren Treffer.
4. **Speichern** Klicke auf Auswahl speichern und prüfe die Dateien. Neue PNG-Bilder werden hinzugefügt, vorhandene Dateien bleiben erhalten.

> **Hinweis** Pro Bild gelten 12 MiB und 32 Megapixel als Obergrenze. Cover behalten ihr Seitenverhältnis und passen in 540 × 400 Pixel.

![Fehlende Cover ergänzen](docs/screenshots/de-art.png)

</details>

<details>
<summary>Speicher und Kartenkopie</summary>

**Speicher und Kartenkopie** — Öffne Werkzeuge → Speicher, um Platz zu schaffen, Dateien zu prüfen oder auf eine größere SD-Karte umzuziehen.

1. **Platz schaffen** Markiere Spiele, prüfe den Platzgewinn und wähle Auswahl prüfen. Nach Bestätigung werden die PC-Sicherungen vor dem Entfernen geprüft. Favoriten sind ausgenommen, gemeinsame Dateien bleiben erhalten.
2. **Bibliothek prüfen** Mit „Prüfung starten“ findest du Duplikate, beschädigte ZIP-Dateien, defekte Disc-Verweise und fehlende Cover. Identische Spiele können unterschiedliche Spielstände haben.
3. **SD-Karte kopieren** Wähle das leere Stammverzeichnis der neuen Karte oder einen leeren PC-Ordner. Prüfe Quelle und Ziel und klicke auf Kopieren und prüfen.

> **Hinweis** Auch versteckte Dateien und Einstellungen werden kopiert. Ohne Formatierung bleiben Quelle und Partitionen unverändert. Behalte das Original bis zum Test der neuen Karte am Gerät.

![Speicher und Kartenkopie](docs/screenshots/de-storage.png)

</details>

<details>
<summary>Spielstandverlauf</summary>

**Spielstandverlauf** — Unter Werkzeuge → Spielstandverlauf sicherst du Versionen verknüpfter Spielstände im Sicherungsordner auf dem PC.

1. **Automatisch sichern** Aktiviere das Sichern geänderter Spielstände beim Verbinden für jede Karte separat. Mit Jetzt sichern erfasst du die aktuellen Spielstände.
2. **Version wiederherstellen** Suche nach Spiel oder Datei und prüfe Datum und Platz. „Nur Spielstände wiederherstellen“ erfordert dieselbe Prüfsumme der installierten Spieldatei und den ursprünglichen Speicherplatz.
3. **Auf PC exportieren** Gemeinsame Spielstände lassen sich nur über Datei exportieren ausgeben. Wähle einen neuen Namen, um vorhandene Dateien zu behalten.

> **Hinweis** Wähle in den Details „Auf PC sichern“, um auch das Spiel selbst zu sichern. Wähle nach einem Ordnerwechsel den vorigen Ordner für dessen Verlauf.

![Spielstandverlauf](docs/screenshots/de-saves.png)

</details>

<details>
<summary>Firmware prüfen</summary>

**Firmware prüfen** — Unter Werkzeuge → Gerät und Firmware siehst du die offizielle Version für den TG5040 und den freien Speicher der verbundenen Karte.

1. **Modell bestätigen** Öffne am Gerät Settings → Device information. Setze den Haken nur bei einem TRIMUI SMART PRO (TG5040).
2. **Version vergleichen** Gib drei durch Punkte getrennte Zahlen wie 1.1.1 ein und wähle Firmware prüfen. Lass das Feld leer, um nur die neueste Version zu sehen.
3. **Hinweise lesen** Lies die Änderungen und prüfe Modell und Dateien auf der offiziellen Downloadseite. Die App installiert keine Firmware.

> **Hinweis** Die Karte allein verrät die installierte Version nicht. Ab Version 1.1.0 kannst du nur das betroffene System aktualisieren.

![Firmware prüfen](docs/screenshots/de-device.png)

</details>

<details>
<summary>WLAN-Transfer</summary>

**WLAN-Transfer** — Für diese experimentelle Funktion brauchst du dasselbe WLAN sowie SFTP und Passwortanmeldung auf dem Gerät. SSH allein reicht nicht immer aus.

1. **Vorbereiten** Beende Spiel und USB-Speichermodus. Gib unter Werkzeuge → WLAN-Transfer die private IPv4-Adresse und den Port des Geräts ein. Wähle Hostschlüssel anzeigen.
2. **Schlüssel prüfen** Vergleiche den SHA-256-Fingerabdruck mit den SSH-Einstellungen des Geräts oder der Angabe einer vertrauenswürdigen Fachperson. Melde dich nur bei Übereinstimmung an. Trenne sonst die Verbindung.
3. **Datei kopieren** Öffne per Doppelklick ein System unter Roms oder einen Spielstandordner. Kopiere eine Datei auf den PC oder das Gerät. Vorhandene Dateien bleiben erhalten.
4. **Spielstände abgleichen** Wähle im Spielstandordner Spielstände abgleichen und einen PC-Ordner. Prüfe die Liste und kopiere fehlende Dateien in beide Richtungen. Konflikte und Unterordner werden ausgelassen.

> **Hinweis** Anmeldedaten werden nie gespeichert. Nutze USB für mehrteilige Spiele, vollständige Sicherungen oder wenn /mnt/SDCARD nicht erreichbar ist.

![WLAN-Transfer](docs/screenshots/de-wifi.png)

</details>

<details>
<summary>App aktualisieren · App-Probleme lösen</summary>

**App aktualisieren** — Aktualisiere die Windows-App. Die Firmware des Geräts bleibt unverändert.

1. **Prüfen** Öffne links Updates → Nach Updates suchen. Dort kannst du die automatische Prüfung beim Start der Windows-EXE abschalten.
2. **Installieren** Wähle nach allen Übertragungen Aktualisieren und neu starten. Die App prüft die SHA-256-Prüfsumme und startet neu. Einstellungen und Sicherungen bleiben erhalten.
3. **Bei Problemen** Prüfe Internet und freien Speicher. Über Manuell herunterladen erhältst du die neueste EXE von GitHub. Starte sie in einem Ordner mit Schreibrechten.

> **Hinweis** Beim Start aus dem Quellcode ist nur die manuelle Prüfung möglich. Lade den aktuellen Code von GitHub.

**App-Probleme lösen** — Suche das passende Problem in der App.

1. **Karte nicht erkannt** Prüfe das Laufwerk im Windows-Explorer. Wähle über „Laufwerk wählen“ das Stammverzeichnis mit Roms, Emus und mindestens einem der Ordner RetroArch oder Imgs.
2. **Spiel fehlt** Leere unter Spiele die Suche, wähle Alle Systeme und drücke F5. Prüfe über ⓘ unter Emulatoren Ordner und Formate.
3. **Übertragung fehlgeschlagen** Prüfe freien Speicher und Schreibrechte am Ziel. Sichere Dateien auf einem anderen Laufwerk als der Karte. Drücke bei geänderten Dateien F5.

> **Hinweis** Behalte nach einem Abbruch den in der Fehlermeldung genannten temporären Ordner. Prüfe vor dem nächsten Versuch PC-Sicherung und Kartendateien.

![App aktualisieren · App-Probleme lösen](docs/screenshots/de-update.png)

</details>

[↑ Nach oben](#trimui-smart-pro-manager)

---

<a name="guide-cs"></a>

## Čeština

Zkontrolujte volné místo na konzoli. Hry můžete přesunout na PC a později je vrátit i s uloženými pozicemi.

**[Stáhnout TRIMUI-Manager.exe · Windows x64](https://github.com/poplar0713/trimui-smart-pro-manager/releases/latest/download/TRIMUI-Manager.exe)**

Dvojím kliknutím na soubor aplikaci spustíte. Aplikaci ani Python nemusíte instalovat.

> **Pro stávající uživatele Windows** · V opravené verzi v1.7.3 klikněte na **Vyhledat aktualizace**. Soubor EXE stažený před přejmenováním repozitáře nedokáže vyhledat aktualizace. Počkejte na dokončení přenosů, zavřete aplikaci a jednou nahraďte původní soubor EXE souborem z odkazu výše.

<a name="macos-cs"></a>

**[⬇ Stáhnout DMG pro macOS · Apple Silicon · v1.7.4](https://github.com/poplar0713/trimui-smart-pro-manager/releases/download/v1.7.4/TRIMUI-Manager-macOS-arm64.dmg)**

Funguje na Macích s čipem Apple (M1 nebo novějším) a systémem macOS 26 nebo novějším. Macy s procesorem Intel nejsou podporovány.

<details>
<summary>První spuštění na Macu · Oprávnění · Aktualizace</summary>

Verze pro Mac není ověřená (notarizovaná) společností Apple, proto ji musíte při prvním spuštění povolit.

1. Otevřete DMG a přetáhněte **TRIMUI Manager** do složky **Aplikace**. Aplikaci otevírejte ze složky Aplikace, ne přímo z DMG.
2. Pokud se zobrazí upozornění, že aplikaci nelze otevřít, klikněte na **Hotovo** (Done).
3. Hned potom otevřete **Nastavení systému → Soukromí a zabezpečení** (Privacy & Security), přejděte dolů k části **Zabezpečení** a klikněte na **Přesto otevřít** (Open Anyway). Zadejte heslo a znovu klikněte na **Přesto otevřít**. Příště se aplikace otevře rovnou.
4. Pokud macOS hlásí jen to, že je aplikace poškozená, a tlačítko **Přesto otevřít** se nezobrazí, ověřte, že jste soubor stáhli z Releases tohoto repozitáře. Potom v Terminálu spusťte následující příkaz a aplikaci otevřete znovu.

```
xattr -dr com.apple.quarantine "/Applications/TRIMUI Manager.app"
```

**Oprávnění**  Když aplikace poprvé čte SD kartu, macOS požádá o přístup k souborům na vyměnitelném svazku. Klikněte na **Povolit**. Povolte také přístup k místní síti, když hledáte konzoli pro přenos přes Wi-Fi. Pokud jste přístup zamítli, zapněte TRIMUI Manager v částech **Soubory a složky** (Files & Folders) a **Místní síť** (Local Network) v **Nastavení systému → Soukromí a zabezpečení**.

**SD karta**  Aplikace kartu po připojení najde sama. Pokud ne, klikněte na **Vybrat jednotku** a v postranním panelu Finderu vyberte kořenovou složku karty. Před odpojením kartu ve Finderu vysuňte (⏏).

**Skryté soubory**  Při kopírování souborů na kartu ve Finderu mohou vzniknout skryté soubory, jejichž názvy začínají `._`. Soubory přenesené aplikací je nevytvářejí. Pokud se takové položky objeví v konzoli, spusťte v Terminálu `dot_clean -m /Volumes/NAZEV_KARTY`.

**Aktualizace**  Aplikace pro Mac při spuštění hledá nové verze, ale sama je neinstaluje. Když vyjde nová verze, stáhněte DMG z odkazu výše a nahraďte aplikaci ve složce Aplikace. Nastavení a zálohy (ve výchozím nastavení ve složce `TRIMUI Backups` ve vaší domovské složce) zůstanou zachovány. Při prvním otevření nové verze může být nutné kroky 2 a 3 zopakovat.

</details>

**v1.7.4** · Po instalaci nebo obnovení hry aplikace zkontroluje, zda se hra zobrazuje v seznamu na konzoli. Na kartě **Opravit seznam** vyberte chybějící hry. Aplikace uloží zálohu původního seznamu do počítače, ověří ji a poté přidá pouze vybrané hry.

<details>
<summary>Knihovna na PC · Synchronizovat · BIOS · Přenos přes Wi-Fi</summary>

Hry můžete uspořádat na počítači i bez připojené konzole. Po připojení přeneste jen vybrané hry.

**Knihovna na PC**  V horní části okna uvidíte cestu k zálohám. Tlačítkem **Otevřít složku** zobrazíte soubory v Průzkumníku. Knihovnu nastavíte v nabídce **Správa složek**.

- **Složka záloh**  Tlačítkem **Změnit složku** zvolte cílovou složku. Tlačítkem **Použít výchozí** obnovíte původní cestu. Starší zálohy zůstanou na místě.
- **Herní soubory na PC**  Zvolte platformu nebo ponechte automatické rozpoznání. Klikněte na **Přidat soubory** či **Přidat složku** nebo přetáhněte položky do seznamu. Volba **Odebrat jen ze seznamu** zachová původní soubory.

Pro hry a zálohy vyberte dvě samostatné složky, které nejsou vnořené jedna do druhé. Klikněte na **Uložit nastavení**. Po otevření hry můžete upravit obal a poznámky. Přidáním hry se uloží pouze cesta k původnímu souboru. Chcete-li zobrazit starší zálohy, znovu vyberte předchozí složku a klikněte na **Uložit nastavení**.

![Správa složek](docs/screenshots/cs-folders.png)

**Synchronizovat**

1. Připojte kartu a na postranním panelu zvolte **Synchronizovat**. Hry zaškrtněte jednotlivě nebo kliknutím na **Synchronizovat s PC** přidejte k výběru zobrazené hry se stavem „Jen na PC“ či „Jen na zařízení“. Přenos se ještě nespustí.
2. `SD → PC` zálohuje hru a nalezené pozice na PC. `PC → SD` nainstaluje hru nebo obnoví zálohu. Synchronizace hry nemaže.
3. Pokud uvidíte stav „Uložené pozice se liší“, vyberte řádek a zvolte směr přenosu ručně. Než aplikace nahradí uloženou pozici na kartě, zálohuje hru a současné pozice na PC.
4. Hry skryté filtrem zůstanou vybrané. Zkontrolujte volné místo na PC i na kartě. Klikněte na **Zkontrolovat změny**, projděte celý seznam a tlačítkem **Použít výběr** zahajte přenos.

![Synchronizovat](docs/screenshots/cs-sync.png)

**Přidat více her**  Přetáhněte soubory nebo složky do části Hry nebo zvolte … → Přidat více her. U nejasných her vyberte platformu ručně a zkontrolujte výsledky i celkové nároky na místo. Hry, které nevyžadují další kontrolu, jsou předem zaškrtnuté. Zrušte zaškrtnutí u her, které chcete přeskočit.

**Ověřit zálohy**  V nabídce Knihovna na PC → … → Ověřit zálohy můžete i bez karty porovnat otisky SHA-256. Podívejte se, zda některé soubory chybí nebo jsou poškozené a kdy proběhla poslední kontrola.

**Doporučit hry**

V nabídce **Uvolnit místo** zvolte **Doporučit hry**. Můžete zapnout **Nejdříve dohrané**. Oblíbené hry a hry hrané v posledních 30 dnech se nenabízejí. Volba **+ Neznámé datum** zahrne i hry bez záznamu o datu hraní. Možná jste je už hráli, proto seznam před zálohováním a odebráním zkontrolujte.

**Nástroje → Rozpoznání her a kontrola BIOSu**  Volbou „Vybrat soubor hry“ zobrazíte název a ID hry pro PSP ze souboru ISO nebo CSO i bez katalogu. Pro porovnání kontrolních součtů vyberte systém a pak „Stáhnout katalog“ pro katalog Libretro nebo „Importovat DAT“ pro soubor DAT či XML. U souborů ISO a CSO pro PSP klikněte na „Ověřit kontrolní součet“. Pokud je k dispozici katalog, ostatní hry se ověří automaticky. Chybějící shoda neznamená, že je soubor poškozený. Karta BIOS uvádí potřebné soubory a cesty. Při hledání obalů můžete zvolit všechny platformy najednou. Nejasné shody před výběrem zkontrolujte v náhledu.

PPSSPP · Hry pro PSP nepotřebují samostatný BIOS. Kontrola BIOSu pouze čte soubory podporovaných jader na připojené kartě. Spuštění hry ověřte na konzoli.

![Nástroje → Rozpoznání her a kontrola BIOSu](docs/screenshots/cs-bios.png)

**Nástroje → Seznamy her**  Vyberte systém a upravte názvy nebo je importujte ze souboru `gamelist.xml`. Mění se pouze stávající položky původní mezipaměti `cache7`, kterou aplikace zálohuje na PC. Obnovením seznamu na konzoli se názvy mohou vrátit do původního stavu. Historii hraní lze exportovat do CSV nebo HTML a kolekce sdílet ve formátu JSON.

![Nástroje → Seznamy her](docs/screenshots/cs-lists.png)

**Opravit seznam her na konzoli**  Po zkopírování aplikace zkontroluje, zda jsou hry v seznamu. Otevřete „Nástroje → Seznamy her → Opravit seznam“, zvolte systém a označte chybějící hry. Klikněte na „Přidat vybrané hry“ a pak na „Přidat do seznamu“. Původní seznam se předem zálohuje na PC. Pokud oprava není dostupná, na konzoli vyberte Game → MENU → Refresh Roms.

![Opravit seznam her na konzoli](docs/screenshots/cs-repair.png)

**[Přenos přes Wi-Fi · mDNS](docs/screenshots/cs-wifi.png)**  Volba Najít konzole zobrazí zařízení, která se ve stejné síti Wi-Fi hlásí přes mDNS. Pokud svou konzoli nevidíte, zadejte její IP adresu. Uložte adresu a otisk klíče, aby se aplikace při příštím otevření okna zkusila připojit znovu. Pokaždé ověřte otisk a přihlaste se ručně. Po připojení přes SFTP otevřete Stav konzole. Údaje se obnovují každé 3 sekundy. Pomlčka (—) označuje nedostupný údaj.

Pomocí `A− / A+` v příručce nebo v nástrojích upravíte velikost písma. Aplikace si nastavení zapamatuje pro obě obrazovky.

</details>

Vlevo dole změňte jazyk aplikace a obou příruček. Jazyk konzole zůstane stejný. Uložte a ukončete hru. Na konzoli otevřete App → USB Storage a připojte datový kabel USB. Používáte-li čtečku, před vyjmutím karty konzoli vypněte.

Na snímcích obrazovky je ukázková knihovna.

![Hry](docs/screenshots/cs-library.png)

<details>
<summary>Připojení karty</summary>

**Připojení karty** — Při spuštění aplikace hledá kartu microSD ze Smart Pro připojenou k PC.

1. **Připojte konzoli** Uložte a ukončete hru. Na konzoli otevřete App → USB Storage a připojte datový kabel USB. Používáte-li čtečku, před vyjmutím karty konzoli vypněte.
2. **Vyberte kartu** Při více kartách nebo chybě detekce klikněte v postranním panelu na Vybrat jednotku. Zvolte kořen karty se složkami Roms a Emus.
3. **Ověřte kapacitu** U stavu Připojeno ověřte písmeno jednotky, volné místo a kapacitu. Po kontrole zobrazíte obaly v části Hry.
4. **Bezpečně odpojte** Počkejte na dokončení přenosů a ve Windows vysuňte jednotku. Jakmile to Windows povolí, odpojte kabel nebo kartu.

> **Poznámka** K rozpoznání karty jsou v kořeni potřeba Roms a Emus a alespoň jedna ze složek RetroArch nebo Imgs.

</details>

<details>
<summary>Seznámení s aplikací</summary>

**Seznámení s aplikací** — Příručka · Konzole / Aplikace pro PC

1. **Volba jazyka** Vlevo dole změňte jazyk aplikace a obou příruček. Jazyk konzole zůstane stejný.
2. **Správa her** V části Hry kliknutím na obal zobrazíte soubory k zálohování. Pro návrat hry na konzoli otevřete nabídku Knihovna na PC.
3. **Nápověda při práci** V částech Hry, Emulátory, Přehled a Knihovna na PC otevře F1 nápovědu k obrazovce. V příručce vyhledávejte na aktuální kartě pomocí Ctrl+F.

> **Poznámka** Málo místa? Začněte tématem Uvolnit místo. Tlačítka a nastavení Smart Pro popisuje karta Konzole.

Zvolte **Zvětšit obrázek**. Otevře se celý snímek aplikace nebo schéma ovládání konzole. Zelený rámeček označuje ovládací prvek. Pomocí **Ctrl+1** zobrazíte skutečnou velikost, pomocí **Ctrl+0** přizpůsobíte obrázek oknu a klávesou **Esc** se vrátíte do návodu.

![Konzole](docs/screenshots/cs-guide.png)

![Postup uvolnění místa po zálohování a tlačítko pro otevření seznamu her](docs/screenshots/cs-app-guide.png)

</details>

<details>
<summary>Hledání hry · Hry podle emulátoru</summary>

**Hledání hry** — V části Hry najdete konkrétní hru i tituly zabírající nejvíce místa.

1. **Hledání podle názvu** Stiskněte Ctrl+F a zadejte část názvu hry nebo souboru. Číslo nahoře ukazuje počet shod.
2. **Filtry a řazení** Z nabídky Všechny systémy vyberte systém. Místo Podle názvu zvolte Od největších, aby největší hry byly nahoře.
3. **Kontrola souborů** Kliknutím na obal zobrazíte systém, velikost, nalezené pozice a soubory. Najeďte na název souboru pro zobrazení cesty.

> **Poznámka** Pokud nic nenajdete, tlačítkem Zrušit filtry vymažete hledání a zobrazíte všechny systémy.

**Hry podle emulátoru** — V části Emulátory zjistíte, které systémy jednotlivé emulátory podporují, a najdete jejich hry.

1. **Výběr emulátoru** Zvolte Podle emulátoru a vyhledejte název. Kliknutím na dlaždici zobrazíte hry, které ho používají jako výchozí.
2. **Rozdělení systémů** Šipkou vlevo nahoře se vraťte a zvolte Podle systému. I systémy se stejným emulátorem uvidíte zvlášť.
3. **Podrobnosti ⓘ** Kliknutím na ⓘ na dlaždici zobrazíte popis systému, složku her, možnosti spuštění a formáty z karty.

> **Poznámka** Skupiny vycházejí z výchozího nastavení karty. Pro konkrétní hru jste mohli na konzoli vybrat jiný emulátor.

![Emulátory](docs/screenshots/cs-emulators.png)

![O systému a emulátoru](docs/screenshots/cs-emulator-info.png)

</details>

<details>
<summary>Historie hraní</summary>

**Historie hraní** — Na třech kartách v části Přehled najdete historii her na paměťové kartě. Kliknutím na hru zobrazíte podrobnosti včetně nejnižšího doloženého počtu spuštění.

1. **Herní čas** Zde jsou jen hry s časem z RetroArchu. Do času se mohou započítat i pauzy.
2. **Nedávné** Nejprve se ukáže historie konzole, poté ostatní hry podle emulátorů.
3. **Přidané** Řadí se podle data vytvoření souboru na kartě. Zahrnuty jsou i obnovené nebo znovu zkopírované hry.

> **Poznámka** V horní části pod záhlavím „Nejvíce spuštění“ najdete nejčastěji spouštěnou hru. Volba „Za období“ ukáže přírůstek spuštění ve zvoleném období. Údaje obnovíte klávesou F5.

![Historie hraní](docs/screenshots/cs-dashboard.png)

</details>

<details>
<summary>Přidání hry</summary>

**Přidání hry** — V postranním panelu ověřte volné místo. I po kontrole hru vyzkoušejte na konzoli. Spuštění závisí na emulátoru a BIOSu.

1. **Volba systému** V části Hry → Přidat hru vyberte systém. Pole Soubor hry zobrazí podporované přípony.
2. **Hra a obal** Tlačítkem Vybrat soubor zvolte hru. Ověření pro vybraný systém začne automaticky na pozadí. Níže můžete přidat obal PNG, JPG, JPEG, WebP nebo BMP.
3. **Výsledek kontroly** Při zprávě „Nelze kopírovat“ opravte problém a zvolte Znovu ověřit. Při hlášení „Nutná kontrola“ zvolte Přesto kopírovat pouze při jistotě, že soubor patří k systému.
4. **Kopírování** Po zprávě „Formát je v pořádku“ ověřte cestu u šipky a zvolte Kopírovat na konzoli. Neodpojujte ji do konce přenosu.

> **Poznámka** U hry s více stopami vyberte .cue, pokud jej systém podporuje. Zkopírují se i odkazované soubory .bin. Ponechte je v cestách uvedených v .cue.

![Přidání hry](docs/screenshots/cs-install.png)

![Výsledek kontroly](docs/screenshots/cs-check.png)

</details>

<details>
<summary>Záloha na PC · Uvolnit místo</summary>

**Záloha na PC** — Hra zůstane na kartě. Každá záloha na PC dostane vlastní složku.

1. **Vyberte složku** Otevřete nabídku **Knihovna na PC → Správa složek → Změnit složku**. Vyberte složku v počítači mimo kartu a klikněte na **Uložit nastavení**.
2. **Ověřte uložené pozice** V části Hry klikněte na obal. Kopírují se pouze vypsané pozice. Ostatní zálohujte zvlášť.
3. **Vytvořte zálohu** Zvolte Zálohovat na PC. Po přenosu v Knihovně na PC ověřte název a datum.

> **Poznámka** Změnou složky se zálohy nepřesunou. Staré zálohy zobrazíte opětovným výběrem původní složky.

**Uvolnit místo** — Udělejte místo nové hře přesunem málo hrané hry na PC.

1. **Vyberte hru** V části Hry zvolte Od největších a klikněte na obal. Ověřte potřebné pozice v seznamu i volné místo na PC.
2. **Potvrďte odebrání** Zvolte Zálohovat a odebrat z konzole. Ověřte soubory a složku záloh, pak znovu stiskněte stejné tlačítko.
3. **Ověřte volné místo** Před odebráním se porovnají otisky SHA-256 originálů a kopií. Sdílené soubory zůstanou na kartě. Volné místo uvidíte v postranním panelu.

> **Poznámka** Pokud nejsou související soubory jednoznačné, odebrání se zablokuje. Vypsané soubory lze stále uložit volbou Zálohovat na PC.

![Záloha na PC · Uvolnit místo](docs/screenshots/cs-backup.png)

</details>

<details>
<summary>Obnovení hry · Obnovení pozic</summary>

**Obnovení hry** — Vraťte hru i pozice na původní místa na kartě. Záloha zůstane na PC.

1. **Vyberte zálohu** Připojte kartu a vyhledejte hru v Knihovně na PC. Máte-li více záloh, vyberte podle data.
2. **Zkontrolujte pozice** Před nahrazením pozice se aktuální hra zálohuje na PC. Sdílené pozice na kartě zůstanou beze změny.
3. **Ověřte soubory** Zvolte Obnovit hru i pozice. Ověřte soubory a cílovou jednotku, pak potvrďte stejným tlačítkem.

> **Poznámka** Pokud je na stejné cestě jiná hra, obnovení se zastaví. Ověřte cestu v chybě a hru z karty zvlášť zálohujte.

**Obnovení pozic** — Vraťte se k dřívějšímu postupu bez změny hry na kartě.

1. **Výběr zálohy** Připojte kartu a počkejte na dokončení kontroly. V Knihovně na PC vyberte zálohu podle data.
2. **Kontrola pozic** Obsahuje-li záloha pozice, zvolte Obnovit jen uložené pozice. Zkontrolujte soubory a cílovou jednotku.
3. **Potvrzení** Znovu zvolte Obnovit jen uložené pozice. Před nahrazením odlišné pozice se hra zálohuje na PC. Sdílené pozice nelze přepsat.

> **Poznámka** Na původní cestě musí být totožný soubor hry. Pokud jste hru odebrali, zvolte Obnovit hru i pozice.

**Import pozice** — Přeneste samostatný soubor uložené pozice z PC.

1. **Hra a soubor** V části Hry otevřete hru, zvolte Importovat pozici a vyberte soubor pro danou hru i emulátor.
2. **Umístění** Vyberte existující pozici nebo pro soubory RetroArchu jako .sav, .srm a .state zvolte Podle názvu souboru. Ověřte cestu u šipky.
3. **Import** Zvolte Importovat pozici. Je-li v cíli jiná pozice, aplikace před nahrazením zálohuje aktuální hru na PC.

> **Poznámka** PSP a NDS vyžadují existující pozici. Pokud chybí, uložte hru na konzoli a znovu ji připojte. Sdílené soubory nelze vybrat.

![Obnovení hry · Obnovení pozic](docs/screenshots/cs-restore.png)

</details>

<details>
<summary>Přehled nástrojů · Oblíbené a poznámky</summary>

**Přehled nástrojů** — Vlevo otevřete Nástroje. Po kontrole karty můžete spravovat hry i uložené pozice.

1. **Uspořádání her** Hry seskupíte v části Moje sbírky. Chybějící obrázky doplníte volbou Najít obaly.
2. **Místo a pozice** V Úložišti najdete duplicity nebo přejdete na novou kartu. Starší verze pozic nabízí Historie uložených her.
3. **Připojení** Porovnejte verze v části Konzole a firmware. Podporuje-li konzole SFTP, v části Přenos přes Wi-Fi můžete přenášet soubory.

> **Poznámka** Pokud nástroj není dostupný, zkontrolujte připojení a zprávu dole na obrazovce.

**Oblíbené a poznámky** — V části Hry otevřete Všechny hry a vyberte oblíbené, nedávné či dohrané hry nebo sbírku.

1. **Poznámky** Vyberte hru a otevřete Poznámky. Zadejte název, hodnocení, stav dohrání nebo poznámku o postupu a zvolte Uložit na PC.
2. **Hvězdičky** Oblíbené zahrnují hvězdičky z konzole i PC. Zrušení hvězdičky PC v Poznámkách oblíbené hry na konzoli nemění.
3. **Sbírka** V části Nástroje → Moje sbírky zvolte Nová sbírka. Pojmenujte seznam, označte hry a zvolte Uložit na PC.
4. **Změny v čase** V části Přehled vyberte pomocí tlačítka Za období časový rozsah. Zobrazí se přírůstky času a počtu spuštění od první kontroly na PC.

> **Poznámka** Datum odpovídá zjištění změn na PC. Hrát jste mohli dříve. Zobrazený název nemění název souboru.

![Nástroje](docs/screenshots/cs-tools.png)

![Moje sbírky](docs/screenshots/cs-collections.png)

![Poznámky](docs/screenshots/cs-notes.png)

</details>

<details>
<summary>Doplnění obalů</summary>

**Doplnění obalů** — Otevřete Nástroje → Najít obaly. Nejprve se vyhledají podobné názvy na kartě. Začít můžete i u podrobností hry.

1. **Náhled** Vyberte hru pro náhled obalu. Vlastní obrázek zvolíte přes Vybrat z PC.
2. **Hledání online** Vyberte systém a druh obrázku. Zvolte Hledat v Libretro. Katalog se stáhne z GitHubu, obrázky při náhledu nebo uložení.
3. **Vydání hry** Další možnosti najdete pod náhledem. Ověřte oblast a vydání, pak označte obaly jednotlivě nebo všechny zobrazené shody.
4. **Uložení na kartu** Zvolte Uložit vybrané a ověřte seznam. Obaly se přidají jako PNG. Stávající soubory zůstanou zachovány.

> **Poznámka** Limit obrázku je 12 MiB a 32 megapixelů. Uložené obaly mají nejvýše 540 × 400 pixelů se zachováním poměru stran.

![Doplnění obalů](docs/screenshots/cs-art.png)

</details>

<details>
<summary>Místo a kopie karty</summary>

**Místo a kopie karty** — V části Nástroje → Úložiště uvolníte místo, zkontrolujete soubory nebo přejdete na větší kartu.

1. **Uvolnit místo** Vyberte hry, ověřte úsporu a zvolte Zkontrolovat výběr. Po potvrzení se zálohy na PC před odebráním ověří. Oblíbené jsou vyloučené a sdílené soubory zůstanou.
2. **Kontrola knihovny** Volbou Spustit kontrolu najdete duplicity, poškozené ZIP, chybné odkazy na disky a chybějící obaly. Shodné hry mohou mít jiné pozice.
3. **Kopírování SD karty** Zvolte prázdný kořen nové karty nebo prázdnou složku PC. Zkontrolujte zdroj a cíl a zvolte Kopírovat a ověřit.

> **Poznámka** Kopírují se i nastavení a skryté soubory. Zdroj se nemění, neformátuje se ani se nemění oddíly. Originál ponechte, dokud novou kartu nevyzkoušíte na konzoli.

![Místo a kopie karty](docs/screenshots/cs-storage.png)

</details>

<details>
<summary>Historie uložených her</summary>

**Historie uložených her** — V části Nástroje → Historie uložených her můžete uchovávat verze souborů přiřazených ke hrám ve složce záloh na PC.

1. **Automatické zálohy** Zapněte zálohování změněných pozic při připojení karty. Aktuální stav zachytíte přes Zálohovat nyní. Nastavení zapněte pro každou kartu zvlášť.
2. **Starší verze** Vyhledejte hru či soubor, ověřte datum a pozici. Pro volbu Obnovit jen uložené pozice musí souhlasit otisk hry a původní pozice musí existovat.
3. **Samostatná kopie** Sdílené pozice lze získat pouze přes Exportovat soubor. Zvolte na PC nový název, abyste zachovali původní soubory.

> **Poznámka** Samotnou hru uložíte v podrobnostech volbou Zálohovat na PC. Po změně složky záloh vyberte znovu tu původní pro zobrazení její historie.

![Historie uložených her](docs/screenshots/cs-saves.png)

</details>

<details>
<summary>Kontrola firmwaru</summary>

**Kontrola firmwaru** — V části Nástroje → Konzole a firmware zjistíte oficiální verzi pro TG5040 a volné místo na připojené kartě.

1. **Ověřte model** Na konzoli otevřete Settings → Device information. Políčko zaškrtněte pouze u modelu TRIMUI SMART PRO (TG5040).
2. **Porovnejte verze** Zadejte tři čísla oddělená tečkami, třeba 1.1.1, a zvolte Ověřit firmware. S prázdným polem uvidíte jen nejnovější oficiální verzi.
3. **Přečtěte si změny** Projděte přehled změn a ověřte model i soubory na oficiální stránce ke stažení. Aplikace firmware neinstaluje.

> **Poznámka** Samotná karta nestačí k určení nainstalované verze. Od verze 1.1.0 lze obnovit seznam jen pro systém s novými hrami.

![Kontrola firmwaru](docs/screenshots/cs-device.png)

</details>

<details>
<summary>Přenos přes Wi-Fi</summary>

**Přenos přes Wi-Fi** — Zkušební funkce pro zařízení ve stejné síti Wi-Fi. Konzole musí podporovat SFTP a přihlášení heslem. Samotné SSH nemusí stačit.

1. **Příprava** Ukončete hru i režim úložiště USB. V části Nástroje → Přenos přes Wi-Fi zadejte privátní adresu IPv4 konzole a port. Zvolte Zobrazit klíč hostitele.
2. **Ověření klíče** Porovnejte otisk SHA-256 s údajem z nastavení SSH konzole nebo od důvěryhodného správce. Nelze-li otisk ověřit, odpojte se. Přihlaste se jen při shodě.
3. **Jeden soubor** Dvojklikem otevřete systém v Roms nebo složku pozic. Zkopírujte soubor na PC či konzoli. Stávající soubory se nepřepisují.
4. **Synchronizace** Ve složce pozic zvolte Synchronizovat a vyberte složku PC. Ověřte seznam a přeneste chybějící soubory oběma směry. Konflikty a podsložky se přeskočí.

> **Poznámka** Přihlašovací údaje se neukládají. Pro hry s více soubory, úplné zálohy nebo při nedostupnosti /mnt/SDCARD použijte USB.

![Přenos přes Wi-Fi](docs/screenshots/cs-wifi.png)

</details>

<details>
<summary>Aktualizace aplikace · Potíže v aplikaci</summary>

**Aktualizace aplikace** — Aktualizace správce pro Windows nemění firmware konzole.

1. **Vyhledání nové verze** V postranním panelu otevřete Aktualizace a zvolte Vyhledat aktualizace. Výchozí kontrolu při spuštění EXE lze zde vypnout.
2. **Instalace** Po přenosu her zvolte Aktualizovat a restartovat. Aplikace ověří otisk SHA-256 a restartuje se. Nastavení i zálohy zůstanou zachovány.
3. **Při potížích** Ověřte internet a místo na disku. Případně zvolte Stáhnout ručně a spusťte nový EXE z GitHubu ve složce PC s právem zápisu.

> **Poznámka** Při spuštění ze zdrojového kódu lze verzi ověřit jen ručně. Pro aktualizaci stáhněte nový kód z GitHubu.

**Potíže v aplikaci** — Začněte podle projevu potíží ve správci.

1. **Karta se nerozpozná** Ověřte jednotku v Průzkumníku Windows. Přes Vybrat jednotku zvolte kořen karty s Roms, Emus a alespoň jednou ze složek RetroArch nebo Imgs.
2. **Chybí hra** V části Hry vymažte hledání, zvolte Všechny systémy a stiskněte F5. V části Emulátory ověřte přes ⓘ složku her a formáty.
3. **Chyba přenosu** Ověřte volné místo a právo zápisu v cíli. Zálohy ukládejte na jinou jednotku než kartu. Po změně souborů stiskněte F5.

> **Poznámka** Po přerušení přenosu ponechte dočasnou složku uvedenou v chybě. Před dalším pokusem ověřte zálohu na PC i soubory na kartě.

![Aktualizace aplikace · Potíže v aplikaci](docs/screenshots/cs-update.png)

</details>

[↑ Zpět nahoru](#trimui-smart-pro-manager)

---

[개발자 가이드 · Developer guide (한국어)](trimui/README.md)
