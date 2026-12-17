# JUNS Flow Music

[한국어](#한국어) · [English](#english)

## 한국어

[보안](SECURITY.md) · [기여 방법](CONTRIBUTING.md)

곡을 들으며 가사 한 줄마다 시작 시각과 그림을 지정하고 세로 영상으로 저장할 수 있습니다.

![막차 예제 음원과 가사 세 줄을 불러온 가사 스튜디오와 세로 영상 미리보기](docs/screenshots/studio-ko.png)

<details>
<summary>가사별 시작 시각과 장면 설명 보기</summary>

![정류장, 강물, 하늘 장면을 각각 0초, 3초, 6초에 배치한 장면표](docs/screenshots/timing-ko.png)

</details>

### 알파 설치

아래 명령 중 사용하는 AI 앱에 맞는 한 줄만 실행하고 앱을 다시 시작하세요. npm 공개 전에는 아래 로컬 파일 설치 방법을 사용하세요.

```sh
codex mcp add juns-flow-music -- npx -y @zunstar/flow-music@alpha
claude mcp add --scope user juns-flow-music -- npx -y @zunstar/flow-music@alpha
```

### 실행 환경

2026-12-16 기준 [macOS 27](https://support.apple.com/en-us/109033)과 [Windows 11 26H2](https://learn.microsoft.com/en-us/windows/release-health/windows11-release-information) 클라이언트(빌드 26300)에서 실행합니다. 같은 계열의 패치 번호는 제한하지 않습니다. 26H1은 별도 계열입니다. 버전을 확인할 수 없으면 실행을 중단합니다. 같은 빌드 계열의 시험판은 이 검사로 구분할 수 없습니다.

새로 설치할 때는 Node.js 26 LTS의 최신 패치를 권장합니다. 기존 22·24 LTS도 사용할 수 있습니다. npm 실행기는 별도 Python 3.15 환경을 준비합니다. Windows ARM64에서는 x64 에뮬레이션을 사용하므로 실제 동작 확인이 필요합니다. 소스 실행은 정식 Python 3.11~3.15를 지원합니다. 개인 환경의 기본 Node와 Python 설정은 바꾸지 않습니다.

배포 전 공식 지원표와 대조해 platform.mjs, juns_platform.py, 소스 설치 스크립트와 테스트를 함께 갱신합니다. 지원 계열은 패키지에 고정되며 실행 중 인터넷으로 바뀌지 않습니다. 의존성을 변경할 때는 npm audit과 uv audit --locked를 실행한 후 잠금 파일과 실제 설치 결과를 확인합니다.

한 장면에서 출발해 훅을 쓰고, 리듬을 바꿔 들어 보고, 다음 테이크에 남길 소리를 고르는 로컬 MCP입니다. Google과 제휴하지 않은 독립 개발판입니다.

[제작 설계](STUDIO.md) · [막차를 놓쳐서 다행이야](examples/last-bus.md)

### 먼저 들어 보기

저장소 폴더에서 uv가 있다면 아래 명령으로 데모를 만듭니다. Chrome과 계정은 필요 없습니다.

```sh
uv run --locked juns_flow_music.py demo
```

출력된 WAV 두 개를 차례로 재생하세요. 100 BPM에서 멜로디와 킥은 그대로 두고 림만 바꿨습니다. 4번째 마디가 끝난 다음 어떤 버전에서 더 마음이 놓이는지 들어 보세요.

### 클론 없이 AI에 연결하기

Node.js 26 LTS(기존 22·24 LTS도 지원)과 로컬 tgz가 필요합니다. 로컬 파일을 쓰는 방법입니다. 아래 한 줄 중 사용하는 앱의 명령에서 경로를 실제 파일 위치로 바꾸세요. Windows 경로는 C:/Downloads/처럼 씁니다.

```sh
codex mcp add juns-flow-music -- npx -y --package="/path/zunstar-flow-music-0.1.0-alpha.6.tgz" juns-flow-music
```

```sh
claude mcp add --scope user juns-flow-music -- npx -y --package="/path/zunstar-flow-music-0.1.0-alpha.6.tgz" juns-flow-music
```

앱을 다시 시작하세요. 최초 실행 때 인터넷에서 음악 제작 환경을 내려받습니다. 설치가 오래 걸리면 위 명령에서 npx부터 마지막까지 복사하고 끝에 doctor를 붙여 먼저 실행하세요.
실행 환경은 ~/.juns-flow-music/runtime, 곡은 ~/.juns-flow-music/projects에 저장합니다. 소스 실행 시에는 저장소의 projects를 씁니다.

> studio_guide의 producer부터 읽어 줘. 막차를 놓쳐서 오히려 안도한 사람을 주인공으로 세 가지 음악 방향을 내고, 하나를 골라 8마디 두 버전으로 들려줘. 유료 생성 전에는 멈춰 줘.

### Flow Music 사용하기

Chrome 연결에는 JUNS Browser를 한 번 설치하세요.
[공식 화면](https://flowmusic.google/)에서 직접 로그인하고 JUNS Browser 아이콘으로 탭 하나를 연결합니다. 다시 누르면 해제합니다.
연결 중 선택한 화면의 요소 이름이 AI에 전달되며 로컬 사용자 권한을 가진 프로그램이 통신할 수 있습니다. 승인한 생성 범위와 간격은 스킬이 안내합니다. 코드가 크레딧을 차단하지는 않습니다.

### 도구와 제한

studio_guide에 producer, dig, writing, arrange, flow, listen을 전달하면 해당 작업 지침을 읽습니다.
start_song으로 시작하고 song_status로 이어가세요. add_reference는 AI가 찾은 자료를 기록합니다. 검색 기능은 호스트 AI가 제공합니다.
sketch 예시는 bpm 100, notes [[0,69],[0.75,72],[1.5,76],[2.75,74],[3.5,72]], roots [38,34,41,36]입니다.
plan_take는 4/4 기준 구간별 시간과 A/B 프롬프트를 만듭니다.
audition은 Downloads의 지정한 파일을 최대 20초로 잘라 듣기용 사본을 만들며 원본은 별도로 보관하세요.
기본 연주기는 리듬 선택용입니다. 보컬 합성은 포함하지 않습니다. 실제 Chrome 입력과 유료 생성, Windows 실기기 실행은 검증 전입니다.

### 가사 스튜디오

studio.html을 Chrome으로 열고 음원을 선택합니다. 원하는 구간과 가사를 입력하고 가사로 장면 나누기를 누릅니다. 구간 듣기로 재생하면서 다음 가사가 시작될 때마다 시작 찍기를 누릅니다.
장면표를 저장하고 AI에게 scenes.json과 함께 studio_guide의 visual 지침으로 가사별 그림을 만들어 달라고 요청합니다. 각 줄에 그림을 넣고 영상을 저장합니다. 브라우저 지원에 따라 MP4 또는 WebM을 실시간 녹화합니다. 장면표에는 원본 음원과 그림이 들어 있지 않습니다.
음높이는 한 음이 뚜렷할 때의 추정치입니다. 음정 보정, 비브라토 효과, 자동 가사 인식, 유튜브 직접 게시는 지원하지 않습니다.

### 독립 설치

이 패키지는 개인용 Capture 앱이나 기존 MCP 설정을 가져오지 않습니다. 패키지 이름은 `@zunstar/flow-music`이며 현재 로컬 배포용입니다. 브라우저 없이도 로컬 제작과 데모가 동작합니다.

### 공통 브라우저 연결

JUNS Browser가 Chrome 연결을 담당합니다. 영상과 음악 제작 앱은 별도 확장을 설치하거나 등록하지 않습니다. 처음 한 번만 사용하는 AI 앱에 맞는 명령을 실행하세요. 파일 경로는 실제 로컬 배포 파일 위치로 바꿉니다.

```sh
codex mcp add juns-browser -- npx -y --package="/path/zunstar-browser-0.1.0-alpha.2.tgz" juns-browser
claude mcp add --scope user juns-browser -- npx -y --package="/path/zunstar-browser-0.1.0-alpha.2.tgz" juns-browser
```

앱을 다시 시작한 뒤 Chrome의 chrome://extensions에서 개발자 모드를 켜고 압축해제된 확장 프로그램 로드로 홈 폴더의 `.juns-browser/runtime/packages/extension`을 선택합니다. 사용하려는 HTTPS 탭에서 JUNS Browser 아이콘을 눌러 ON을 확인합니다. 같은 제품의 탭은 하나만 승인하세요. 아이콘을 다시 누르거나 주소가 바뀌면 해제됩니다. 기존 개별 확장은 자동 이전하지 않습니다. AI 앱에 JUNS Browser가 연결돼 있어도 Chrome 탭 승인은 별도입니다.

---

## English

[한국어](#한국어) · [Security](SECURITY.md) · [Contributing](CONTRIBUTING.md)

Write a hook, compare two rhythm sketches and plan lyric visuals locally. Open studio.html to time lyrics and select images. Google Flow Music is optional. This project is independent of Google.

![The lyric studio with the Last Bus audio sketch, English lyrics and a vertical preview](docs/screenshots/studio-en.png)

The studio controls are currently in Korean. This example uses English lyrics and scene descriptions.

<details>
<summary>View the scene timings and descriptions</summary>

![Three lyric cues paired with a bus stop, a river and the sky at 0, 3 and 6 seconds](docs/screenshots/timing-en.png)

</details>

### Alpha quick start

Requires macOS 27 or Windows 11 26H2 (build 26300). Windows desktop testing is pending. Use Node 26 LTS or an existing Node 22 or 24 LTS. The first run downloads a managed Python environment into your home directory. No repository clone is needed for the npm alpha.

```sh
npx -y @zunstar/flow-music@alpha doctor
```

Choose one client, then restart it.

```sh
codex mcp add juns-flow-music -- npx -y @zunstar/flow-music@alpha
claude mcp add --scope user juns-flow-music -- npx -y @zunstar/flow-music@alpha
```

For other local stdio clients, use command `npx` and arguments `["-y", "@zunstar/flow-music@alpha"]`. If the alpha is not yet available, run `npm pack --ignore-scripts` in a source checkout and replace `npx -y @zunstar/flow-music@alpha` with `npx -y --package="/absolute/path/zunstar-flow-music-0.1.0-alpha.6.tgz" juns-flow-music`.

### Try a local demo

```sh
npx -y @zunstar/flow-music@alpha demo
```

The demo creates two WAV sketches. Start with `studio_guide` and `start_song`. Projects stay in `~/.juns-flow-music/projects`. Keep a backup before removing your runtime.

### Optional browser access

Install [JUNS Browser](https://github.com/zunstar/juns-browser) once for both apps. Open the service in Chrome and click the JUNS Browser icon on one tab per service. Click again to revoke. Local editing works without Chrome. Never share sensitive tabs. Your AI provider may receive tool results. Confirm credit usage before generating content.
