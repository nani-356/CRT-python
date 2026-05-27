# import time,os                 
# for _ in range(10):
#     os.system('cls' if os.name == 'nt' else 'clear' ) 
#     print('💖')
#     time.sleep(0.5)
#     os.system('cls' if os.name == 'nt' else 'clear' )
#     time.sleep(0.5)

 
import tkinter as tk

root=tk.Tk()
root.title("Blinking Heart")
label = tk.Label(root,text="💖", font=("Arial", 500))
label.pack()

def blink():
    label.config(text="💖" if label.cget("text")=="" else "")
    root.after(1000,blink)

blink()    
root.mainloop()
    

# print("Hello 👋")
# print("I 💖 python!")
# print("💕😍👋🌹✔🐱‍🚀🎉")

