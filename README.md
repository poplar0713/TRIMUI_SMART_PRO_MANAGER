# TRIMUI Smart Pro Manager

**[⬇ Windows x64 · 단일 EXE 다운로드 / Download EXE](https://github.com/poplar0713/TRIMUI_SMART_PRO_MANAGER/releases/latest/download/TRIMUI-Manager.exe)** &nbsp; · &nbsp; [Releases & SHA-256](https://github.com/poplar0713/TRIMUI_SMART_PRO_MANAGER/releases/latest)

[한국어](#한국어) &nbsp; · &nbsp; [English](#english) &nbsp; · &nbsp; [简体中文](#简体中文) &nbsp; · &nbsp; [日本語](#日本語) &nbsp; · &nbsp; [Español](#español)

---

## 한국어

TRIMUI Smart Pro의 게임과 저장 데이터를 Windows PC에서 관리합니다. 자주 하지 않는 게임을 PC에 보관해 카드 공간을 확보하고, 다시 하고 싶을 때 저장 데이터와 함께 복원할 수 있습니다.

[Windows x64용 단일 EXE 다운로드](https://github.com/poplar0713/TRIMUI_SMART_PRO_MANAGER/releases/latest/download/TRIMUI-Manager.exe) 후 `TRIMUI-Manager.exe`를 더블 클릭하세요. 별도 설치나 Python이 필요 없습니다. 언어는 왼쪽 아래 **한국어** 메뉴에서 바꿀 수 있습니다.

### 1. 게임기 연결과 용량 확인

- 게임을 종료하고 USB로 연결해 **저장 장치 모드**를 켜거나, microSD 카드를 카드 리더기에 넣으세요.
- 자동으로 인식되지 않거나 카드가 여러 장이면 **드라이브 선택**에서 `Roms`와 `Emus`가 있는 카드의 최상위 폴더를 지정하세요.
- 왼쪽에서 남은 용량을 확인하세요. **게임 목록**에서는 이름이나 파일명으로 검색하고 기종별로 필터링할 수 있습니다. 공간이 부족하면 **큰 용량순**으로 정렬해 보세요.

![게임 표지와 남은 용량이 표시된 게임 목록](docs/screenshots/ko-library.png)

<sub>화면의 게임과 경로는 설명용 예시입니다.</sub>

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

- **게임 목록 → 게임 추가**에서 기종과 게임 파일을 선택하세요. 표지 이미지는 선택 사항입니다. 대상 경로를 확인한 뒤 **게임기에 복사**를 누르세요.
- **PC 백업**에서 원하는 날짜의 백업을 선택하고 **게임과 저장 데이터 복원**을 누르세요. 원래 경로에 동일한 게임 파일이 있으면 **저장 데이터만 복원**할 수 있습니다. 기존 세이브를 교체할 때는 앱이 먼저 현재 게임을 PC에 백업합니다.
- 전송 중에는 연결을 유지하세요. 완료 후 Windows에서 드라이브를 안전하게 제거하세요. 변경 사항이 보이지 않으면 게임기에서 게임 목록을 새로 고치세요.

<details>
<summary>화면 보기 · 기종과 게임 파일 선택</summary>

![게임 추가 화면](docs/screenshots/ko-install.png)

</details>

<details>
<summary>화면 보기 · 게임과 저장 데이터 복원</summary>

![게임과 저장 데이터 복원 화면](docs/screenshots/ko-restore.png)

</details>

**사용 가이드**에서 한국어 PDF를 오프라인으로 읽을 수 있습니다.

[↑ 맨 위로](#trimui-smart-pro-manager)

---

## English

[Download TRIMUI Manager for Windows x64](https://github.com/poplar0713/TRIMUI_SMART_PRO_MANAGER/releases/latest/download/TRIMUI-Manager.exe) to manage games and saves on your Smart Pro from your PC.

Run `TRIMUI-Manager.exe` directly. No installation or Python required. Select **English** from the menu at the bottom left, initially labeled **한국어**.

### 1. Connect your Smart Pro

- Close any running game. Enable USB storage on your Smart Pro or insert its microSD card into a reader. If the app doesn’t detect the card automatically, click **Select drive** and choose the card’s root folder containing `Roms` and `Emus`.
- Check free space in the sidebar. In **Games**, search by title or filename, filter by system, or sort by **Largest first**.

![Games with covers and available storage](docs/screenshots/en-library.png)

<sub>Games and paths shown are examples.</sub>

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

- In **Games**, click **Add game** and choose the system and ROM. Add a cover if you like, then click **Copy to device**.
- In **PC backups**, select a backup and click **Restore game and saves**. If the same ROM is still in its original location, you can choose **Restore saves only**. Before replacing a save, the app backs up the current game to your PC.
- Keep the device connected until the transfer finishes. Safely eject the drive in Windows, then refresh the game list on your Smart Pro if needed.

<details>
<summary>Show screenshot · Add a game</summary>

![Add a game](docs/screenshots/en-install.png)

</details>

<details>
<summary>Show screenshot · Restore a game and its saves</summary>

![Restore a game and its saves](docs/screenshots/en-restore.png)

</details>

Open **User guide** to read the included Korean-language PDF.

[↑ Back to top](#trimui-smart-pro-manager)

---

## 简体中文

[下载 Windows x64 版（单个 EXE）](https://github.com/poplar0713/TRIMUI_SMART_PRO_MANAGER/releases/latest/download/TRIMUI-Manager.exe)，在电脑上管理 TRIMUI Smart Pro 的游戏和存档。

无需安装，也无需 Python。双击 `TRIMUI-Manager.exe`，在左下角的「한국어」菜单中选择「简体中文」。

### 1. 连接游戏机，查看剩余空间

- 退出游戏，用 USB 连接电脑并在游戏机上开启存储模式，或将 microSD 卡插入读卡器。应用会自动识别存储卡。
- 如果未识别或检测到多张卡，点击「选择驱动器」，选中存储卡的根目录。
- 左侧显示可用空间。在「游戏库」中可按游戏名或文件名搜索、按平台筛选。选择「从大到小」可优先查看占用空间较大的游戏。

![游戏封面和可用空间](docs/screenshots/zh-library.png)

<sub>截图中的游戏和路径仅为示例。</sub>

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

- 点击「添加游戏」，选择平台和游戏文件，可按需添加封面图片，然后点击「复制到游戏机」。
- 在「电脑备份」中按时间选中备份，点击「恢复游戏和存档」。如果原路径下的游戏文件与备份一致，也可选择「仅恢复存档」。替换存档前，应用会先把当前游戏备份到电脑。
- 传输期间请勿断开连接。完成后在 Windows 中安全弹出设备。如果游戏机上未显示更改，请刷新游戏列表。

<details>
<summary>查看截图 · 添加游戏</summary>

![添加游戏](docs/screenshots/zh-install.png)

</details>

<details>
<summary>查看截图 · 恢复游戏和存档</summary>

![恢复游戏和存档](docs/screenshots/zh-restore.png)

</details>

「使用指南」中收录的是韩文版 PDF，切换界面语言不会改变文档语言。

[↑ 返回顶部](#trimui-smart-pro-manager)

---

## 日本語

[Windows x64 版をダウンロード](https://github.com/poplar0713/TRIMUI_SMART_PRO_MANAGER/releases/latest/download/TRIMUI-Manager.exe)して、TRIMUI Smart Pro のゲームとセーブデータを PC で管理できます。

アプリのインストールも Python の準備も不要です。`TRIMUI-Manager.exe` をダブルクリックし、左下の「한국어」メニューから「日本語」を選びます。

### 1. 本体を接続して空き容量を確認する

- ゲームを終了し、本体を USB で PC に接続してストレージモードを有効にします。microSD カードをカードリーダーに挿しても自動で認識されます。
- カードが認識されない場合や複数のカードが見つかった場合は、「ドライブを選択」でカードのルートフォルダーを指定します。
- 空き容量は画面左側に表示されます。「ゲーム一覧」ではタイトルやファイル名で検索したり、機種で絞り込んだりできます。空きを増やしたいときは「容量が大きい順」が便利です。

![ゲームのカバーと空き容量](docs/screenshots/ja-library.png)

<sub>画面内のゲームとパスは表示例です。</sub>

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

- 「ゲームを追加」で機種とゲームファイルを選び、必要に応じてカバー画像を指定して「本体にコピー」をクリックします。
- 「PC バックアップ」で復元したい日時のバックアップを選び、「ゲームとセーブを復元」をクリックします。元の場所に同じゲームファイルがあれば「セーブのみ復元」も選べます。セーブデータを置き換える前に、本体にあるゲームとセーブデータが PC に自動でバックアップされます。
- 転送中は接続を切らず、完了後に Windows でドライブを安全に取り外してください。変更が反映されない場合は、本体でゲーム一覧を更新します。

<details>
<summary>画面を見る · ゲームの追加</summary>

![ゲームの追加](docs/screenshots/ja-install.png)

</details>

<details>
<summary>画面を見る · ゲームとセーブデータの復元</summary>

![ゲームとセーブデータの復元](docs/screenshots/ja-restore.png)

</details>

「使い方ガイド」の PDF は韓国語版です。表示言語を切り替えても、PDF の本文は韓国語のままです。

[↑ 先頭に戻る](#trimui-smart-pro-manager)

---

## Español

[Descarga TRIMUI Manager para Windows x64](https://github.com/poplar0713/TRIMUI_SMART_PRO_MANAGER/releases/latest/download/TRIMUI-Manager.exe) para gestionar los juegos y las partidas de tu Smart Pro desde el PC.

Ejecuta `TRIMUI-Manager.exe` directamente. No necesitas instalar la aplicación ni Python. Abre el menú **한국어** de la esquina inferior izquierda y elige **Español**.

### 1. Conecta tu Smart Pro

- Cierra el juego y activa el almacenamiento USB en la consola o inserta la tarjeta microSD en un lector. Si la aplicación no detecta la tarjeta, pulsa **Elegir unidad** y selecciona la carpeta raíz de la tarjeta que contiene `Roms` y `Emus`.
- Consulta el espacio libre en la barra lateral. En **Juegos**, busca por título o archivo, filtra por plataforma o elige **Mayor tamaño** para ver primero los juegos que más ocupan.

![Juegos con sus portadas y espacio disponible](docs/screenshots/es-library.png)

<sub>Los juegos y las rutas de las capturas son ejemplos.</sub>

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

- En **Juegos**, pulsa **Añadir juego** y elige la plataforma y la ROM. Si quieres, añade una portada. Pulsa **Copiar a la consola**.
- En **Copias en el PC**, selecciona una copia y pulsa **Restaurar juego y partidas**. Si la misma ROM sigue en su ubicación original, puedes elegir **Restaurar solo partidas**. Antes de sustituir una partida, la aplicación hace una copia del juego actual en el PC.
- Mantén la consola conectada hasta que termine la transferencia. Expulsa la unidad de forma segura en Windows y, si hace falta, actualiza la lista de juegos en la consola.

<details>
<summary>Ver captura · Añadir un juego</summary>

![Añadir un juego](docs/screenshots/es-install.png)

</details>

<details>
<summary>Ver captura · Restaurar un juego y sus partidas</summary>

![Restaurar un juego y sus partidas](docs/screenshots/es-restore.png)

</details>

**Guía de uso** abre el PDF incluido, que está en coreano.

[↑ Volver arriba](#trimui-smart-pro-manager)

---

[개발자 가이드 · Developer guide (한국어)](trimui/README.md)
