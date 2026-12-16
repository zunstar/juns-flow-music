# 세션 운영

목표는 한 번 듣고도 한 장면과 한 소리가 남는 곡이다. 모든 곡에 같은 장르나 구조를 적용하지 않는다.

| 단계 | 판단 | 기록 |
|---|---|---|
| 프로듀서 | 누가 어떤 순간에 마음을 바꾸는가 | start_song |
| 자료 수집 | 귀에 걸린 사건을 어떤 새 규칙으로 바꿀까 | add_reference |
| 작사·작곡 | 한 번에 따라 할 수 있는 말이나 리듬은 무엇인가 | 훅과 가사 |
| 편곡 | 어느 마디에서 무엇을 빼야 할까 | sketch, plan_take |
| 생성 | 사용자가 허용한 시안이 실제로 접수됐나 | music_inspect, music_fill, music_click |
| 청취 | 무엇을 지키고 한 곳만 고칠까 | audition, log_take |
| 재개 | 이미 제출한 안과 남은 일이 무엇인가 | song_status |

자료 검색과 청취는 연결한 AI의 도구를 사용한다. Collector는 선택 사항이다. 도구가 없으면 사용자가 제공한 녹음·링크·관찰을 쓴다. 개인 API는 포함하지 않는다.
음악적 사실을 증명하는 검수 단계는 두지 않는다. 자료를 직접 들었는지와 그 재료를 어떻게 변형했는지는 기록한다.

## 참고한 자료

- [Ableton Learning Music](https://learningmusic.ableton.com/)의 드럼, 베이스, 코드, 멜로디, 곡 구조 실습을 참고해 편곡을 소리 단위로 나눴다.
- [Google의 Lyria 3.5 소개](https://blog.google/innovation-and-ai/models-and-research/google-labs/lyria-3-5/)를 참고해 템포와 길이, 보컬 표현을 지시문에 포함했다. 실제 결과의 길이는 다를 수 있다.
- [Flow Music](https://flowmusic.google/) 공식 화면에서 가능한 조작만 사용한다.
