import os
import unittest
from datetime import date, timedelta
from todo_manager import TodoManager

class TestTodoManager(unittest.TestCase):
    def setUp(self):
        self.test_filename = "test_todos.json"
        if os.path.exists(self.test_filename):
            os.remove(self.test_filename)
        self.manager = TodoManager(filepath=self.test_filename)

    def tearDown(self):
        if os.path.exists(self.test_filename):
            os.remove(self.test_filename)

    def test_add_and_complete_task(self):
        task = self.manager.add_task("보고서 작성", category="업무", priority="높음")
        self.assertIsNotNone(task)
        self.assertEqual(task["title"], "보고서 작성")
        self.assertFalse(task["completed"])

        updated = self.manager.toggle_complete(task["id"])
        self.assertTrue(updated["completed"])
        self.assertIsNotNone(updated["completed_date"])

    def test_daily_rollover_incomplete_task(self):
        yesterday = (date.today() - timedelta(days=1)).isoformat()
        today = date.today().isoformat()

        # 어제 마감인 할 일 2개 생성 (하나는 완료, 하나는 미완료)
        pending_task = self.manager.add_task("어제 할 일 (미완료)", due_date=yesterday)
        completed_task = self.manager.add_task("어제 할 일 (완료)", due_date=yesterday)
        self.manager.toggle_complete(completed_task["id"])

        # 강제로 due_date가 yesterday로 남아있도록 수정
        for t in self.manager.tasks:
            if t["id"] in [pending_task["id"], completed_task["id"]]:
                t["due_date"] = yesterday

        # 이월 로직 실행
        rolled_over = self.manager.check_and_rollover_tasks(today_str=today)

        # 미완료 항목만 1개 이월되어야 함
        self.assertEqual(len(rolled_over), 1)
        self.assertEqual(rolled_over[0]["id"], pending_task["id"])
        self.assertEqual(rolled_over[0]["due_date"], today)
        self.assertEqual(rolled_over[0]["rollover_count"], 1)

        # 완료된 항목은 어제 마감일 유지
        target_completed = [t for t in self.manager.tasks if t["id"] == completed_task["id"]][0]
        self.assertEqual(target_completed["due_date"], yesterday)

    def test_stats(self):
        today = date.today().isoformat()
        self.manager.add_task("오늘 1번 할 일", due_date=today)
        t2 = self.manager.add_task("오늘 2번 할 일", due_date=today)
        self.manager.toggle_complete(t2["id"])

        stats = self.manager.get_stats(today_str=today)
        self.assertEqual(stats["total_today"], 2)
        self.assertEqual(stats["completed_today"], 1)
        self.assertEqual(stats["progress_pct"], 50)

if __name__ == "__main__":
    unittest.main()
