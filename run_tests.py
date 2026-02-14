import tkinter as tk
from calculator import Calculator

root = tk.Tk()
root.withdraw()  # ウィンドウを表示しない
calc = Calculator(root)

# テスト1: 2 + 3 = 5
calc.clear()
calc.on_button_click("2")
calc.on_button_click("+")
calc.on_button_click("3")
calc.on_button_click("=")
print("2+3=", calc.display.get())

# テスト2: π ボタン
calc.clear()
calc.on_button_click("π")
print("π=", calc.display.get())

# テスト3: √(9) = 3
calc.clear()
calc.on_button_click("9")
calc.on_button_click("√")
print("√9=", calc.display.get())

# 終了
root.destroy()
