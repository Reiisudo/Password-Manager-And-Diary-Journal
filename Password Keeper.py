import tkinter as tk

root = tk.Tk()
root.title("Password Keeper")
root.geometry("600x600")
root.configure(bg="#2E2E3A")

correct_user = "Kraven"
correct_pass = "Fatima"

passwords = {
    "School Accounts": [],
    "Work/Professional Accounts": [],
    "Social Media Accounts": []
}

todo_items = []
priority_items = []
notes_content = {"text": ""}

def clear_root():
    for widget in root.winfo_children():
        widget.pack_forget()


def venven_button(parent, text, command, bg="#6C5CE7", width=22):
    return tk.Button(
        parent, text=text, command=command,
        bg=bg, fg="#ffffff", activebackground=bg, activeforeground="#ffffff",
        relief="flat", bd=0, width=width, pady=8,
        font=("Arial", 10, "bold"), cursor="hand2"
    )


def title_label(parent, text, size=18):
    tk.Label(parent, text=text, bg="#2E2E3A", fg="#ffffff",
             font=("Arial", size, "bold")).pack(pady=(20, 10))

login_frame = tk.Frame(root, bg="#2E2E3A")

def build_login():
    for w in login_frame.winfo_children():
        w.destroy()

    title_label(login_frame, "Password Keeper")
    tk.Label(login_frame, text="Login to continue", bg="#2E2E3A", fg="#AAAAB8",
             font=("Arial", 10)).pack(pady=(0, 20))

    tk.Label(login_frame, text="Username", bg="#2E2E3A", fg="#ffffff",
             font=("Arial", 10)).pack(anchor="w", padx=180)
    global login_user, login_pass, login_status
    login_user = tk.Entry(login_frame, width=30, bd=0, bg="#3A3A4A", fg="#ffffff",
                          insertbackground="#ffffff", font=("Arial", 11))
    login_user.pack(ipady=6, pady=5)

    tk.Label(login_frame, text="Password", bg="#2E2E3A", fg="#ffffff",
             font=("Arial", 10)).pack(anchor="w", padx=180)
    login_pass = tk.Entry(login_frame, width=30, show="*", bd=0, bg="#3A3A4A", fg="#ffffff",
                          insertbackground="#ffffff", font=("Arial", 11))
    login_pass.pack(ipady=6, pady=5)

    venven_button(login_frame, "Login", do_login).pack(pady=15)

    login_status = tk.Label(login_frame, text="", bg="#2E2E3A", fg="red",
                            font=("Arial", 9))
    login_status.pack()


def do_login():
    username = login_user.get()
    password = login_pass.get()
    if username == correct_user and password == correct_pass:
        show_menu()
    else:
        login_status.config(text="Kaya need mo ng Password Manager ehh",
                            fg="red")

def show_login():
    clear_root()
    build_login()
    login_frame.pack(fill="both", expand=True)

menu_frame = tk.Frame(root, bg="#2E2E3A")

def build_menu():
    for w in menu_frame.winfo_children():
        w.destroy()

    title_label(menu_frame, "Password Keeper")
    tk.Label(menu_frame, text="Main Menu",
             bg="#2E2E3A", fg="#AAAAB8", font=("Arial", 10)).pack(pady=(0, 30))

    row = tk.Frame(menu_frame, bg="#2E2E3A")
    row.pack(pady=10)

    pm_card = tk.Frame(row, bg="#3A3A4A", width=200, height=180)
    pm_card.pack_propagate(False)
    pm_card.pack(side="left", padx=20)
    tk.Label(pm_card, text="Password\nManager", bg="#3A3A4A", fg="#ffffff",
             font=("Arial", 13, "bold")).pack(pady=(35, 15))
    venven_button(pm_card, "Open", show_pm_categories, width=14).pack()

    dj_card = tk.Frame(row, bg="#3A3A4A", width=200, height=180)
    dj_card.pack_propagate(False)
    dj_card.pack(side="left", padx=20)
    tk.Label(dj_card, text="Diary /\nJournal", bg="#3A3A4A", fg="#ffffff",
             font=("Arial", 13, "bold")).pack(pady=(35, 15))
    venven_button(dj_card, "Open", show_journal, width=14).pack()

    venven_button(menu_frame, "Logout", show_login, bg="#E74C3C").pack(pady=30)

def show_menu():
    clear_root()
    build_menu()
    menu_frame.pack(fill="both", expand=True)

pm_cat_frame = tk.Frame(root, bg="#2E2E3A")

