import flet as ft

priority_order = {"Must": 0, "Should": 1, "Could": 2}
priority_colors = {
    "Must": ft.Colors.RED,
    "Should": ft.Colors.BLUE,
    "Could": ft.Colors.ORANGE,
}


def main(page: ft.Page):
    page.title = "TO-DO LIST"
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER

    new_task = ft.TextField(hint_text="Task", expand=True)
    priority_dropdown = ft.Dropdown(
        width=120,
        value="Should",
        options=[
            ft.dropdown.Option("Must"),
            ft.dropdown.Option("Should"),
            ft.dropdown.Option("Could"),
        ],
    )
    task_list = ft.Column()

    def sort_tasks():
        task_list.controls.sort(key=lambda row: priority_order[row.data])

    def delete_task(row):
        task_list.controls.remove(row)
        page.update()

    def add_task(e):
        task_text = new_task.value.strip()
        if not task_text:
            return

        priority = priority_dropdown.value
        task_row = ft.Row()
        task_row.controls = [
            ft.Checkbox(label=task_text),
            ft.Text(
                priority,
                color=priority_colors[priority],
                weight=ft.FontWeight.BOLD,
            ),
            ft.IconButton(
                icon=ft.Icons.DELETE,
                on_click=lambda event: delete_task(task_row),
            ),
        ]
        task_row.data = priority
        task_list.controls.append(task_row)
        sort_tasks()
        new_task.value = ""
        page.update()

    add_button = ft.ElevatedButton("Add", on_click=add_task)
    page.add(ft.Row([new_task, priority_dropdown, add_button]), task_list)


ft.app(target=main)