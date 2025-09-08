import tkinter as tk
from tkinter import messagebox, simpledialog, ttk


class LibraryApp:
    def __init__(self, root):
        self.root = root
        self.root.title("📚 Library Management System")
        self.root.geometry("900x500")
        self.root.config(bg="#f4f6f7")

        self.books = []  # stores book records

        # Title Label
        title = tk.Label(root, text="Library Management System",
                         font=("Helvetica", 20, "bold"),
                         bg="#34495e", fg="white", pady=10)
        title.pack(fill="x")

        # Frame for form
        form_frame = tk.Frame(root, bg="#f4f6f7", pady=10)
        form_frame.pack(fill="x")

        tk.Label(form_frame, text="Book Title:", font=("Arial", 12), bg="#f4f6f7").grid(row=0, column=0, padx=10, pady=5, sticky="w")
        self.title_entry = tk.Entry(form_frame, font=("Arial", 12), width=30)
        self.title_entry.grid(row=0, column=1, padx=10, pady=5)

        tk.Label(form_frame, text="Author:", font=("Arial", 12), bg="#f4f6f7").grid(row=1, column=0, padx=10, pady=5, sticky="w")
        self.author_entry = tk.Entry(form_frame, font=("Arial", 12), width=30)
        self.author_entry.grid(row=1, column=1, padx=10, pady=5)

        tk.Label(form_frame, text="Copies:", font=("Arial", 12), bg="#f4f6f7").grid(row=2, column=0, padx=10, pady=5, sticky="w")
        self.copies_entry = tk.Entry(form_frame, font=("Arial", 12), width=30)
        self.copies_entry.grid(row=2, column=1, padx=10, pady=5)

        # Buttons
        btn_frame = tk.Frame(root, bg="#f4f6f7")
        btn_frame.pack(pady=10)

        tk.Button(btn_frame, text="Add Book", font=("Arial", 12, "bold"),
                  bg="#27ae60", fg="white", padx=15, command=self.add_book).grid(row=0, column=0, padx=10)
        tk.Button(btn_frame, text="Issue Book", font=("Arial", 12, "bold"),
                  bg="#2980b9", fg="white", padx=15, command=self.issue_book).grid(row=0, column=1, padx=10)
        tk.Button(btn_frame, text="Return Book", font=("Arial", 12, "bold"),
                  bg="#8e44ad", fg="white", padx=15, command=self.return_book).grid(row=0, column=2, padx=10)
        tk.Button(btn_frame, text="Delete Book", font=("Arial", 12, "bold"),
                  bg="#c0392b", fg="white", padx=15, command=self.delete_book).grid(row=0, column=3, padx=10)

        # Treeview for displaying books
        self.tree = ttk.Treeview(root, columns=("ID", "Title", "Author", "Copies", "IssuedTo"), show="headings", height=10)
        self.tree.pack(fill="both", expand=True, pady=20)

        self.tree.heading("ID", text="ID")
        self.tree.heading("Title", text="Title")
        self.tree.heading("Author", text="Author")
        self.tree.heading("Copies", text="Copies")
        self.tree.heading("IssuedTo", text="Issued To")

        self.tree.column("ID", width=50, anchor="center")
        self.tree.column("Title", width=200, anchor="w")
        self.tree.column("Author", width=150, anchor="w")
        self.tree.column("Copies", width=80, anchor="center")
        self.tree.column("IssuedTo", width=150, anchor="center")

    def add_book(self):
        title = self.title_entry.get()
        author = self.author_entry.get()
        try:
            copies = int(self.copies_entry.get())
        except ValueError:
            messagebox.showerror("Error", "Copies must be a number!")
            return

        if title and author and copies > 0:
            book_id = len(self.books) + 1
            book = {"id": book_id, "title": title, "author": author, "copies": copies, "issued_to": ""}
            self.books.append(book)
            self.tree.insert("", "end", values=(book_id, title, author, copies, ""))
            self.clear_entries()
            messagebox.showinfo("Success", f"Book '{title}' added!")
        else:
            messagebox.showerror("Error", "Please fill all fields correctly!")

    def issue_book(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showerror("Error", "Please select a book to issue!")
            return

        item = self.tree.item(selected[0])
        book_id = item["values"][0]

        for book in self.books:
            if book["id"] == book_id:
                if book["copies"] > 0:
                    person = simpledialog.askstring("Issued To", "Enter the name of the person receiving the book:")
                    if not person:
                        return
                    book["copies"] -= 1
                    book["issued_to"] = person
                    self.tree.item(selected[0], values=(book_id, book["title"], book["author"], book["copies"], person))
                    messagebox.showinfo("Issued", f"'{book['title']}' issued to {person}.")
                else:
                    messagebox.showerror("Unavailable", "No copies left!")
                return

    def return_book(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showerror("Error", "Please select a book to return!")
            return

        item = self.tree.item(selected[0])
        book_id = item["values"][0]

        for book in self.books:
            if book["id"] == book_id:
                book["copies"] += 1
                book["issued_to"] = ""  # Clear issued_to when returned
                self.tree.item(selected[0], values=(book_id, book["title"], book["author"], book["copies"], ""))
                messagebox.showinfo("Returned", f"You returned '{book['title']}'.")
                return

    def delete_book(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showerror("Error", "Please select a book to delete!")
            return

        item = self.tree.item(selected[0])
        book_id = item["values"][0]

        self.books = [book for book in self.books if book["id"] != book_id]
        self.tree.delete(selected[0])
        messagebox.showinfo("Deleted", "Book deleted successfully.")

    def clear_entries(self):
        self.title_entry.delete(0, tk.END)
        self.author_entry.delete(0, tk.END)
        self.copies_entry.delete(0, tk.END)


if __name__ == "__main__":
    root = tk.Tk()
    app = LibraryApp(root)
    root.mainloop()
