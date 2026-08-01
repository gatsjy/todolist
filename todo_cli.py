import sys
import argparse
from datetime import date
from todo_manager import TodoManager

def print_tasks_table(tasks, title="📋 할 일 목록"):
    print("\n" + "=" * 70)
    print(f"  {title}")
    print("=" * 70)
    if not tasks:
        print("  표시할 할 일이 없습니다.")
        print("=" * 70 + "\n")
        return

    print(f"{'ID (앞 8자리)':<12} | {'완료':<4} | {'제목':<22} | {'카테고리':<6} | {'우선순위':<6} | {'이월':<6} | {'마감일'}")
    print("-" * 70)
    for t in tasks:
        tid = t["id"][:8]
        status = " [✓]" if t["completed"] else " [ ]"
        title_str = t["title"][:20] + ("..." if len(t["title"]) > 20 else "")
        cat = t["category"]
        prio = t["priority"]
        ro = f"🔄{t.get('rollover_count', 0)}일" if t.get("rollover_count", 0) > 0 and not t["completed"] else "-"
        due = t["due_date"]
        print(f"{tid:<12} | {status:<4} | {title_str:<22} | {cat:<6} | {prio:<6} | {ro:<6} | {due}")
    print("=" * 70 + "\n")

def main():
    manager = TodoManager()

    parser = argparse.ArgumentParser(description="스마트 Todo List CLI 도구 (자동 하루 이월 지원)")
    subparsers = parser.add_subparsers(dest="command", help="사용 가능한 하위 명령어")

    # 1. list 명령
    list_parser = subparsers.add_parser("list", help="할 일 목록 보기")
    list_parser.add_argument("--filter", choices=["today", "rollover", "pending", "completed", "all"], default="today", help="필터 타입 (기본값: today)")
    list_parser.add_argument("--cat", default="전체", help="카테고리 필터")

    # 2. add 명령
    add_parser = subparsers.add_parser("add", help="새 할 일 추가")
    add_parser.add_argument("title", type=str, help="할 일 제목")
    add_parser.add_argument("--cat", default="일반", help="카테고리 (일반, 업무, 개인, 공부 등)")
    add_parser.add_argument("--prio", choices=["높음", "보통", "낮음"], default="보통", help="우선순위")
    add_parser.add_argument("--due", default=None, help="마감일 (YYYY-MM-DD)")

    # 3. done 명령
    done_parser = subparsers.add_parser("done", help="할 일 완료/미완료 토글")
    done_parser.add_argument("id", type=str, help="할 일 ID (전체 또는 앞 8자리)")

    # 4. delete 명령
    del_parser = subparsers.add_parser("delete", help="할 일 삭제")
    del_parser.add_argument("id", type=str, help="할 일 ID (전체 또는 앞 8자리)")

    # 5. rollover 명령
    subparsers.add_parser("rollover", help="수동으로 하루 지나서 이월 수동 확인")

    # 6. stats 명령
    subparsers.add_parser("stats", help="오늘의 진척도 및 통계 보기")

    args = parser.parse_args()

    if not args.command or args.command == "list":
        filter_type = getattr(args, "filter", "today")
        cat = getattr(args, "cat", "전체")
        tasks = manager.get_filtered_tasks(filter_type=filter_type, category_filter=cat)
        title_map = {"today": "오늘의 할 일", "rollover": "🔄 이월된 항목", "pending": "미완료 항목", "completed": "완료된 항목", "all": "전체 항목"}
        print_tasks_table(tasks, title=title_map.get(filter_type, "할 일 목록"))

    elif args.command == "add":
        due = args.due or date.today().isoformat()
        task = manager.add_task(args.title, category=args.cat, priority=args.prio, due_date=due)
        print(f"✨ 새로운 할 일이 추가되었습니다: [{task['id'][:8]}] {task['title']}")

    elif args.command == "done":
        target_id = None
        for t in manager.tasks:
            if t["id"].startswith(args.id):
                target_id = t["id"]
                break
        if target_id:
            updated = manager.toggle_complete(target_id)
            state = "완료됨 [✓]" if updated["completed"] else "미완료 [ ]"
            print(f"보유 상태 변경: [{updated['id'][:8]}] {updated['title']} -> {state}")
        else:
            print(f"❌ 해당 ID('{args.id}')에 일치하는 할 일을 찾을 수 없습니다.")

    elif args.command == "delete":
        target_id = None
        for t in manager.tasks:
            if t["id"].startswith(args.id):
                target_id = t["id"]
                break
        if target_id:
            manager.delete_task(target_id)
            print(f"🗑️ 할 일이 삭제되었습니다 (ID: {target_id[:8]})")
        else:
            print(f"❌ 해당 ID('{args.id}')에 일치하는 할 일을 찾을 수 없습니다.")

    elif args.command == "rollover":
        rolled = manager.check_and_rollover_tasks()
        print(f"🔄 하루 이월 체크 완료: {len(rolled)}개 항목이 오늘로 이월되었습니다.")

    elif args.command == "stats":
        stats = manager.get_stats()
        print("\n" + "=" * 50)
        print("  📊 Todo List 오늘의 달성 통계")
        print("=" * 50)
        print(f"  - 오늘의 달성률  : {stats['progress_pct']}%")
        print(f"  - 완료된 할 일    : {stats['completed_today']} / {stats['total_today']} 개")
        print(f"  - 이월된 미해결   : {stats['total_rolled_over']} 개")
        print(f"  - 전체 미완료     : {stats['total_pending']} 개")
        print("=" * 50 + "\n")

if __name__ == "__main__":
    main()