def build_pm_categories():
    for w in pm_cat_frame.winfo_children():
        w.destroy()
    title_label(pm_cat_frame, "Password Keeper")
    tk.Label(pm_cat_frame, text="Password Manager",
             bg="#2E2E3A", fg="#AAAAB8", font=("Arial", 10)).pack(pady=(0, 20))

    for category in passwords.keys():
        venven_button(
            pm_cat_frame, category,
            lambda c=category: show_pm_entries(c), width=30
        ).pack(pady=8)

    venven_button(pm_cat_frame, "Back", show_menu, bg="#E74C3C").pack(pady=25)


def show_pm_categories():
    clear_root()
    build_pm_categories()
    pm_cat_frame.pack(fill="both", expand=True)

pm_entry_frame = tk.Frame(root, bg="#2E2E3A")

def build_pm_entries(category):
    for w in pm_entry_frame.winfo_children():
        w.destroy()

    title_label(pm_entry_frame, "Password Keeper")
    tk.Label(pm_entry_frame, text=category, bg="#2E2E3A", fg="#6C5CE7",
             font=("Arial", 12, "bold")).pack(pady=(0, 10))

    form = tk.Frame(pm_entry_frame, bg="#2E2E3A")
    form.pack(pady=5)

    tk.Label(form, text="Website:", bg="#2E2E3A", fg="#ffffff",
             font=("Arial", 10)).grid(row=0, column=0, sticky="w", pady=3)
    entry_site = tk.Entry(form, width=34, bd=0, bg="#3A3A4A", fg="#ffffff",
                          insertbackground="#ffffff")
    entry_site.grid(row=0, column=1, ipady=5, padx=10, pady=3)

    tk.Label(form, text="Username:", bg="#2E2E3A", fg="#ffffff",
             font=("Arial", 10)).grid(row=1, column=0, sticky="w", pady=3)
    entry_user = tk.Entry(form, width=34, bd=0, bg="#3A3A4A", fg="#ffffff",
                          insertbackground="#ffffff")
    entry_user.grid(row=1, column=1, ipady=5, padx=10, pady=3)

    tk.Label(form, text="Password:", bg="#2E2E3A", fg="#ffffff",
             font=("Arial", 10)).grid(row=2, column=0, sticky="w", pady=3)
    entry_pass = tk.Entry(form, width=34, bd=0, bg="#3A3A4A", fg="#ffffff",
                          insertbackground="#ffffff")
    entry_pass.grid(row=2, column=1, ipady=5, padx=10, pady=3)

    list_wrap = tk.Frame(pm_entry_frame, bg="#2E2E3A")
    list_wrap.pack(fill="both", expand=True, padx=20, pady=10)

    canvas = tk.Canvas(list_wrap, bg="#2E2E3A", height=150)
    scrollbar = tk.Scrollbar(list_wrap, orient="vertical", command=canvas.yview)
    saved_frame = tk.Frame(canvas, bg="#2E2E3A")

    saved_frame.bind(
        "<Configure>",
        lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
    )
    canvas.create_window((0, 0), window=saved_frame, anchor="nw", width=560)
    canvas.configure(yscrollcommand=scrollbar.set)

    canvas.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")

    def render_entries():
        for w in saved_frame.winfo_children():
            w.destroy()
        for idx, (site, user, pwd) in enumerate(passwords[category]):
            row = tk.Frame(saved_frame, bg="#3A3A4A")
            row.pack(fill="x", pady=4, padx=2)

            shown = {"visible": False}
            label = tk.Label(
                row,
                text=f"{site} | {user} | {'*' * len(pwd) if pwd else ''}",
                bg="#3A3A4A", fg="#ffffff", anchor="w", font=("Arial", 10)
            )
            label.pack(side="left", padx=10, pady=8, fill="x", expand=True)

            def toggle(lbl=label, s=site, u=user, p=pwd, st=shown):
                st["visible"] = not st["visible"]
                if st["visible"]:
                    lbl.config(text=f"{s} | {u} | {p}")
                else:
                    lbl.config(text=f"{s} | {u} | {'*' * len(p)}")

            tk.Button(row, text="Show/Hide", bg="#6C5CE7", fg="#ffffff", bd=0,
                      relief="flat", cursor="hand2",
                      command=toggle).pack(side="left", padx=4)

            def delete(i=idx):
                del passwords[category][i]
                render_entries()

            tk.Button(row, text="X", bg="#E74C3C", fg="#ffffff", bd=0, width=3,
                      relief="flat", cursor="hand2",
                      command=delete).pack(side="left", padx=4)

    def save_password():
        site = entry_site.get().strip()
        user = entry_user.get().strip()
        pwd = entry_pass.get().strip()
        if site and user and pwd:
            passwords[category].append((site, user, pwd))
            entry_site.delete(0, tk.END)
            entry_user.delete(0, tk.END)
            entry_pass.delete(0, tk.END)
            render_entries()

    venven_button(pm_entry_frame, "Save Password", save_password).pack(pady=5)
    venven_button(pm_entry_frame, "Back", show_pm_categories,
                  bg="#E74C3C").pack(pady=(0, 10))

    render_entries()

