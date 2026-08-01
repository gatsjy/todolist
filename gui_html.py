HTML_CONTENT = """<!DOCTYPE html>
<html lang="ko">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>스마트 Todo List & 자동 이월</title>
  <!-- Google Fonts: Plus Jakarta Sans & Pretendard -->
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">
  <script src="https://cdn.tailwindcss.com"></script>
  <!-- Lucide Icons -->
  <script src="https://unpkg.com/lucide@latest"></script>
  <script>
    tailwind.config = {
      darkMode: 'class',
      theme: {
        extend: {
          fontFamily: {
            sans: ['Plus Jakarta Sans', 'Pretendard', 'sans-serif'],
          },
          colors: {
            glass: {
              card: 'rgba(30, 41, 59, 0.65)',
              border: 'rgba(255, 255, 255, 0.08)',
              hover: 'rgba(51, 65, 85, 0.75)',
            }
          }
        }
      }
    }
  </script>
  <style>
    body {
      background: radial-gradient(circle at 15% 15%, rgba(59, 130, 246, 0.15), transparent 40%),
                  radial-gradient(circle at 85% 85%, rgba(139, 92, 246, 0.15), transparent 40%),
                  #0f172a;
      background-attachment: fixed;
      user-select: none;
    }
    
    .glass-box {
      background: rgba(30, 41, 59, 0.6);
      backdrop-filter: blur(16px);
      -webkit-backdrop-filter: blur(16px);
      border: 1px solid rgba(255, 255, 255, 0.08);
      box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.37);
    }
    
    .glass-input {
      background: rgba(15, 23, 42, 0.6);
      border: 1px solid rgba(255, 255, 255, 0.1);
      backdrop-filter: blur(8px);
    }
    
    .glass-input:focus {
      border-color: #60a5fa;
      outline: none;
      box-shadow: 0 0 15px rgba(96, 165, 250, 0.3);
    }

    .pulse-glow {
      box-shadow: 0 0 12px rgba(249, 115, 22, 0.4);
      animation: pulseGlow 2s infinite alternate;
    }
    
    @keyframes pulseGlow {
      from { box-shadow: 0 0 8px rgba(249, 115, 22, 0.3); }
      to { box-shadow: 0 0 18px rgba(249, 115, 22, 0.7); }
    }

    /* 커스텀 스크롤바 */
    ::-webkit-scrollbar {
      width: 6px;
    }
    ::-webkit-scrollbar-track {
      background: transparent;
    }
    ::-webkit-scrollbar-thumb {
      background: rgba(255, 255, 255, 0.15);
      border-radius: 9999px;
    }
    ::-webkit-scrollbar-thumb:hover {
      background: rgba(255, 255, 255, 0.3);
    }
  </style>
</head>
<body class="text-slate-100 min-h-screen font-sans p-4 md:p-8">

  <div class="max-w-4xl mx-auto space-y-6">

    <!-- 상단 헤더 -->
    <header class="glass-box rounded-2xl p-6 flex flex-col sm:flex-row items-center justify-between gap-4">
      <div class="flex items-center gap-3">
        <div class="w-12 h-12 rounded-xl bg-gradient-to-tr from-blue-600 to-indigo-500 flex items-center justify-center shadow-lg shadow-blue-500/30">
          <i data-lucide="check-square" class="w-6 h-6 text-white"></i>
        </div>
        <div>
          <h1 class="text-2xl font-extrabold bg-clip-text text-transparent bg-gradient-to-r from-blue-400 via-indigo-300 to-purple-400">
            스마트 Todo List
          </h1>
          <p class="text-xs text-slate-400 flex items-center gap-1 mt-0.5">
            <i data-lucide="sparkles" class="w-3.5 h-3.5 text-amber-400"></i>
            자동 일일 이월 (Daily Rollover) 시스템
          </p>
        </div>
      </div>

      <div class="flex items-center gap-3">
        <div class="text-right hidden sm:block">
          <div id="current-date-text" class="text-sm font-semibold text-slate-200">2026년 8월 1일</div>
          <div class="text-xs text-slate-400">오늘의 할 일 리스트</div>
        </div>

        <button onclick="simulateNextDay()" class="px-3.5 py-2 rounded-xl bg-purple-600/30 hover:bg-purple-600/50 border border-purple-500/40 text-purple-200 text-xs font-semibold flex items-center gap-1.5 transition-all shadow-lg hover:shadow-purple-500/20 active:scale-95">
          <i data-lucide="zap" class="w-4 h-4 text-purple-300"></i>
          다음날로 시뮬레이션
        </button>
      </div>
    </header>

    <!-- 이월 발생 알림 배너 -->
    <div id="rollover-banner" class="hidden glass-box rounded-2xl p-4 border-l-4 border-l-orange-500 bg-orange-950/20 flex items-center justify-between">
      <div class="flex items-center gap-3">
        <div class="w-9 h-9 rounded-lg bg-orange-500/20 flex items-center justify-center text-orange-400">
          <i data-lucide="repeat" class="w-5 h-5"></i>
        </div>
        <div>
          <div id="banner-text" class="text-sm font-bold text-orange-200">어제 미해결 항목 0개가 오늘 날짜로 이월되었습니다!</div>
          <div class="text-xs text-orange-300/70">해결하지 못한 할 일도 놓치지 않고 계속 관리할 수 있습니다.</div>
        </div>
      </div>
      <button onclick="closeBanner()" class="text-slate-400 hover:text-slate-200 p-1">
        <i data-lucide="x" class="w-5 h-5"></i>
      </button>
    </div>

    <!-- 대시보드 통계 카드 및 원형 프로그레스 -->
    <div class="grid grid-cols-1 md:grid-cols-3 gap-4">
      
      <!-- 원형 진척도 링 -->
      <div class="glass-box rounded-2xl p-5 flex items-center gap-5 md:col-span-1">
        <div class="relative w-20 h-20 flex-shrink-0 flex items-center justify-center">
          <svg class="w-full h-full transform -rotate-90" viewBox="0 0 36 36">
            <path class="text-slate-700/60" stroke-width="3.5" stroke="currentColor" fill="none" d="M18 2.0845 a 15.9155 15.9155 0 0 1 0 31.831 a 15.9155 15.9155 0 0 1 0 -31.831" />
            <path id="progress-ring" class="text-blue-500 transition-all duration-700 ease-out" stroke-dasharray="0, 100" stroke-linecap="round" stroke-width="3.5" stroke="currentColor" fill="none" d="M18 2.0845 a 15.9155 15.9155 0 0 1 0 31.831 a 15.9155 15.9155 0 0 1 0 -31.831" />
          </svg>
          <span id="progress-pct-text" class="absolute text-base font-extrabold text-white">0%</span>
        </div>
        <div>
          <div class="text-xs font-medium text-slate-400">오늘 달성도</div>
          <div id="progress-ratio-text" class="text-lg font-bold text-slate-100 mt-0.5">0 / 0 완료</div>
          <div class="text-xs text-blue-400 mt-1 flex items-center gap-1">
            <i data-lucide="trending-up" class="w-3.5 h-3.5"></i>
            목표를 향해 나아가세요!
          </div>
        </div>
      </div>

      <!-- 요약 수치 카드 2개 -->
      <div class="glass-box rounded-2xl p-5 flex items-center justify-between md:col-span-2 grid grid-cols-3 gap-4 text-center">
        <div class="space-y-1">
          <div class="text-xs text-slate-400">오늘 할 일</div>
          <div id="stat-total-today" class="text-2xl font-extrabold text-slate-100">0</div>
          <div class="text-[10px] text-slate-500">Today's Tasks</div>
        </div>
        <div class="space-y-1 border-x border-slate-700/50">
          <div class="text-xs text-slate-400">이월된 항목</div>
          <div id="stat-rolled-over" class="text-2xl font-extrabold text-orange-400">0</div>
          <div class="text-[10px] text-orange-400/60">Rolled Over</div>
        </div>
        <div class="space-y-1">
          <div class="text-xs text-slate-400">미완료 총계</div>
          <div id="stat-pending" class="text-2xl font-extrabold text-indigo-400">0</div>
          <div class="text-[10px] text-indigo-400/60">Total Pending</div>
        </div>
      </div>

    </div>

    <!-- 필터 및 컨트롤 바 -->
    <div class="space-y-4">
      <div class="flex flex-wrap items-center justify-between gap-3">
        <!-- 탭 버튼 목록 -->
        <div class="flex items-center gap-1.5 p-1 bg-slate-900/60 rounded-xl border border-slate-800">
          <button onclick="setFilter('today')" id="tab-today" class="tab-btn px-3.5 py-1.5 rounded-lg text-xs font-semibold transition-all">오늘 할 일</button>
          <button onclick="setFilter('rollover')" id="tab-rollover" class="tab-btn px-3.5 py-1.5 rounded-lg text-xs font-semibold transition-all">🔄 이월 항목</button>
          <button onclick="setFilter('pending')" id="tab-pending" class="tab-btn px-3.5 py-1.5 rounded-lg text-xs font-semibold transition-all">미완료</button>
          <button onclick="setFilter('completed')" id="tab-completed" class="tab-btn px-3.5 py-1.5 rounded-lg text-xs font-semibold transition-all">완료됨</button>
          <button onclick="setFilter('all')" id="tab-all" class="tab-btn px-3.5 py-1.5 rounded-lg text-xs font-semibold transition-all">전체</button>
        </div>

        <!-- 추가 버튼 -->
        <button onclick="openModal()" class="px-4 py-2 rounded-xl bg-gradient-to-r from-blue-600 to-indigo-600 hover:from-blue-500 hover:to-indigo-500 text-white text-xs font-bold shadow-lg shadow-blue-500/25 flex items-center gap-2 transition-all active:scale-95">
          <i data-lucide="plus" class="w-4 h-4"></i>
          새 할 일 추가
        </button>
      </div>

      <!-- 상세 검색 및 카테고리 필터 -->
      <div class="glass-box rounded-xl p-3 flex flex-col sm:flex-row items-center gap-3">
        <div class="flex items-center gap-2 w-full sm:w-auto">
          <span class="text-xs text-slate-400 whitespace-nowrap">카테고리:</span>
          <select id="cat-filter" onchange="onCategoryChange()" class="glass-input rounded-lg text-xs text-slate-200 px-3 py-1.5 w-full sm:w-32">
            <option value="전체">전체 카테고리</option>
            <option value="일반">일반</option>
            <option value="업무">업무</option>
            <option value="개인">개인</option>
            <option value="공부">공부</option>
            <option value="기타">기타</option>
          </select>
        </div>

        <div class="relative w-full">
          <i data-lucide="search" class="w-4 h-4 text-slate-400 absolute left-3 top-1/2 -translate-y-1/2"></i>
          <input id="search-input" type="text" oninput="onSearchInput()" placeholder="검색어를 입력하세요..." class="glass-input rounded-lg text-xs text-slate-200 pl-9 pr-3 py-1.5 w-full">
        </div>
      </div>
    </div>

    <!-- 할 일 카드 목록 영역 -->
    <div id="task-list" class="space-y-3 pb-8">
      <!-- JavaScript로 동적 생성됨 -->
    </div>

  </div>

  <!-- 할 일 추가/수정 모달 -->
  <div id="task-modal" class="fixed inset-0 bg-slate-950/80 backdrop-blur-md flex items-center justify-center p-4 z-50 hidden">
    <div class="glass-box rounded-2xl max-w-md w-full p-6 space-y-5 border border-slate-700/60 shadow-2xl">
      <div class="flex items-center justify-between">
        <h3 id="modal-title" class="text-lg font-bold text-slate-100">새 할 일 추가</h3>
        <button onclick="closeModal()" class="text-slate-400 hover:text-slate-200">
          <i data-lucide="x" class="w-5 h-5"></i>
        </button>
      </div>

      <input type="hidden" id="modal-task-id">

      <div class="space-y-4">
        <div>
          <label class="block text-xs font-semibold text-slate-300 mb-1">할 일 제목 *</label>
          <input id="modal-title-input" type="text" placeholder="예: 3분기 분기 보고서 제출" class="glass-input rounded-xl w-full px-3.5 py-2 text-sm text-slate-100">
        </div>

        <div class="grid grid-cols-2 gap-3">
          <div>
            <label class="block text-xs font-semibold text-slate-300 mb-1">카테고리</label>
            <select id="modal-cat-input" class="glass-input rounded-xl w-full px-3 py-2 text-xs text-slate-200">
              <option value="일반">일반</option>
              <option value="업무">업무</option>
              <option value="개인">개인</option>
              <option value="공부">공부</option>
              <option value="기타">기타</option>
            </select>
          </div>
          <div>
            <label class="block text-xs font-semibold text-slate-300 mb-1">우선순위</label>
            <select id="modal-prio-input" class="glass-input rounded-xl w-full px-3 py-2 text-xs text-slate-200">
              <option value="높음">🔴 높음</option>
              <option value="보통" selected>🟡 보통</option>
              <option value="낮음">🟢 낮음</option>
            </select>
          </div>
        </div>

        <div>
          <label class="block text-xs font-semibold text-slate-300 mb-1">마감일 (YYYY-MM-DD)</label>
          <input id="modal-date-input" type="date" class="glass-input rounded-xl w-full px-3.5 py-2 text-xs text-slate-200">
        </div>
      </div>

      <div class="flex items-center gap-3 pt-2">
        <button onclick="closeModal()" class="flex-1 py-2.5 rounded-xl bg-slate-800 hover:bg-slate-700 text-slate-300 text-xs font-semibold transition-all">취소</button>
        <button onclick="saveTask()" class="flex-1 py-2.5 rounded-xl bg-gradient-to-r from-blue-600 to-indigo-600 hover:from-blue-500 hover:to-indigo-500 text-white text-xs font-bold shadow-lg shadow-blue-500/30 transition-all">저장하기</button>
      </div>
    </div>
  </div>

  <script>
    let currentFilter = 'today';
    let currentCategory = '전체';
    let currentSearch = '';
    let allTasks = [];

    // Python API 연동 함수들
    window.addEventListener('pywebviewready', function() {
      initApp();
    });

    // 브라우저 직접 테스트용 폴백
    document.addEventListener('DOMContentLoaded', function() {
      lucide.createIcons();
      const todayStr = new Date().toISOString().split('T')[0];
      document.getElementById('modal-date-input').value = todayStr;
      document.getElementById('current-date-text').innerText = new Date().toLocaleDateString('ko-KR', { year: 'numeric', month: 'long', day: 'numeric', weekday: 'short' });
      
      if (!window.pywebview) {
        // 시뮬레이션용 데이터
        refreshData();
      }
    });

    async function initApp() {
      if (window.pywebview && window.pywebview.api) {
        const rolledCount = await window.pywebview.api.check_rollover();
        if (rolledCount > 0) {
          showBanner(`📢 어제 해결하지 못한 ${rolledCount}개의 할 일이 오늘 날짜로 자동 이월되었습니다!`);
        }
        await refreshData();
      }
    }

    async function refreshData() {
      if (window.pywebview && window.pywebview.api) {
        const data = await window.pywebview.api.get_tasks_and_stats(currentFilter, currentCategory, currentSearch);
        renderStats(data.stats);
        renderTasks(data.tasks);
      }
    }

    function renderStats(stats) {
      document.getElementById('progress-pct-text').innerText = stats.progress_pct + '%';
      document.getElementById('progress-ratio-text').innerText = stats.completed_today + ' / ' + stats.total_today + ' 완료';
      document.getElementById('stat-total-today').innerText = stats.total_today;
      document.getElementById('stat-rolled-over').innerText = stats.total_rolled_over;
      document.getElementById('stat-pending').innerText = stats.total_pending;

      const ring = document.getElementById('progress-ring');
      ring.setAttribute('stroke-dasharray', `${stats.progress_pct}, 100`);
    }

    function renderTasks(tasks) {
      allTasks = tasks;
      const listContainer = document.getElementById('task-list');
      listContainer.innerHTML = '';

      if (tasks.length === 0) {
        listContainer.innerHTML = `
          <div class="glass-box rounded-2xl p-10 text-center space-y-3">
            <div class="text-4xl">🎉</div>
            <div class="text-sm font-semibold text-slate-300">표시할 할 일이 없습니다!</div>
            <div class="text-xs text-slate-500">새 할 일을 추가하거나 필터를 변경해 보세요.</div>
          </div>
        `;
        return;
      }

      tasks.forEach(t => {
        const card = document.createElement('div');
        card.className = `glass-box rounded-2xl p-4 flex items-center justify-between gap-4 transition-all hover:bg-slate-800/70 ${t.completed ? 'opacity-60' : ''}`;

        // 우선순위 색상
        let prioBg = 'bg-slate-800 text-slate-300';
        if (t.priority === '높음') prioBg = 'bg-rose-500/20 text-rose-300 border border-rose-500/30';
        else if (t.priority === '보통') prioBg = 'bg-amber-500/20 text-amber-300 border border-amber-500/30';
        else if (t.priority === '낮음') prioBg = 'bg-emerald-500/20 text-emerald-300 border border-emerald-500/30';

        // 이월 뱃지 HTML
        let roBadge = '';
        if (t.rollover_count > 0 && !t.completed) {
          roBadge = `<span class="pulse-glow px-2 py-0.5 rounded-md bg-orange-500/25 border border-orange-500/50 text-orange-300 text-[10px] font-bold flex items-center gap-1">
            <i data-lucide="repeat" class="w-3 h-3"></i> ${t.rollover_count}일 이월됨
          </span>`;
        }

        card.innerHTML = `
          <div class="flex items-center gap-3.5 flex-1 min-w-0">
            <button onclick="toggleTask('${t.id}')" class="w-6 h-6 rounded-lg flex items-center justify-center transition-all ${t.completed ? 'bg-emerald-500 text-slate-950' : 'border border-slate-600 hover:border-blue-400 text-transparent'}">
              <i data-lucide="check" class="w-4 h-4 stroke-[3]"></i>
            </button>
            <div class="space-y-1 min-w-0 flex-1">
              <div class="text-sm font-semibold ${t.completed ? 'line-through text-slate-400' : 'text-slate-100'} truncate">
                ${escapeHtml(t.title)}
              </div>
              <div class="flex flex-wrap items-center gap-2">
                <span class="px-2 py-0.5 rounded-md bg-blue-500/15 text-blue-300 text-[10px] font-bold">#${escapeHtml(t.category)}</span>
                <span class="px-2 py-0.5 rounded-md ${prioBg} text-[10px] font-bold">${escapeHtml(t.priority)}</span>
                ${roBadge}
                <span class="text-[11px] text-slate-400">마감: ${t.due_date}</span>
              </div>
            </div>
          </div>

          <div class="flex items-center gap-1">
            <button onclick="openModal('${t.id}')" class="p-1.5 rounded-lg text-slate-400 hover:text-blue-300 hover:bg-slate-700/50 transition-all">
              <i data-lucide="edit-3" class="w-4 h-4"></i>
            </button>
            <button onclick="deleteTask('${t.id}')" class="p-1.5 rounded-lg text-slate-400 hover:text-rose-400 hover:bg-slate-700/50 transition-all">
              <i data-lucide="trash-2" class="w-4 h-4"></i>
            </button>
          </div>
        `;

        listContainer.appendChild(card);
      });

      lucide.createIcons();
    }

    function setFilter(filterType) {
      currentFilter = filterType;
      document.querySelectorAll('.tab-btn').forEach(btn => {
        btn.classList.remove('bg-blue-600', 'text-white', 'shadow-lg');
        btn.classList.add('text-slate-400', 'hover:text-slate-200');
      });

      const activeBtn = document.getElementById('tab-' + filterType);
      if (activeBtn) {
        activeBtn.classList.remove('text-slate-400', 'hover:text-slate-200');
        activeBtn.classList.add('bg-blue-600', 'text-white', 'shadow-lg');
      }

      refreshData();
    }

    function onCategoryChange() {
      currentCategory = document.getElementById('cat-filter').value;
      refreshData();
    }

    function onSearchInput() {
      currentSearch = document.getElementById('search-input').value;
      refreshData();
    }

    async function toggleTask(id) {
      if (window.pywebview && window.pywebview.api) {
        await window.pywebview.api.toggle_task(id);
        refreshData();
      }
    }

    async function deleteTask(id) {
      if (confirm('정말 이 할 일을 삭제하시겠습니까?')) {
        if (window.pywebview && window.pywebview.api) {
          await window.pywebview.api.delete_task(id);
          refreshData();
        }
      }
    }

    function openModal(taskId = null) {
      const modal = document.getElementById('task-modal');
      const titleInput = document.getElementById('modal-title-input');
      const catInput = document.getElementById('modal-cat-input');
      const prioInput = document.getElementById('modal-prio-input');
      const dateInput = document.getElementById('modal-date-input');
      const idInput = document.getElementById('modal-task-id');
      const modalTitle = document.getElementById('modal-title');

      if (taskId) {
        const task = allTasks.find(t => t.id === taskId);
        if (task) {
          modalTitle.innerText = '할 일 수정';
          idInput.value = task.id;
          titleInput.value = task.title;
          catInput.value = task.category;
          prioInput.value = task.priority;
          dateInput.value = task.due_date;
        }
      } else {
        modalTitle.innerText = '새 할 일 추가';
        idInput.value = '';
        titleInput.value = '';
        catInput.value = '일반';
        prioInput.value = '보통';
        dateInput.value = new Date().toISOString().split('T')[0];
      }

      modal.classList.remove('hidden');
    }

    function closeModal() {
      document.getElementById('task-modal').classList.add('hidden');
    }

    async function saveTask() {
      const id = document.getElementById('modal-task-id').value;
      const title = document.getElementById('modal-title-input').value.trim();
      const category = document.getElementById('modal-cat-input').value;
      const priority = document.getElementById('modal-prio-input').value;
      const dueDate = document.getElementById('modal-date-input').value;

      if (!title) {
        alert('할 일 제목을 입력해 주세요.');
        return;
      }

      if (window.pywebview && window.pywebview.api) {
        if (id) {
          await window.pywebview.api.update_task(id, title, category, priority, dueDate);
        } else {
          await window.pywebview.api.add_task(title, category, priority, dueDate);
        }
        closeModal();
        refreshData();
      }
    }

    async function simulateNextDay() {
      if (window.pywebview && window.pywebview.api) {
        const count = await window.pywebview.api.simulate_next_day();
        if (count === 0) {
          alert('시뮬레이션할 미완료 항목이 없습니다. 먼저 할 일을 추가해 보세요!');
        } else {
          showBanner(`📢 [시뮬레이션] ${count}개의 미해결 항목이 오늘로 자동 이월되었습니다!`);
          refreshData();
        }
      }
    }

    function showBanner(msg) {
      document.getElementById('banner-text').innerText = msg;
      document.getElementById('rollover-banner').classList.remove('hidden');
    }

    function closeBanner() {
      document.getElementById('rollover-banner').classList.add('hidden');
    }

    function escapeHtml(str) {
      return str.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
    }

    // 초기 탭 설정
    setFilter('today');
  </script>
</body>
</html>
"""
