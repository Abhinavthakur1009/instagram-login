import pymysql as pa
import tkinter as tk
from tkinter import messagebox
import bcrypt as ba

def gt_bb():
    return pa.connect(
        host="localhost",
        user="root",
        password="Abhinav@2004",
        database="login"
)

def clear():
     name_entry.delete(0,tk.END)
     pass_entry.delete(0,tk.END)

app=tk.Tk()
app.geometry("400x620")
app.resizable(False,False)
app.title("INSTAGRAM")
app.iconbitmap("C:/Users/Asus/Downloads/instagram.ico")
app.configure(bg="#0F172A") 

    
def Account(event=None):
    
    create_win = tk.Toplevel(app)
    create_win.title("INSTAGRAM")
    create_win.geometry("400x520")
    create_win.configure(bg=MAIN_BG)
    create_win.iconbitmap("C:/Users/Asus/Downloads/instagram.ico")
    create_win.resizable(False, False)

    tk.Label(create_win, text="NEW ACCOUNT", font=("Verdana", 16, "bold"), bg=MAIN_BG, fg=ACCENT).pack(pady=(30, 10))
    
    ab = tk.Frame(create_win, bg=CARD_BG, bd=0, highlightbackground="#334155", highlightthickness=1)
    ab.pack(padx=30, fill="both", expand=True, pady=(10, 30))
  
    tk.Label(ab, text="USERNAME", font=("Verdana", 8, "bold"), bg=CARD_BG, fg=TEXT_DIM).pack(anchor="w", padx=25, pady=(25, 0))
    
    nc = tk.Entry(ab, font=("Verdana", 10), bg="#334155", fg="white", insertbackground="white", borderwidth=0)
    nc.pack(fill="x", padx=25, ipady=8, pady=5)
 
    tk.Label(ab, text="PASSWORD", font=("Verdana", 8, "bold"), bg=CARD_BG, fg=TEXT_DIM).pack(anchor="w", padx=25, pady=(15, 0))
    
    ac = tk.Entry(ab, font=("Verdana", 10), bg="#334155", fg="white", show="*", insertbackground="white", borderwidth=0)
    ac.pack(fill="x", padx=25, ipady=8, pady=5)

    def close_window(event):
        create_win.destroy()

    def create_Account():
        name = nc.get()
        password = ac.get()

        if name == "" or password == "":
            messagebox.showerror("Fill All Details", "All Details Should be filled")
            return
        
        if not name.isalpha(): 
            messagebox.showerror("Must Be In Alphabet", "Name Should Be IN Alphabet")
            return
        
        if len(password) <= 5:
            messagebox.showerror("Password Must Be Strong", "Must Be Greater then 5")
            return

        u = b = c = 0
        for i in password:
            if i.isupper():
                u += 1
            elif i.isdigit():
                b += 1
            elif i.isalnum():
                c += 1
        
        if not (u >= 1 and b >= 1 and c >= 1):
            messagebox.showerror("Password Must Be Strong", "Must Be Stronger")
            return

        conn = gt_bb()
        cur = conn.cursor()

        cur.execute("select * from info where name=%s", (name,))
        if cur.fetchone():
            messagebox.showerror("Already_Exists", "Username is already Existed")
        else:
            hashed_password = ba.hashpw(password.encode('utf-8'), ba.gensalt())
            cur.execute("insert into info(name,password)values(%s,%s)", (name, hashed_password))
            conn.commit()
            create_win.destroy() 
            messagebox.showinfo("Created Successfully", f"The account is created successfully {name}")
        conn.close()
        cur.close()
   
    btn_create = tk.Button(ab, text="REGISTER NOW", font=("Verdana", 10, "bold"), command=create_Account, bg=BTN_COLOR, fg="white", activebackground="#0284C7", activeforeground="white",bd=0, cursor="hand2")
    btn_create.pack(fill="x", padx=25, ipady=12, pady=30)
  
    back_lbl = tk.Label(ab, text="Go Back", fg=TEXT_DIM, bg=CARD_BG, cursor="hand2", font=("Verdana", 8, "underline"))
    back_lbl.pack(pady=(0, 10))
    back_lbl.bind("<Button-1>", close_window)

def login():
      name=name_entry.get()
      password=pass_entry.get()
      if name=="" or password=="":
        messagebox.showerror("Fill All Details","All Details Should be filled")
      if not name.isalpha:
        messagebox.showerror("Must Be In Alphabet","Name Should Be IN Alphabet")
      conn=gt_bb()
      cur=conn.cursor()

      cur.execute("select password from info where name=%s",(name,))
      result= cur.fetchone()

      if result and ba.checkpw(password.encode('utf-8'), result[0]):
           messagebox.showinfo("LOGIN_SUCCESSFULLY",f"User Get Login {name}")
      else:
           messagebox.showerror("Invalid","Invalid Credenatails")
           clear()
      conn.close()
      cur.close()

