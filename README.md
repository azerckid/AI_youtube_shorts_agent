# YouTube Shorts Maker Agent 🎬

**YouTube Shorts Maker**는 주제만 입력하면 대본 작성부터 이미지 생성, 더빙, 영상 편집까지 자동으로 수행하여 YouTube Shorts 영상을 만들어주는 AI 에이전트입니다.

Google Gen AI Agent Development Kit (ADK)를 기반으로 구축되었으며, Gemini 2.5 Flash 모델과 OpenAI의 DALL-E 3, TTS 모델을 활용합니다.

## ✨ 주요 기능

*   **📝 콘텐츠 기획 (Content Planner):** 주제에 맞춰 숏폼에 최적화된 대본과 장면별 시각적 묘사를 생성합니다.
*   **🎨 이미지 생성 (Image Generator):** 각 장면에 어울리는 고품질 세로형(9:16) 이미지를 생성합니다.
*   **🎙️ 음성 생성 (Voice Generator):** 대본을 자연스러운 AI 성우의 목소리로 변환합니다.
*   **🎬 영상 조립 (Video Assembler):** 생성된 이미지와 오디오를 FFmpeg를 사용하여 하나의 MP4 영상으로 합칩니다.
*   **🛡️ 안전 장치 (Guardrails):** 부적절한 입력(예: 'hummus')을 필터링하는 예제 콜백이 구현되어 있습니다.

## 🛠️ 사전 요구 사항

*   **Python 3.12+**
*   **FFmpeg**: 영상 처리를 위해 필수입니다.
    *   Mac: `brew install ffmpeg`
*   **API Keys**: `.env` 파일에 다음 키가 설정되어 있어야 합니다.
    *   `GEMINI_API_KEY`
    *   `OPENAI_API_KEY`

## 🚀 설치 방법

이 프로젝트는 `uv`를 사용하여 패키지를 관리합니다.

```bash
# 프로젝트 클론 및 이동
git clone <repository-url>
cd 9_youtube-shorts-maker

# 의존성 설치
uv sync
```

## 💻 사용 방법

### 1. Web UI (권장)

가장 편리하게 에이전트와 대화하고 결과를 확인할 수 있는 방법입니다.

```bash
adk web
```
*   브라우저가 열리면 채팅창에 "커피의 역사에 대한 쇼츠 만들어줘"와 같이 입력하세요.
*   작업이 완료되면 채팅창에 **영상 다운로드 링크**가 나타납니다.

### 2. CLI (터미널 모드)

터미널에서 직접 에이전트와 대화하고 싶다면 다음 명령어를 사용하세요.

```bash
uv run python main.py
```

### 3. 수동 생성 (디버깅/복구용)

에이전트 대화 과정을 건너뛰고, 즉시 영상을 생성하고 싶거나 오류 발생 시 복구하고 싶다면 이 유틸리티를 사용하세요.

```bash
uv run python manual_generation.py
```
*   이 스크립트는 미리 정의된 시나리오(커피의 역사)로 영상을 즉시 생성하여 프로젝트 루트에 `final_video.mp4`로 저장합니다.
*   이미 생성된 이미지/오디오가 있다면 재사용하여 속도가 빠릅니다.

## 📂 프로젝트 구조

```
9_youtube-shorts-maker/
├── main.py                 # CLI 진입점
├── manual_generation.py    # 수동 생성 유틸리티
├── youtube_shorts_maker/
│   ├── agent.py            # 메인 에이전트 (ShortsProducerAgent) 정의
│   └── sub_agents/
│       ├── content_planner/ # 기획 에이전트
│       ├── asset_generator/ # 자산 생성 (이미지/오디오) 에이전트
│       └── video_assembler/ # 영상 조립 에이전트 (FFmpeg 도구 포함)
├── final_video.mp4         # 생성된 결과물 (로컬 저장 시)
└── .env                    # 환경 변수 설정
```

## ⚠️ 주의 사항

*   **비용:** OpenAI DALL-E 3 및 TTS API 사용 시 비용이 발생할 수 있습니다.
*   **시간:** 영상 생성(특히 이미지 5장 생성)에는 약 2~5분의 시간이 소요될 수 있습니다.
