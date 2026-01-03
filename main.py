import tkinter as tk

root = tk.Tk()
root.title("Calculator")
root.geometry("300x400")

display_value = tk.StringVar()

display_value.set("")

display = tk.Entry(
    root,
    textvariable=display_value,
    font=("Arial", 20),
    justify="right",
)
display.grid(row=0, column=0, columnspan=4, padx=10, pady=10)

first_number = None
operation = None

def button_click(number):
    current = display_value.get()
    display_value.set(current + str(number))

def operator_click(op):
        global first_number, operator 
        first_number = float(display_value.get())
        operator = op
        display_value.set("")

def calculate():
            second_number = float(display_value.get())

            if operator == "+":
                result = first_number + second_number   
            elif operator == "-":
                result = first_number - second_number   
            elif operator == "*":
                result = first_number * second_number   
            elif operator == "/":
                result = first_number / second_number   

            display_value.set(result)
def clear():
            global first_number, operator
            display_value.set("")
            first_number = None
            operator = None

btn_1 = tk.Button(root, text="1", command=lambda: button_click(1), width=5, height=2)
btn_1.grid(row=1, column=0)
btn_2 = tk.Button(root, text="2", command=lambda: button_click(2), width=5, height=2)
btn_2.grid(row=1, column=0)
btn_3 = tk.Button(root, text="3", command=lambda: button_click(3), width=5, height=2)
btn_3.grid(row=1, column=1) 
btn_4 = tk.Button(root, text="4", command=lambda: button_click(4), width=5, height=2)
btn_4.grid(row=1, column=2)
btn_5 = tk.Button(root, text="5", command=lambda: button_click(5), width=5, height=2)
btn_5.grid(row=1, column=3) 
btn_6 = tk.Button(root, text="6", command=lambda: button_click(6), width=5, height=2)
btn_6.grid(row=2, column=0)
btn_7 = tk.Button(root, text="7", command=lambda: button_click(7), width=5, height=2)
btn_7.grid(row=2, column=1)
btn_8 = tk.Button(root, text="8", command=lambda: button_click(8), width=5, height=2)
btn_8.grid(row=2, column=2)
btn_9 = tk.Button(root, text="9", command=lambda: button_click(9), width=5, height=2)
btn_9.grid(row=2, column=3)
btn_0 = tk.Button(root, text="0", command=lambda: button_click(0), width=5, height=2)
btn_0.grid(row=3, column=0)
btn_add = tk.Button(root, text="+", command=lambda: operator_click("+"), width=5, height=2)
btn_add.grid(row=3, column=1)
btn_subtract = tk.Button(root, text="-", command=lambda: operator_click("-"), width=5, height=2)
btn_subtract.grid(row=3, column=2)
btn_multiply = tk.Button(root, text="*", command=lambda: operator_click("*"), width=5, height=2)
btn_multiply.grid(row=3, column=3)
btn_divide = tk.Button(root, text="/", command=lambda: operator_click("/"), width=5, height=2)
btn_divide.grid(row=4, column=0)
btn_equals = tk.Button(root, text="=", command=calculate, width=5, height=2)
btn_equals.grid(row=4, column=1)
btn_clear = tk.Button(root, text="C", command=clear, width=5, height=2)
btn_clear.grid(row=4, column=2)
btn_decimal = tk.Button(root, text=".", command=lambda: button_click("."), width=5, height=2)
btn_decimal.grid(row=4, column=3)

            
          
root.mainloop()