def forget(event=None):
    fore = tk.Toplevel(app)
    fore.title("INSTAGRAM")
    fore.geometry("400x420")
    fore.configure(bg=MAIN_BG)
    fore.iconbitmap("C:/Users/Asus/Downloads/instagram.ico")
    fore.resizable(False, False)

   
    tk.Label(fore, text="RESET PASSWORD", font=("Verdana", 15, "bold"), bg=MAIN_BG, fg=ACCENT).pack(pady=(30, 10))

    local = tk.Frame(fore, bg=CARD_BG, bd=0, highlightbackground="#334155", highlightthickness=1)
    local.pack(padx=30, fill="both", expand=True, pady=(10, 20))
  
    tk.Label(local, text="USERNAME", font=("Verdana", 8, "bold"), bg=CARD_BG, fg=TEXT_DIM).pack(anchor="w", padx=25, pady=(25, 0))
    
    forget = tk.Entry(local, font=("Verdana", 10), bg="#334155", fg="white", insertbackground="white", borderwidth=0)
    forget.pack(fill="x", padx=25, ipady=8, pady=5)
  
    tk.Label(local, text="NEW PASSWORD", font=("Verdana", 8, "bold"), bg=CARD_BG, fg=TEXT_DIM).pack(anchor="w", padx=25, pady=(15, 0))
       
    new = tk.Entry(local, font=("Verdana", 10), bg="#334155", fg="white", show="*", insertbackground="white", borderwidth=0)
    new.pack(fill="x", padx=25, ipady=8, pady=5)

   
    def update():
        name = forget.get()
        password = new.get()
        
        if name == "" or password == "":
            messagebox.showerror("Fill All Details", "All Details Should be filled")
            return 
            
        if not name.isalpha(): 
            messagebox.showerror("Must Be In Alphabet", "Name Should Be IN Alphabet")
            return

        conn = gt_bb()
        cur = conn.cursor()

        cur.execute("select * from info where name=%s", (name,))
        if cur.fetchone():
            hashed_password = ba.hashpw(password.encode('utf-8'), ba.gensalt())
            cur.execute("update info set password=%s where name=%s", (hashed_password, name))
            conn.commit()
            messagebox.showinfo("Update_Successfully", f"User Password is Updated Successfully {name}")
            fore.destroy()
            clear()
        else:
            messagebox.showerror("Invalid", "Invalid Credentials")
            clear()
            
        conn.close()
        cur.close()
    
    btn_update = tk.Button(local, text="UPDATE PASSWORD", font=("Verdana", 10, "bold"), command=update, bg=BTN_COLOR, fg="white", activebackground="#0284C7", activeforeground="white",bd=0, cursor="hand2")
    btn_update.pack(fill="x", padx=25, ipady=12, pady=30)

    
    def go_back(e):
        fore.destroy()

    back_lbl = tk.Label(local, text="Cancel", fg=TEXT_DIM, bg=CARD_BG, cursor="hand2", font=("Verdana", 8, "underline"))
    back_lbl.pack(pady=(0, 10))
    back_lbl.bind("<Button-1>", go_back)

def exist():
     choice=messagebox.askquestion("exit gate","do u really want to exit")
     if choice=="yes":
        app.destroy()   

MAIN_BG    = "#0F172A"  
CARD_BG    = "#1E293B"  
ACCENT     = "#38BDF8"  
TEXT_MAIN  = "#F8FAFC"  
TEXT_DIM   = "#94A3B8"  
BTN_COLOR  = "#0EA5E9"  
EXIT_RED   = "#F87171"
frame = tk.Frame(app, bg=CARD_BG, bd=0, highlightbackground="#334155", highlightthickness=1)
frame.place(relx=0.5, rely=0.45, anchor="center", width=320, height=480)


tk.Label(frame, text="USER LOGIN", font=("Verdana", 18, "bold"), bg=CARD_BG, fg=ACCENT).pack(pady=(35, 30))

tk.Label(frame, text="USERNAME", font=("Verdana", 8, "bold"), bg=CARD_BG, fg=TEXT_DIM).pack(anchor="w", padx=35)

name_entry = tk.Entry(frame, font=("Verdana", 11), bg="#334155", fg=TEXT_MAIN, insertbackground="white", borderwidth=0)
name_entry.pack(fill="x", padx=35, ipady=10, pady=(5, 20))

tk.Label(frame, text="PASSWORD", font=("Verdana", 8, "bold"), bg=CARD_BG, fg=TEXT_DIM).pack(anchor="w", padx=35)

pass_entry = tk.Entry(frame, font=("Verdana", 11), bg="#334155", fg=TEXT_MAIN, show="*", insertbackground="white", borderwidth=0)
pass_entry.pack(fill="x", padx=35, ipady=10, pady=(5, 5))

fo = tk.Label(frame, text="Forgot Password?", fg=ACCENT, bg=CARD_BG, cursor="hand2", font=("Verdana", 8, "underline"))
fo.pack(anchor="e", padx=35, pady=(0, 25))
fo.bind("<Button-1>", forget)

login_btn = tk.Button(frame, text="SIGN IN", font=("Verdana", 10, "bold"), command=login, bg=BTN_COLOR, fg="white", activebackground="#0284C7", activeforeground="white",bd=0, cursor="hand2")
login_btn.pack(fill="x", padx=35, ipady=12, pady=10)

create_btn = tk.Button(frame, text="Don't have an account? Sign Up", font=("Verdana", 8), command=Account, bg=CARD_BG, fg=TEXT_DIM, bd=0, cursor="hand2", activebackground=CARD_BG, activeforeground=ACCENT)
create_btn.pack(pady=10)

exit_btn = tk.Button(app, text="EXIT", font=("Verdana", 9, "bold"), command=exist, bg=MAIN_BG, fg=EXIT_RED, bd=0, cursor="hand2", activebackground=MAIN_BG)
exit_btn.pack(side="bottom", pady=25)

app.mainloop()