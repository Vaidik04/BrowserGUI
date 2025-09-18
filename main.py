import tkinter as tk
from tkinter import ttk
import webbrowser

class Browser(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Simple Browser")
        self.geometry("700x500")
        self.create_widgets()

    def create_widgets(self):
        # URL Entry
        self.url_entry = ttk.Entry(self, width=50)
        self.url_entry.grid(row=0, column=0, padx=10, pady=10)

        # Go Button
        go_button = ttk.Button(self, text="Go", command=self.open_url)
        go_button.grid(row=0, column=1, padx=10)

        # WebView
        self.webview = tk.Text(self, height=30, width=60)
        self.webview.grid(row=1, column=0, columnspan=2, padx=10, pady=10)

    def open_url(self):
        url = self.url_entry.get()
        webbrowser.open(url)

if __name__ == '__main__':
    browser = Browser()
    browser.mainloop()