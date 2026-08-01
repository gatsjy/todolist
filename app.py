import webview
from datetime import date, timedelta
from todo_manager import TodoManager
from gui_html import HTML_CONTENT

class Api:
    def __init__(self, manager):
        self.manager = manager

    def check_rollover(self):
        rolled = self.manager.check_and_rollover_tasks()
        return len(rolled)

    def get_tasks_and_stats(self, filter_type="today", category_filter="전체", search_query=""):
        tasks = self.manager.get_filtered_tasks(filter_type, category_filter, search_query)
        stats = self.manager.get_stats()
        return {
            "tasks": tasks,
            "stats": stats
        }

    def add_task(self, title, category="일반", priority="보통", due_date=None):
        return self.manager.add_task(title=title, category=category, priority=priority, due_date=due_date)

    def toggle_task(self, task_id):
        return self.manager.toggle_complete(task_id)

    def delete_task(self, task_id):
        self.manager.delete_task(task_id)
        return True

    def update_task(self, task_id, title, category, priority, due_date):
        return self.manager.update_task(task_id, title=title, category=category, priority=priority, due_date=due_date)

    def simulate_next_day(self):
        yesterday = (date.today() - timedelta(days=1)).isoformat()
        count = 0
        for task in self.manager.tasks:
            if not task["completed"]:
                task["due_date"] = yesterday
                count += 1
        
        if count == 0:
            return 0

        self.manager.save_data()
        rolled = self.manager.check_and_rollover_tasks()
        return len(rolled)

def main():
    manager = TodoManager()
    api = Api(manager)

    window = webview.create_window(
        title="✨ 스마트 Todo List & 자동 이월",
        html=HTML_CONTENT,
        js_api=api,
        width=960,
        height=740,
        resizable=True,
        min_size=(800, 600)
    )
    webview.start(debug=False)

if __name__ == "__main__":
    main()
