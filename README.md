# 📝 스마트 Todo List & 자동 일일 이월 (Daily Rollover) 시스템

어디서든 실행할 수 있는 데스크톱 Todo List 관리 프로그램입니다.
**하루가 지나면 해결하지 못한 미완료 할 일이 자동으로 다음날(오늘)로 이월**되며, PyInstaller를 통해 단일 `.exe` 실행 파일로 패키징할 수 있습니다.

---

## ✨ 핵심 기능

1. **자동 하루 지남(이월) 처리 (Daily Task Rollover)**
   - 하루가 지나 앱을 실행하거나 날짜가 바뀌면, 해결하지 못한 미완료 할 일(`status == pending`)을 **자동으로 오늘 날짜로 이월**합니다.
   - 몇 일 동안 이월되었는지 알 수 있는 **`🔄 N일 이월됨` 뱃지**가 표시됩니다.
   - 상단 알림 배너를 통해 이월된 할 일 개수를 즉시 확인할 수 있습니다.

2. **할 일 관리 (CRUD & 필터)**
   - 할 일 추가, 수정, 삭제, 완료 체크
   - 카테고리(업무, 개인, 공부, 기타) 및 우선순위(높음, 보통, 낮음) 지정
   - 탭 필터: `오늘 할 일`, `🔄 이월된 항목`, `미완료`, `완료됨`, `전체`
   - 검색 및 카테고리별 실시간 필터링
   - 오늘의 달성률(%) 프로그레스 바

3. **테스트/검증용 시뮬레이터**
   - 상단의 **`⚡ 다음날로 시뮬레이션`** 버튼을 클릭하면 미완료 항목의 마감일을 어제로 변경하여 **하루가 지난 후의 자동 이월 동작을 즉시 테스트**해볼 수 있습니다.

4. **단일 실행 파일 (.exe) 패키징**
   - 별도의 설치 과정 없이 실행 파일 하나로 어디서나 사용 가능합니다.
   - 데이터는 실행 파일과 동일한 위치에 `todos.json`으로 자동 저장되어 이식성이 높습니다.

---

## 🚀 사용법 및 빌드 방법

### 1. 파이썬으로 직접 실행하기
```bash
python3 app.py
```

### 2. Windows에서 `.exe` 실행 파일 만들기
1. `build_win.bat` 파일만 더블 클릭하세요.
2. 빌드가 완성되면 `dist` 폴더 안에 **`TodoListApp.exe`** 파일이 생성됩니다.
3. 생성된 `TodoListApp.exe` 파일만 원하는 곳(바탕화면, USB 등)에 복사하여 어디서든 실행할 수 있습니다.

### 3. 파이썬 명령어로 빌드하기
```bash
python3 build.py
```

---

## 📁 프로젝트 파일 구조

- [app.py](file:///Users/juan/Desktop/todolist/app.py) : 모던 Tkinter GUI 애플리케이션 메인
- [todo_manager.py](file:///Users/juan/Desktop/todolist/todo_manager.py) : 할 일 관리 및 이월(Rollover) 핵심 비즈니스 로직
- [test_todo.py](file:///Users/juan/Desktop/todolist/test_todo.py) : 자동 이월 및 통계 로직 단위 테스트
- [build.py](file:///Users/juan/Desktop/todolist/build.py) : PyInstaller 파이썬 자동 빌드 스크립트
- [build_win.bat](file:///Users/juan/Desktop/todolist/build_win.bat) : Windows 1-클릭 .exe 빌드 배치 파일
- [requirements.txt](file:///Users/juan/Desktop/todolist/requirements.txt) : 빌드 의존성 파일
