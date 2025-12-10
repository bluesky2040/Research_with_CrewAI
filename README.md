# 리서치 에이전트 프로젝트

이 프로젝트는 [CrewAI](https://crewai.com)로 구동되는 리서치 에이전트를 구현합니다. 멀티 에이전트 AI 시스템을 활용하여 특정 주제에 대한 포괄적인 연구와 전문적인 보고서를 자동으로 생성합니다. 두 개의 AI 에이전트(연구원과 분석가)가 협업하여 웹 검색부터 보고서 작성까지 전체 연구 프로세스를 수행합니다.

## 주요 특징

- **자동화된 연구**: SerperDevTool을 활용한 실시간 웹 검색
- **한국어 완벽 지원**: 모든 에이전트와 출력이 자연스러운 한국어로 작동
- **전문적인 보고서**: 구조화되고 체계적인 분석 보고서 자동 생성
- **커스터마이징 가능**: 에이전트, 작업, LLM 모델을 자유롭게 설정

## 시스템 구성

### 에이전트

1. **연구 전문가 (Researcher)**
   - 역할: 선임 연구 전문가로서 포괄적인 정보 수집
   - 도구: SerperDevTool (웹 검색)
   - LLM: OpenAI GPT-4o (설정 가능)
   - 출력: 한국어 연구 자료

2. **보고 분석가 (Reporting Analyst)**
   - 역할: 데이터 분석 및 전문 보고서 작성
   - LLM: OpenAI GPT-4o (설정 가능)
   - 출력: 한국어 분석 보고서

### 작업 흐름

1. **조사 작업 (research_task)**: 주제에 대한 철저한 조사 수행
   - 핵심 개념 및 정의
   - 역사적 발전 및 최근 동향
   - 주요 과제 및 기회
   - 응용 분야 및 사례 연구
   - 향후 전망

2. **보고서 작성 (reporting_task)**: 조사 결과를 전문 보고서로 변환
   - 요약 (Executive Summary)
   - 상세 분석 및 통찰력
   - 권장사항
   - 출력 위치: `output/report.md`

## 설치 및 설정

### 1. 필수 요구사항

- Python >=3.10 <3.14
- OpenAI API 키 또는 다른 LLM API 키
- Serper API 키 (웹 검색용)

### 2. 설치

```bash
# UV 설치 (아직 설치하지 않은 경우)
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"

# uv에서 관리하는 Python 설치
uv python install 3.12

# CrewAI CLI 설치
uv tool install crewai

# 프로젝트 생성
crewai create crew research

# 프로젝트 디렉토리로 이동
cd research

# 프로젝트가 사용할 Python 버전 고정
uv python pin 3.12

# 의존성 설치
crewai install
```

### 3. 환경 변수 설정

프로젝트 루트에 `.env` 파일을 생성하고 다음 내용을 추가하세요:

```env
OPENAI_API_KEY=your_openai_api_key_here
SERPER_API_KEY=your_serper_api_key_here
```

**API 키 발급 방법:**
- OpenAI API: https://platform.openai.com/api-keys
- Serper API: https://serper.dev/ (무료 티어 제공)

### 4. 프로젝트 구조

```
research/
├── src/
│   └── research/
│       ├── config/
│       │   ├── agents.yaml      # 에이전트 설정 (한국어)
│       │   └── tasks.yaml       # 작업 설정 (한국어)
│       ├── crew.py              # Crew 클래스 정의
│       ├── main.py              # 실행 진입점
│       └── tools/
│           └── custom_tool.py   # 커스텀 도구 (선택사항)
├── output/                      # 보고서 출력 디렉토리
├── knowledge/                   # 지식 베이스 (선택사항)
├── .env                         # 환경 변수
└── README.md
```

## 사용 방법

### 기본 실행

```bash
crewai run
```

이 명령은 기본 주제 'AI LLMs'에 대한 연구를 수행하고 `output/report.md` 파일을 생성합니다.

### 주제 변경

`src/research/main.py` 파일의 `run()` 함수에서 주제를 변경할 수 있습니다:

```python
inputs = {
    'topic': '원하는 연구 주제',  # 예: '양자 컴퓨팅', '기후 변화', '블록체인 기술' 등
    'current_year': str(datetime.now().year)
}
```

### LLM 모델 변경

`src/research/config/agents.yaml` 파일에서 각 에이전트의 LLM 모델을 변경할 수 있습니다:

```yaml
researcher:
  llm: openai/gpt-4o  # 또는 google/gemini-2.0-flash, anthropic/claude-3-5-sonnet 등
```

## 커스터마이징 가이드

### 에이전트 수정

`src/research/config/agents.yaml` 파일을 수정하여:
- 에이전트의 역할과 목표 변경
- 배경 스토리 커스터마이징
- 사용할 LLM 모델 선택

### 작업 수정

`src/research/config/tasks.yaml` 파일을 수정하여:
- 작업 설명 및 요구사항 변경
- 예상 출력 형식 조정
- 작업 간 의존성 설정
- 출력 파일 경로 변경

### 도구 추가

`src/research/crew.py` 파일에서 에이전트에 추가 도구를 장착할 수 있습니다:

```python
from crewai_tools import FileReadTool, WebsiteSearchTool

@agent
def researcher(self) -> Agent:
    return Agent(
        config=self.agents_config['researcher'],
        verbose=True,
        tools=[
            SerperDevTool(),
            FileReadTool(),
            WebsiteSearchTool()
        ]
    )
```

## 고급 기능

### 훈련 모드

Crew를 훈련시켜 성능을 향상시킬 수 있습니다:

```bash
crewai train <반복횟수> <훈련파일명>
```

### 테스트 모드

Crew의 성능을 평가할 수 있습니다:

```bash
crewai test <반복횟수> <평가LLM>
```

### 재실행 모드

특정 작업부터 다시 실행할 수 있습니다:

```bash
crewai replay <작업ID>
```

## 출력 예시

실행 후 `output/report.md` 파일에 다음과 같은 형식의 보고서가 생성됩니다:

```markdown
# AI LLMs 연구 보고서

## 요약
...

## 1. 핵심 개념 및 정의
...

## 2. 역사적 발전 및 최근 동향
...

## 3. 주요 과제 및 기회
...

## 4. 응용 분야 및 사례 연구
...

## 5. 향후 전망
...

## 결론 및 권장사항
...
```

## 문제 해결

### API 키 오류
- `.env` 파일이 프로젝트 루트에 있는지 확인
- API 키가 올바르게 입력되었는지 확인
- API 키에 사용 가능한 크레딧이 있는지 확인

### 출력이 영어로 나올 경우
- `agents.yaml`과 `tasks.yaml`의 프롬프트에 한국어 출력 지시가 포함되어 있는지 확인
- 각 에이전트의 `role`, `goal`, `backstory`에 한국어 작성 지시가 명시되어 있는지 확인

### 웹 검색 실패
- SERPER_API_KEY가 제대로 설정되었는지 확인
- Serper API 크레딧이 남아있는지 확인

## 지원 및 커뮤니티

CrewAI 및 이 프로젝트에 대한 지원이 필요하시면:
- **공식 문서**: https://docs.crewai.com
- **GitHub 저장소**: https://github.com/joaomdmoura/crewai
- **Discord 커뮤니티**: https://discord.com/invite/X4JWnZnxPb
- **문서 챗봇**: https://chatg.pt/DWjSBZn

## 라이선스

이 프로젝트는 CrewAI 프레임워크를 기반으로 하며, MIT 라이선스를 따릅니다.

---

**CrewAI의 강력한 멀티 에이전트 시스템으로 연구 프로세스를 자동화하고 생산성을 극대화하세요!** 🚀