def show_pm_entries(category):
    clear_root()
    build_pm_entries(category)
    pm_entry_frame.pack(fill="both", expand=True)

journal_frame = tk.Frame(root, bg="#2E2E3A")

def build_journal():
    for w in journal_frame.winfo_children():
        w.destroy()

    title_label(journal_frame, "Password Keeper")
    tk.Label(journal_frame, text="Journal/Diary", bg="#2E2E3A", fg="#AAAAB8",
             font=("Arial", 10)).pack(pady=(0, 20))

    venven_button(journal_frame, "TO DO LIST", show_todo, width=30).pack(pady=8)
    venven_button(journal_frame, "NOTES", show_notes, width=30).pack(pady=8)
    venven_button(journal_frame, "PRIORITIES", show_priorities,
                  width=30).pack(pady=8)
    venven_button(journal_frame, "Back", show_menu, bg="#E74C3C").pack(pady=25)

def show_journal():
    clear_root()
    build_journal()
    journal_frame.pack(fill="both", expand=True)

todo_frame = tk.Frame(root, bg="#2E2E3A")

def build_todo():
    for w in todo_frame.winfo_children():
        w.destroy()

    title_label(todo_frame, "To Do List")

    entry_row = tk.Frame(todo_frame, bg="#2E2E3A")
    entry_row.pack(pady=5)
    todo_entry = tk.Entry(entry_row, width=36, bd=0, bg="#3A3A4A", fg="#ffffff",
                          insertbackground="#ffffff", font=("Arial", 11))
    todo_entry.pack(side="left", ipady=6, padx=(0, 8))

    list_wrap = tk.Frame(todo_frame, bg="#2E2E3A")
    list_wrap.pack(fill="both", expand=True, padx=20, pady=10)

    canvas = tk.Canvas(list_wrap, bg="#2E2E3A", highlightthickness=0, height=260)
    scrollbar = tk.Scrollbar(list_wrap, orient="vertical", command=canvas.yview)
    inner = tk.Frame(canvas, bg="#2E2E3A")
    inner.bind("<Configure>",
               lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
    canvas.create_window((0, 0), window=inner, anchor="nw", width=560)
    canvas.configure(yscrollcommand=scrollbar.set)
    canvas.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")

    def update_text(i):
        item = todo_items[i]
        if "label" not in item:
            return
        if item["var"].get() == 1:
            item["label"].config(text=f"✓  {item['text']}", fg="#888899")
        else:
            item["label"].config(text=item["text"], fg="#ffffff")

    def render():
        for w in inner.winfo_children():
            w.destroy()
        for idx, item in enumerate(todo_items):
            row = tk.Frame(inner, bg="#3A3A4A")
            row.pack(fill="x", pady=3, padx=2)

            def on_toggle(i=idx):
                update_text(i)

            chk = tk.Checkbutton(
                row, variable=item["var"], bg="#3A3A4A", fg="#ffffff",
                activebackground="#3A3A4A", activeforeground="#ffffff",
                selectcolor="#2E2E3A", bd=0, highlightthickness=0,
                command=on_toggle
            )
            chk.pack(side="left", padx=6)

            lbl = tk.Label(row, text=item["text"], bg="#3A3A4A", fg="#ffffff",
                           font=("Arial", 11), anchor="w")
            lbl.pack(side="left", fill="x", expand=True, pady=8)
            item["label"] = lbl
            update_text(idx)

            def delete(i=idx):
                del todo_items[i]
                render()

            tk.Button(row, text="X", bg="#E74C3C", fg="#ffffff", bd=0, width=3,
                      relief="flat", cursor="hand2",
                      command=delete).pack(side="right", padx=6)

    def add_todo():
        text = todo_entry.get().strip()
        if text:
            todo_items.append({"text": text, "var": tk.IntVar(value=0)})
            todo_entry.delete(0, tk.END)
            render()

    venven_button(entry_row, "Add", add_todo, width=8).pack(side="left")
    venven_button(todo_frame, "Back", show_journal, bg="#E74C3C").pack(pady=10)
    render()

def show_todo():
    clear_root()
    build_todo()
    todo_frame.pack(fill="both", expand=True)

notes_frame = tk.Frame(root, bg="#2E2E3A")

def build_notes():
    for w in notes_frame.winfo_children():
        w.destroy()

    title_label(notes_frame, "Notes")

    text_area = tk.Text(notes_frame, width=60, height=16, bd=0,
                        bg="#3A3A4A", fg="#ffffff", insertbackground="#ffffff",
                        font=("Arial", 11), wrap="word")
    text_area.pack(padx=20, pady=10)
    text_area.insert("1.0", notes_content["text"])

    status = tk.Label(notes_frame, text="", bg="#2E2E3A", fg="#27AE60",
                      font=("Arial", 9))

    def save_notes():
        notes_content["text"] = text_area.get("1.0", "end-1c")
        status.config(text="Notes saved!", fg="#27AE60")

    def clear_notes():
        text_area.delete("1.0", "end")

    row = tk.Frame(notes_frame, bg="#2E2E3A")
    row.pack(pady=6)
    venven_button(row, "Save Notes", save_notes, width=14).pack(side="left",
                                                                padx=6)
    venven_button(row, "Clear", clear_notes, bg="#E74C3C",
                  width=10).pack(side="left", padx=6)

    status.pack()
    venven_button(notes_frame, "Back", show_journal, bg="#E74C3C").pack(pady=10)

def show_notes():
    clear_root()
    build_notes()
    notes_frame.pack(fill="both", expand=True)

priorities_frame = tk.Frame(root, bg="#2E2E3A")

def build_priorities():
    for w in priorities_frame.winfo_children():
        w.destroy()

    title_label(priorities_frame, "Priorities")

    entry_row = tk.Frame(priorities_frame, bg="#2E2E3A")
    entry_row.pack(pady=5)
    p_entry = tk.Entry(entry_row, width=36, bd=0, bg="#3A3A4A", fg="#ffffff",
                       insertbackground="#ffffff", font=("Arial", 11))
    p_entry.pack(side="left", ipady=6, padx=(0, 8))

    list_wrap = tk.Frame(priorities_frame, bg="#2E2E3A")
    list_wrap.pack(fill="both", expand=True, padx=20, pady=10)

    canvas = tk.Canvas(list_wrap, bg="#2E2E3A", highlightthickness=0, height=260)
    scrollbar = tk.Scrollbar(list_wrap, orient="vertical",
                             command=canvas.yview)
    inner = tk.Frame(canvas, bg="#2E2E3A")
    inner.bind("<Configure>",
               lambda e: canvas.configure(scrollregion=canvas.bbox("all")))
    canvas.create_window((0, 0), window=inner, anchor="nw", width=560)
    canvas.configure(yscrollcommand=scrollbar.set)
    canvas.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")

    def render():
        for w in inner.winfo_children():
            w.destroy()
        for idx, text in enumerate(priority_items):
            row = tk.Frame(inner, bg="#3A3A4A")
            row.pack(fill="x", pady=3, padx=2)

            tk.Label(row, text=f"{idx + 1}.", bg="#3A3A4A", fg="#6C5CE7",
                     font=("Arial", 11, "bold")).pack(side="left",
                                                      padx=(10, 5))
            tk.Label(row, text=text, bg="#3A3A4A", fg="#ffffff",
                     font=("Arial", 11), anchor="w").pack(
                         side="left", fill="x", expand=True, pady=8)

            def up(i=idx):
                if i > 0:
                    priority_items[i - 1], priority_items[i] = (
                        priority_items[i], priority_items[i - 1]
                    )
                    render()

            def down(i=idx):
                if i < len(priority_items) - 1:
                    priority_items[i + 1], priority_items[i] = (
                        priority_items[i], priority_items[i + 1]
                    )
                    render()

            def delete(i=idx):
                del priority_items[i]
                render()

            tk.Button(row, text="X", bg="#E74C3C", fg="#ffffff", bd=0, width=3,
                      relief="flat", cursor="hand2",
                      command=delete).pack(side="right", padx=6)
            tk.Button(row, text="v", bg="#3A3A4A", fg="#ffffff", bd=0, width=3,
                      relief="flat", cursor="hand2",
                      command=down).pack(side="right")
            tk.Button(row, text="^", bg="#3A3A4A", fg="#ffffff", bd=0, width=3,
                      relief="flat", cursor="hand2",
                      command=up).pack(side="right")

    def add_priority():
        text = p_entry.get().strip()
        if text:
            priority_items.append(text)
            p_entry.delete(0, tk.END)
            render()

    venven_button(entry_row, "Add", add_priority, width=8).pack(side="left")
    venven_button(priorities_frame, "Back", show_journal,
                  bg="#E74C3C").pack(pady=10)
    render()

def show_priorities():
    clear_root()
    build_priorities()
    priorities_frame.pack(fill="both", expand=True)

show_login()
root.mainloop()