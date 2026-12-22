# Interactive Lesson Decks

교과서 PDF나 강의 자료로 수업용 PowerPoint를 만드는 Codex 스킬입니다. 시각 샘플부터 시작해 도해, 연속 애니메이션, 선택지 분기, 힌트와 재도전을 구성할 수 있습니다. 필요하면 같은 장면을 방향키로 진행하는 오프라인 HTML 발표본도 만듭니다.

## 사용 방법

- **스킬** — `plugins/interactive-lesson-decks/skills/interactive-lesson-decks` 폴더 또는 릴리스의 스킬 ZIP을 Codex 스킬 디렉터리에 설치한 뒤 `$interactive-lesson-decks`를 호출합니다.
- **플러그인** — 이 저장소를 Codex 플러그인 마켓플레이스로 추가한 뒤 **Interactive Lesson Decks**를 설치합니다. CLI에서 `codex plugin marketplace add 202611103/codex-skills`를 사용할 수 있습니다.
- **발표** — PowerPoint에서는 클릭 또는 Tab과 Enter를 사용합니다. 브라우저 발표본에서는 방향키와 Enter를 사용합니다.

별도 서비스 연결이나 매크로는 필요 없습니다. HTML 생성과 PPTX 링크 검증 스크립트는 Python 3.9 이상과 표준 라이브러리를 사용합니다. 수업에 사용할 자료와 템플릿, 디자인 참고 이미지는 작업할 때 별도로 제공하세요.

[스킬 지침](plugins/interactive-lesson-decks/skills/interactive-lesson-decks/SKILL.md) · [분기 및 검증 방식](plugins/interactive-lesson-decks/skills/interactive-lesson-decks/references/branching-delivery.md) · [Codex 플러그인 설치](https://developers.openai.com/plugins/build/plugins#add-a-marketplace-from-the-cli)

