import tkinter as tk
import random


root = tk.Tk()
root.withdraw()  # 隐藏

print('holi')
def window():
    global popup
    popup = tk.Toplevel(root)
    popup.title(f"love yourself")
    
    colors=[ '#FFB6C1','#87CEEB','#98FB98','#DDA0DD'
            ,'#FFD700','#F0E68C','#E6E6FA','#B0E0E6']
    bg_color = random.choice(colors)
    popup.configure(bg=bg_color)

    screen_width = root.winfo_screenwidth()
    screen_height = root.winfo_screenheight()
    b = 400 
    c = 150
    x= random.randint(0,screen_width - b)
    y= random.randint(0,screen_height - c)
    popup.geometry(f'{b}x{c}+{x}+{y}')

    a = ["天气凉了，要注意身体","压力大也要少熬夜",
         "笑对每一天","每个人都值得被爱，包括你自己","会好的,会好起来的"
         ,"落日,晚霞，海鸥","去码头整点薯条","давай!","спокойная ночь"
         ,"光的方向","John very good!"," Чань Янь плохо","go to smoke!", "chinga tu madre"]

    select_char = random.choice(a)

    label = tk.Label(popup,text=f"{select_char}",bg=bg_color,
                     fg='black',font=("Arial",14,"bold"))
    label.pack(pady=30)

    button = tk.Button(popup,text="thank u",command = popup.destroy,bg="white"
                       ,fg="black",font=("Arial",10))
    button.pack(pady=10)

    popup.after(9000, popup.destroy) 
    root.after(10,window)

window()
root.after(10000, root.quit) 
root.mainloop()