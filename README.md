# TRIMUI Smart Pro Manager

**[⬇ Windows x64 · 단일 EXE 다운로드 / Download EXE](https://github.com/poplar0713/TRIMUI_SMART_PRO_MANAGER/releases/latest/download/TRIMUI-Manager.exe)** &nbsp; · &nbsp; [Releases & SHA-256](https://github.com/poplar0713/TRIMUI_SMART_PRO_MANAGER/releases/latest)

[한국어](#한국어) &nbsp; · &nbsp; [English](#english) &nbsp; · &nbsp; [简体中文](#简体中文) &nbsp; · &nbsp; [日本語](#日本語) &nbsp; · &nbsp; [Español](#español)

---

## 한국어

TRIMUI Smart Pro의 게임과 저장 데이터를 Windows PC에서 관리합니다. 자주 하지 않는 게임을 PC에 보관해 카드 공간을 확보하고, 다시 하고 싶을 때 저장 데이터와 함께 복원할 수 있습니다.

[Windows x64용 단일 EXE 다운로드](https://github.com/poplar0713/TRIMUI_SMART_PRO_MANAGER/releases/latest/download/TRIMUI-Manager.exe) 후 `TRIMUI-Manager.exe`를 더블 클릭하세요. 별도 설치나 Python이 필요 없습니다. 언어는 왼쪽 아래 **한국어** 메뉴에서 바꿀 수 있습니다.

**앱 업데이트**는 v1.4.0부터 지원합니다. 이전 버전을 쓰고 있다면 위 링크에서 최신 EXE를 한 번 내려받아 실행하세요.

<details>
<summary>업데이트 확인과 설치 방법 · 화면 보기</summary>

- Windows 앱을 시작하면 자동으로 새 버전을 확인합니다. 왼쪽 버전 번호 옆의 **업데이트**를 누르면 자동 확인을 끄거나 **업데이트 확인**으로 직접 확인할 수 있습니다.
- 새 버전이 있으면 게임 파일 전송을 마친 뒤 **업데이트 후 앱 재시작**을 누르세요. 앱이 새 EXE를 내려받아 GitHub Releases에 표시된 SHA-256과 대조하고, 일치하면 기존 EXE를 교체하고 다시 시작합니다.
- 게임과 저장 데이터는 전송하지 않으며 게임기 펌웨어도 변경하지 않습니다. 업데이트에 실패하면 위 링크에서 최신 EXE를 직접 받을 수 있습니다.

![앱 버전과 시작 시 자동 확인 설정이 표시된 업데이트 창](docs/screenshots/ko-update.png)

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

- 왼쪽 **대시보드**에서 **플레이 시간**, **실행 횟수**, **최근 실행**, **최근 추가**를 선택하세요. 게임을 검색한 뒤 항목을 누르면 상세 정보와 백업 메뉴가 열립니다. 다시 연결하거나 **F5**를 누르면 기록이 갱신됩니다.
- 플레이 시간은 현재 설치된 게임 중 RetroArch에 기록이 있는 게임만 합산합니다. 실행 횟수는 카드 기록과 이 PC에서 확인한 변화로 집계한 **최소 횟수**입니다. 같은 횟수는 공동 순위로 표시합니다.
- 최근 실행은 게임기의 최근 목록을 먼저 보여줍니다. 최근 추가는 카드에서 파일이 생성된 날짜를 기준으로 하므로 복원한 게임도 포함됩니다. 자세한 내용은 **집계 기준**을 확인하세요.

<details>
<summary>화면 보기 · 대시보드</summary>

![대시보드의 게임별 플레이 시간 순위와 최근 실행 정보](docs/screenshots/ko-dashboard.png)

</details>

### 2. 게임을 PC에 백업하고 공간 확보하기

- 게임 표지를 클릭해 포함된 파일을 확인하세요. **목록에 없는 저장 데이터는 백업되지 않습니다.** 따로 저장한 파일은 직접 보관하세요.
- 게임을 카드에도 남겨 두려면 **PC에 백업**을 누르세요. 기본 저장 위치는 `%USERPROFILE%\TRIMUI Backups`이며 **PC 백업 → 폴더 변경**에서 바꿀 수 있습니다.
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
- **PC 백업**에서 원하는 날짜의 백업을 선택하고 **게임과 저장 데이터 복원**을 누르세요. 원래 경로에 동일한 게임 파일이 있으면 **저장 데이터만 복원**할 수 있습니다. 기존 세이브를 교체할 때는 앱이 먼저 현재 게임을 PC에 백업합니다.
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
- 게임 목록, 에뮬레이터, 대시보드, PC 백업 화면에서 **F1**을 누르면 해당 화면의 앱 가이드가 열립니다.
- **Ctrl+F**로 현재 탭의 제목과 본문을 검색하세요. **이전**과 **다음**으로 결과를 넘길 수 있습니다. 탭을 바꿨다가 돌아오면 검색어와 읽던 위치가 유지됩니다.

<details>
<summary>화면 보기 · 게임기 사용 가이드</summary>

![본체 그림에서 MENU 버튼의 기능을 확인하는 화면](docs/screenshots/ko-guide.png)

</details>

<details>
<summary>화면 보기 · PC 앱 사용 가이드</summary>

![PC 앱 가이드의 백업 후 공간 확보 절차와 게임 목록 바로가기](docs/screenshots/ko-app-guide.png)

</details>

### 5. 관리 도구 · v1.7.0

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

[Download TRIMUI Manager for Windows x64](https://github.com/poplar0713/TRIMUI_SMART_PRO_MANAGER/releases/latest/download/TRIMUI-Manager.exe) to manage games and saves on your Smart Pro from your PC.

Run `TRIMUI-Manager.exe` directly. No installation or Python required. Select **English** from the menu at the bottom left, initially labeled **한국어**.

**In-app updates** are available from v1.4.0. If you use an earlier version, download and run the latest EXE once using the link above.

<details>
<summary>Check for and install updates · View screenshot</summary>

- The Windows app checks for updates at startup by default. Select **Updates** beside the version number in the sidebar to turn off automatic checks or select **Check for updates** at any time.
- If a new version is available, finish any game file transfers and select **Update and restart**. The app downloads the EXE and verifies its SHA-256 against GitHub Releases. If it matches, the app replaces the current EXE and restarts.
- No games or saves are uploaded. The handheld’s firmware stays unchanged. If an update fails, download the latest EXE from the link above.

![App version and automatic startup check in the update window](docs/screenshots/en-update.png)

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

- Open **Dashboard** and choose **Play time**, **Launches**, **Recently played** or **Recently added**. Search for a game and select it to see details and backup options. Reconnect the card or press **F5** to refresh.
- Play time covers installed games with RetroArch logs. Launch counts are **minimums** based on card records and changes observed on this PC. Games with equal counts share a rank.
- Recently played shows the console’s own list first. Recently added uses file creation dates on the card, so restored games can appear here too. Select **How it works** for details.

<details>
<summary>View screenshot · Dashboard</summary>

![Dashboard with play time rankings and the last game played](docs/screenshots/en-dashboard.png)

</details>

### 2. Back up a game or free up space

- Click a game to review its files. **Only listed saves are included.** Back up any others separately.
- **Back up to PC** keeps the game on the card. The default folder is `%USERPROFILE%\TRIMUI Backups`. To use another folder, go to **PC backups → Change folder**.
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
- In **PC backups**, select a backup and click **Restore game and saves**. If the same ROM is still in its original location, you can choose **Restore saves only**. Before replacing a save, the app backs up the current game to your PC.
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
- Press **F1** in Games, Emulators, Dashboard or PC backups to open help for that screen.
- Press **Ctrl+F** to search titles and instructions in the current tab. Use **Previous** and **Next** to browse matches. Each tab remembers your search and reading position when you switch.

<details>
<summary>View screenshot · Handheld guide</summary>

![Interactive Smart Pro diagram showing what the MENU button does](docs/screenshots/en-guide.png)

</details>

<details>
<summary>View screenshot · PC app guide</summary>

![PC app guide showing how to free up space and where to open Games](docs/screenshots/en-app-guide.png)

</details>

### 5. Tools · v1.7.0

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

[下载 Windows x64 版（单个 EXE）](https://github.com/poplar0713/TRIMUI_SMART_PRO_MANAGER/releases/latest/download/TRIMUI-Manager.exe)，在电脑上管理 TRIMUI Smart Pro 的游戏和存档。

无需安装，也无需 Python。双击 `TRIMUI-Manager.exe`，在左下角的「한국어」菜单中选择「简体中文」。

**应用内更新**从 v1.4.0 起可用。使用旧版本时，请先通过上方链接手动下载并运行一次最新版 EXE。

<details>
<summary>检查并安装更新 · 查看截图</summary>

- Windows 应用默认在启动时自动检查更新。点击左侧版本号旁的「更新」，可关闭自动检查，或点击「检查更新」手动查询。
- 如果有新版本，请先等游戏文件传输完毕，再点击「更新并重启应用」。应用会下载新 EXE，并将其 SHA-256 与 GitHub Releases 上的值进行比对。验证通过后，应用会替换原 EXE 并重新启动。
- 更新时不会上传游戏或存档，也不会更改掌机固件。若更新失败，可通过上方链接手动下载最新版 EXE。

![更新窗口中的应用版本和启动时自动检查更新选项](docs/screenshots/zh-update.png)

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

- 打开左侧的**数据看板**，切换到**游玩时长**、**启动次数**、**最近游玩**或**最近添加**。搜索并点击游戏即可查看详情和备份选项。重新连接存储卡或按 **F5** 刷新记录。
- 游玩时长只统计已安装且有 RetroArch 时长记录的游戏。启动次数是根据卡上记录和本机历次扫描结果确认的**最低次数**，次数相同的游戏并列。
- 最近游玩优先显示游戏机上的最近记录。最近添加按文件在卡上的创建时间排序，因此恢复的游戏也可能排在前面。详情请查看**统计说明**。

<details>
<summary>查看截图 · 数据看板</summary>

![数据看板中的游玩时长排名和上次游玩的游戏](docs/screenshots/zh-dashboard.png)

</details>

### 2. 备份游戏，腾出空间

- 点击游戏封面，核对文件列表。**只有列出的存档会随游戏一起备份。** 请另行保管其他目录中的存档。
- 选择「备份到电脑」可保留卡上的游戏。默认备份目录为 `%USERPROFILE%\TRIMUI Backups`，可在「电脑备份 → 更改文件夹」中修改。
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
- 在「电脑备份」中按时间选中备份，点击「恢复游戏和存档」。如果原路径下的游戏文件与备份一致，也可选择「仅恢复存档」。替换存档前，应用会先把当前游戏备份到电脑。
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
- 在游戏库、模拟器、数据看板或电脑备份页面按 **F1**，可直接打开当前页面的使用说明。
- 按 **Ctrl+F** 可搜索当前标签页的标题和正文。用**上一节**和**下一节**切换搜索结果。切换标签页时，两份指南会分别保留搜索词和阅读位置。

<details>
<summary>查看截图 · 掌机指南</summary>

![在掌机示意图中查看 MENU 键的功能](docs/screenshots/zh-guide.png)

</details>

<details>
<summary>查看截图 · 电脑应用指南</summary>

![电脑应用指南中的备份和腾出空间步骤，以及打开游戏库的按钮](docs/screenshots/zh-app-guide.png)

</details>

### 5. 管理工具 · v1.7.0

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

[Windows x64 版をダウンロード](https://github.com/poplar0713/TRIMUI_SMART_PRO_MANAGER/releases/latest/download/TRIMUI-Manager.exe)して、TRIMUI Smart Pro のゲームとセーブデータを PC で管理できます。

アプリのインストールも Python の準備も不要です。`TRIMUI-Manager.exe` をダブルクリックし、左下の「한국어」メニューから「日本語」を選びます。

**アプリ内での更新**は v1.4.0 から利用できます。以前のバージョンをお使いの場合は、初回のみ上のリンクから最新版の EXE をダウンロードして実行してください。

<details>
<summary>更新の確認とインストール方法 · 画面を見る</summary>

- 初期設定では Windows アプリの起動時に更新を自動で確認します。左側のバージョン番号の横にある「更新」を開くと、自動確認をオフにしたり、「更新を確認」で手動で確認したりできます。
- 新しいバージョンがある場合は、ゲームファイルの転送が終わってから「更新してアプリを再起動」を選びます。アプリは新しい EXE をダウンロードし、SHA-256 が GitHub Releases の値と一致することを確認してから元の EXE を置き換え、再起動します。
- ゲームやセーブデータの送信、本体のファームウェアの変更は行いません。更新に失敗した場合は、上のリンクから最新版をダウンロードできます。

![アプリのバージョンと起動時の自動確認設定が表示された更新画面](docs/screenshots/ja-update.png)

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

- 左側の**ダッシュボード**で、**プレイ時間**、**起動回数**、**最近プレイ**、**最近追加**を切り替えます。ゲームを検索して選ぶと、詳細やバックアップのメニューが開きます。カードを接続し直すか、**F5** キーを押すと更新できます。
- プレイ時間は、カードにあるゲームのうち RetroArch に記録が残っているものだけを合計します。起動回数はカードの履歴とこの PC で確認できた変化に基づく**最少回数**です。回数が同じゲームは同順位になります。
- 「最近プレイ」では本体の履歴を先に表示します。「最近追加」はカード上でのファイル作成日時順なので、復元したゲームも含まれます。詳しくは**集計方法**をご覧ください。

<details>
<summary>画面を見る · ダッシュボード</summary>

![ダッシュボードのプレイ時間ランキングと最後に遊んだゲーム](docs/screenshots/ja-dashboard.png)

</details>

### 2. ゲームをバックアップして空き容量を増やす

- ゲームのカバーをクリックし、対象ファイルを確認します。**一覧にないセーブデータはバックアップされません。** 別の場所にあるセーブデータは個別に保管してください。
- 本体にもゲームを残す場合は「PC にバックアップ」を選びます。初期の保存先は `%USERPROFILE%\TRIMUI Backups` です。「PC バックアップ → 保存先を変更」で別のフォルダーを選べます。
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
- 「PC バックアップ」で復元したい日時のバックアップを選び、「ゲームとセーブを復元」をクリックします。元の場所に同じゲームファイルがあれば「セーブのみ復元」も選べます。セーブデータを置き換える前に、本体にあるゲームとセーブデータが PC に自動でバックアップされます。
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
- ゲーム一覧、エミュレーター、ダッシュボード、PC バックアップの各画面で **F1** を押すと、その画面の説明が開きます。
- **Ctrl+F** で現在のタブの見出しと本文を検索できます。**前へ**と**次へ**で該当する項目を順に読めます。タブを切り替えても、検索語と読んでいた位置はそれぞれのタブに残ります。

<details>
<summary>画面を見る · 本体のガイド</summary>

![本体の図で MENU ボタンの機能を確認する画面](docs/screenshots/ja-guide.png)

</details>

<details>
<summary>画面を見る · PC アプリのガイド</summary>

![バックアップで空き容量を増やす手順とゲーム一覧に移動するボタン](docs/screenshots/ja-app-guide.png)

</details>

### 5. 管理ツール · v1.7.0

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

[Descarga TRIMUI Manager para Windows x64](https://github.com/poplar0713/TRIMUI_SMART_PRO_MANAGER/releases/latest/download/TRIMUI-Manager.exe) para gestionar los juegos y las partidas de tu Smart Pro desde el PC.

Ejecuta `TRIMUI-Manager.exe` directamente. No necesitas instalar la aplicación ni Python. Abre el menú **한국어** de la esquina inferior izquierda y elige **Español**.

Las **actualizaciones desde la aplicación** están disponibles a partir de la versión 1.4.0. Si usas una versión anterior, descarga y ejecuta una vez el EXE más reciente desde el enlace de arriba.

<details>
<summary>Cómo buscar e instalar actualizaciones · Ver captura</summary>

- De forma predeterminada, la aplicación de Windows busca actualizaciones al iniciarse. Pulsa **Actualizar** junto al número de versión en la barra lateral para desactivar la búsqueda automática o elegir **Buscar actualizaciones**.
- Si hay una versión nueva, espera a que terminen las transferencias de juegos y pulsa **Actualizar y reiniciar la aplicación**. La aplicación descarga el EXE y compara su SHA-256 con el publicado en GitHub Releases. Si coinciden, sustituye el EXE anterior y se reinicia.
- La actualización no envía juegos ni partidas guardadas. El firmware de la consola se mantiene intacto. Si la actualización falla, puedes descargar el EXE más reciente desde el enlace de arriba.

![Versión de la aplicación y búsqueda automática al iniciar en la ventana de actualización](docs/screenshots/es-update.png)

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

- Abre el **Panel de actividad** y elige **Tiempo de juego**, **Inicios**, **Recientes** o **Añadidos**. Busca un juego y selecciónalo para ver sus detalles y las opciones de copia de seguridad. Vuelve a conectar la tarjeta o pulsa **F5** para actualizar los datos.
- El tiempo total solo incluye los juegos instalados con registros de RetroArch. Los inicios indican el **mínimo** que se ha podido comprobar a partir del historial de la tarjeta y de los cambios detectados en este PC. Los juegos empatados comparten puesto.
- **Recientes** muestra primero el historial de la consola. **Añadidos** ordena los juegos por la fecha de creación del archivo en la tarjeta, por lo que también incluye los juegos restaurados. Para más detalles, pulsa **Cómo se calcula**.

<details>
<summary>Ver captura · Panel de actividad</summary>

![Panel de actividad con la clasificación por tiempo de juego y el último juego abierto](docs/screenshots/es-dashboard.png)

</details>

### 2. Haz una copia o libera espacio

- Selecciona un juego y revisa sus archivos. **Solo se incluyen las partidas de la lista.** Guarda las demás por separado.
- **Crear copia en el PC** conserva el juego en la tarjeta. La carpeta predeterminada es `%USERPROFILE%\TRIMUI Backups`. Puedes elegir otra en **Copias en el PC → Cambiar carpeta**.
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
- En **Copias en el PC**, selecciona una copia y pulsa **Restaurar juego y partidas**. Si la misma ROM sigue en su ubicación original, puedes elegir **Restaurar solo partidas**. Antes de sustituir una partida, la aplicación hace una copia del juego actual en el PC.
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
- Pulsa **F1** en Juegos, Emuladores, Panel de actividad o Copias en el PC para abrir la ayuda de esa pantalla.
- Pulsa **Ctrl+F** para buscar en los títulos y el texto de la pestaña actual. Usa **Anterior** y **Siguiente** para recorrer los resultados. Cada pestaña conserva la búsqueda y el punto de lectura al cambiar de una a otra.

<details>
<summary>Ver captura · Guía de la consola</summary>

![Dibujo interactivo de la Smart Pro con la función del botón MENU](docs/screenshots/es-guide.png)

</details>

<details>
<summary>Ver captura · Guía de la aplicación</summary>

![Guía para liberar espacio con una copia de seguridad y botón para abrir Juegos](docs/screenshots/es-app-guide.png)

</details>

### 5. Herramientas · v1.7.0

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

[개발자 가이드 · Developer guide (한국어)](trimui/README.md)
