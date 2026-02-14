import tkinter as tk
from tkinter import messagebox
import math

class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("電卓")
        self.root.geometry("400x500")

        self.memory = 0.0
        self.expression = ""

        # ディスプレイ
        self.display = tk.Entry(root, font=("Arial", 24), justify="right")
        self.display.grid(row=0, column=0, columnspan=4, padx=10, pady=10, sticky="nsew")

        # ボタン
        buttons = [
            ("7", 1, 0), ("8", 1, 1), ("9", 1, 2), ("/", 1, 3),
            ("4", 2, 0), ("5", 2, 1), ("6", 2, 2), ("*", 2, 3),
            ("1", 3, 0), ("2", 3, 1), ("3", 3, 2), ("-", 3, 3),
            ("0", 4, 0), (".", 4, 1), ("=", 4, 2), ("+", 4, 3),
            ("C", 5, 0), ("MS", 5, 1), ("MR", 5, 2), ("MC", 5, 3),
            ("M+", 6, 0), ("M-", 6, 1), ("π", 6, 2), ("√", 6, 3)
        ]

        for text, row, col in buttons:
            button = tk.Button(root, text=text, font=("Arial", 18), command=lambda t=text: self.on_button_click(t))
            button.grid(row=row, column=col, padx=5, pady=5, sticky="nsew")

        # キーボードバインド
        self.root.bind("<Key>", self.on_key_press)

        # グリッド設定
        for i in range(7):
            self.root.grid_rowconfigure(i, weight=1)
        for j in range(4):
            self.root.grid_columnconfigure(j, weight=1)

    def on_button_click(self, text):
        if text.isdigit() or text == ".":
            self.expression += text
            self.display.delete(0, tk.END)
            self.display.insert(0, self.expression)
        elif text == "√":
            if self.expression:
                try:
                    val = float(eval(self.expression))
                    if val < 0:
                        messagebox.showerror("エラー", "負の数の平方根は計算できません")
                        self.clear()
                    else:
                        result = math.sqrt(val)
                        self.display.delete(0, tk.END)
                        self.display.insert(0, str(result))
                        self.expression = str(result)
                except Exception as e:
                    messagebox.showerror("エラー", f"平方根の計算エラー: {e}")
                    self.clear()
        elif text == "π":
            self.expression += str(math.pi)
            self.display.delete(0, tk.END)
            self.display.insert(0, self.expression)
        elif text in "+-*/":
            self.expression += text
            self.display.delete(0, tk.END)
            self.display.insert(0, self.expression)
        elif text == "=":
            if self.expression:
                try:
                    result = eval(self.expression)
                    self.display.delete(0, tk.END)
                    self.display.insert(0, str(result))
                    self.expression = str(result)
                except ZeroDivisionError:
                    messagebox.showerror("エラー", "ゼロ除算はできません")
                    self.clear()
                except Exception as e:
                    messagebox.showerror("エラー", f"計算エラー: {e}")
                    self.clear()
        elif text == "C":
            self.clear()
        elif text == "MS":
            if self.expression:
                try:
                    self.memory = float(eval(self.expression))
                except:
                    self.memory = 0.0
        elif text == "MR":
            self.display.delete(0, tk.END)
            self.display.insert(0, str(self.memory))
            self.expression = str(self.memory)
        elif text == "MC":
            self.memory = 0.0
        elif text == "M+":
            if self.expression:
                try:
                    self.memory += float(eval(self.expression))
                except:
                    pass
        elif text == "M-":
            if self.expression:
                try:
                    self.memory -= float(eval(self.expression))
                except:
                    pass

    def on_key_press(self, event):
        key = event.char
        if key.isdigit() or key == ".":
            self.on_button_click(key)
        elif key in "+-*/":
            self.on_button_click(key)
        elif key == "\r":  # Enter key
            self.on_button_click("=")
        elif key.lower() == "c":
            self.on_button_click("C")
        elif event.keysym == "Escape":
            self.clear()
        elif event.keysym == "BackSpace":
            # 入力中の式の末尾文字を削除して表示を更新
            if self.expression:
                self.expression = self.expression[:-1]
                self.display.delete(0, tk.END)
                self.display.insert(0, self.expression)

    def clear(self):
        self.expression = ""
        self.display.delete(0, tk.END)

if __name__ == "__main__":
    root = tk.Tk()
    calc = Calculator(root)
    root.mainloop()