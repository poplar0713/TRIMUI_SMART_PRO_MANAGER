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

[↑ Volver arriba](#trimui-smart-pro-manager)

---

[개발자 가이드 · Developer guide (한국어)](trimui/README.md)
