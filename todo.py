import tkinter as tk
from tkinter import ttk

priority_order = {"Must": 0, "Should": 1, "Could": 2}

priority_colors = {
    "Must": "red",
    "Should": "blue",
    "Could": "orange",
}


def main():
    root = tk.Tk()
    root.title("TO-DO LIST")
    root.geometry("500x500")

    tasks = []

    input_frame = tk.Frame(root)
    input_frame.pack(pady=10)

    new_task = tk.Entry(input_frame, width=25)
    new_task.pack(side=tk.LEFT, padx=5)

    priority_dropdown = ttk.Combobox(
        input_frame,
        values=["Must", "Should", "Could"],
        state="readonly",
        width=10
    )
    priority_dropdown.set("Should")
    priority_dropdown.pack(side=tk.LEFT, padx=5)

    task_list = tk.Frame(root)
    task_list.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

    def sort_tasks():
        tasks.sort(key=lambda task: priority_order[task["priority"]])

        for task in tasks:
            task["frame"].pack_forget()

        for task in tasks:
            task["frame"].pack(fill=tk.X, pady=3)

    def delete_task(task):
        task["frame"].destroy()
        tasks.remove(task)

    def add_task():
        task_text = new_task.get().strip()

        if not task_text:
            return

        priority = priority_dropdown.get()

        task_frame = tk.Frame(task_list)
        task_frame.pack(fill=tk.X, pady=3)

        completed = tk.BooleanVar()

        checkbox = tk.Checkbutton(
            task_frame,
            text=task_text,
            variable=completed
        )
        checkbox.pack(side=tk.LEFT)

        priority_label = tk.Label(
            task_frame,
            text=priority,
            fg=priority_colors[priority],
            font=("Arial", 10, "bold")
        )
        priority_label.pack(side=tk.LEFT, padx=10)

        task = {
            "frame": task_frame,
            "priority": priority
        }

        delete_button = tk.Button(
            task_frame,
            text="Delete",
            command=lambda: delete_task(task)
        )
        delete_button.pack(side=tk.RIGHT)

        tasks.append(task)

        sort_tasks()

        new_task.delete(0, tk.END)

    add_button = tk.Button(
        input_frame,
        text="Add",
        command=add_task
    )
    add_button.pack(side=tk.LEFT, padx=5)

    root.mainloop()


main()
