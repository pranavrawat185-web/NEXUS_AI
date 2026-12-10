import customtkinter as ctk
from tkinter import filedialog, messagebox
from google import genai

from config import API_KEY
from chatbot import chat_with_ai
from generator import generate_paper
from save import save_txt, save_pdf
from encrypt import encrypt_pdf
from PIL import Image
import os
import sys

# ==========================
# APP SETTINGS
# ==========================

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

client = genai.Client(api_key=API_KEY)

generated_paper = ""

# ==========================
# WINDOW
# ==========================

window = ctk.CTk()

def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")

    return os.path.join(base_path, relative_path)

window.iconbitmap(resource_path("assets/icon.ico"))

window.configure(fg_color="#0B1220")

logo = ctk.CTkImage(
    light_image=Image.open(resource_path("assets/logo.png")),
    dark_image=Image.open(resource_path("assets/logo.png")),
    size=(79, 79)
)

window.title("Nexus AI")

window.geometry("1250x780")

window.minsize(1100,700)

window.grid_rowconfigure(1,weight=1)
window.grid_columnconfigure(0,weight=1)

# ==========================
# FUNCTIONS
# ==========================

def generate():

    prompt = prompt_box.get("1.0","end").strip()

    if prompt=="":

        messagebox.showwarning(
            "Warning",
            "Please enter a prompt."
        )
        return

    output_box.delete("1.0","end")

    mode=mode_option.get()

    if mode=="🤖 AI Chat":

        response=chat_with_ai(prompt)

        output_box.insert("1.0",response)

    else:

        paper=generate_paper(prompt)

        output_box.insert("1.0",paper)


def clear_output():

    prompt_box.delete("1.0","end")

    output_box.delete("1.0","end")


def save_as_txt():

    text=output_box.get("1.0","end").strip()

    if text=="":

        messagebox.showwarning(
            "Warning",
            "Nothing to save."
        )
        return

    file=filedialog.asksaveasfilename(

        defaultextension=".txt",

        filetypes=[("Text Files","*.txt")]

    )

    if file:

        save_txt(text,file)

        messagebox.showinfo(

            "Success",

            "TXT Saved Successfully."

        )


def save_as_pdf():

    text=output_box.get("1.0","end").strip()

    if text=="":

        messagebox.showwarning(

            "Warning",

            "Nothing to save."

        )

        return

    file=filedialog.asksaveasfilename(

        defaultextension=".pdf",

        filetypes=[("PDF Files","*.pdf")]

    )

    if not file:

        return

    save_pdf(text,file)

    encrypt=messagebox.askyesno(

        "Encrypt PDF",

        "Do you want to encrypt the PDF?"

    )

    if encrypt:

        dialog=ctk.CTkInputDialog(

            text="Enter Password",

            title=""
         )

# ==========================
# HEADER
# ==========================

header = ctk.CTkFrame(
    master=window,
    height=110,
    corner_radius=0,
    fg_color="#101828"
)

header.grid(
    row=0,
    column=0,
    sticky="ew"
)

header.grid_columnconfigure(0, weight=1)

title = ctk.CTkLabel(
    master=header,
    text="NEXUS AI",
    font=("Segoe UI", 34, "bold")
)

title.pack(
    pady=(15,0)
)

subtitle = ctk.CTkLabel(
    master=header,
    text="AI Assistant for Everything",
    font=("Segoe UI",15),
    text_color="gray75"
)

subtitle.pack(
    pady=(0,15)
)

# ==========================
# MAIN CARD
# ==========================

main_frame = ctk.CTkFrame(
    master=window,
    corner_radius=20,
    fg_color="#111827",
    border_width=2,
    border_color="#1E3A8A"
)

main_frame.grid(
    row=1,
    column=0,
    padx=25,
    pady=20,
    sticky="nsew"
)

main_frame.grid_columnconfigure(0, weight=1)
main_frame.grid_rowconfigure(4, weight=1)

# ==========================
# PROMPT
# ==========================

prompt_label = ctk.CTkLabel(
    master=main_frame,
    text="Enter Prompt",
    font=("Segoe UI",18,"bold")
)

prompt_label.grid(
    row=0,
    column=0,
    sticky="w",
    padx=25,
    pady=(20,8)
)

prompt_box = ctk.CTkTextbox(
    master=main_frame,
    height=100,
    corner_radius=15,
    font=("Segoe UI",15),
    fg_color="#0B1220",
    border_width=1,
    border_color="#1F2937"
)

prompt_box.grid(
    row=1,
    column=0,
    padx=25,
    sticky="ew"
)

# ==========================
# ACTION BAR
# ==========================

action_bar = ctk.CTkFrame(
    master=main_frame,
    fg_color="transparent"
)

action_bar.grid(
    row=2,
    column=0,
    pady=18
)

mode_option = ctk.CTkOptionMenu(
    master=action_bar,
    values=[
        "🤖 AI Chat",
        "📝 Question Paper"
    ],
    width=220,
    height=42
)

mode_option.pack(
    side="left",
    padx=(0,15)
)

generate_button = ctk.CTkButton(
    master=action_bar,
    text="🚀 Generate",
    width=220,
    height=45,
    font=("Segoe UI",16,"bold"),
    fg_color="#2563EB",
    hover_color="#1D4ED8",
    text_color="white",
    command=generate
)

generate_button.pack(
    side="left"
)

# ==========================
# RESPONSE
# ==========================

output_label = ctk.CTkLabel(
    master=main_frame,
    text="Response",
    font=("Segoe UI",18,"bold")
)

output_label.grid(
    row=4,
    column=0,
    sticky="w",
    padx=25,
    pady=(0,8)
)

output_box = ctk.CTkTextbox(
    master=main_frame,
    height=180,
    corner_radius=15,
    font=("Consolas",14),
    fg_color="#0B1220",
    border_width=1,
    border_color="#1F2937" 
    
)

output_box.grid(
    row=5,
    column=0,
    padx=25,
    pady=(0,20),
    sticky="nsew"
)

# ==========================
# BOTTOM BAR
# ==========================

bottom_bar = ctk.CTkFrame(
    master=main_frame,
    fg_color="transparent"
)

bottom_bar.grid(
    row=6,
    column=0,
    pady=(0,20)
)

save_txt_btn = ctk.CTkButton(
    master=bottom_bar,
    text="💾 Save TXT",
    width=180,
    height=42,
    fg_color="#1E3A8A",
    hover_color="#2563EB",
    command=save_as_txt
)

save_txt_btn.pack(
    side="left",
    padx=8
)

save_pdf_btn = ctk.CTkButton(
    master=bottom_bar,
    text="📄 Save PDF",
    width=180,
    height=42,
    fg_color="#1E3A8A",
    hover_color="#2563EB",
    command=save_as_pdf
)

save_pdf_btn.pack(
    side="left",
    padx=8
)

clear_btn = ctk.CTkButton(
    master=bottom_bar,
    text="🗑 Clear",
    width=180,
    height=42,
    fg_color="#B22222",
    hover_color="#8B0000",
    command=clear_output
)

clear_btn.pack(
    side="left",
    padx=8
)

# ==========================
# STATUS BAR
# ==========================

status = ctk.CTkLabel(
    master=window,
    text="● Ready",
    text_color="#55ff55",
    font=("Segoe UI",12)
)

status.grid(
    row=2,
    column=0,
    pady=(0,10)
)

# ==========================
# HEADER
# ==========================

header = ctk.CTkFrame(
    master=window,
    height=125,
    fg_color="#0D1424",
    corner_radius=0
)

header.grid(
    row=0,
    column=0,
    sticky="ew"
)

header.grid_propagate(False)

header.grid_columnconfigure(2, weight=1)

# ---------- Logo ----------

logo_frame = ctk.CTkFrame(
    master=header,
    width=90,
    height=90,
    fg_color="#111827",
    corner_radius=15
)

logo_frame.place(
   x=30,
   y=12
)

logo_frame.grid_propagate(False)

logo_label = ctk.CTkLabel(
    master=logo_frame,
    image=logo,
    text=""
)

logo_label.place(
    relx=0.5,
    rely=0.5,
    anchor="center"
)

# ---------- Title ----------

title = ctk.CTkLabel(
    master=header,
    text="Nexus AI",
    font=("Segoe UI",34,"bold"),
    text_color="white"
)

title.place(
    x=145,
    y=22
)

subtitle = ctk.CTkLabel(
    master=header,
    text="AI Assistant for Everything",
    font=("Segoe UI",16),
    text_color="#9CA3AF"
)

subtitle.place(
    x=148,
    y=68
)

# ---------- Neon Line ----------

line = ctk.CTkFrame(
    master=window,
    height=2,
    fg_color="#3B14C9",
    corner_radius=0
)

line.grid(
    row=1,
    column=0,
    sticky="ew"
)

# ==========================
# MAIN CARD
# ==========================

main_frame = ctk.CTkFrame(
    master=window,
    corner_radius=20,
    fg_color="#111827",
    border_width=2,
    border_color="#1E3A8A"
)

main_frame.grid(
    row=2,
    column=0,
    padx=25,
    pady=20,
    sticky="nsew"
)

main_frame.grid_columnconfigure(0, weight=1)
main_frame.grid_rowconfigure(4, weight=1)

# ==========================
# PROMPT
# ==========================

prompt_label = ctk.CTkLabel(
    master=main_frame,
    text="Enter Prompt",
    font=("Segoe UI",18,"bold")
)

prompt_label.grid(
    row=0,
    column=0,
    sticky="w",
    padx=25,
    pady=(20,8)
)

prompt_box = ctk.CTkTextbox(
    master=main_frame,
    height=100,
    corner_radius=15,
    font=("Segoe UI",15),
    fg_color="#0B1220",
    border_width=1,
    border_color="#1F2937"
)

prompt_box.grid(
    row=1,
    column=0,
    padx=25,
    sticky="ew"
)

# ==========================
# ACTION BAR
# ==========================

action_bar = ctk.CTkFrame(
    master=main_frame,
    fg_color="transparent"
)

action_bar.grid(
    row=2,
    column=0,
    pady=18
)

mode_option = ctk.CTkOptionMenu(
    master=action_bar,
    values=[
        "🤖 AI Chat",
        "📝 Question Paper"
    ],
    width=220,
    height=42
)

mode_option.pack(
    side="left",
    padx=(0,15)
)

generate_button = ctk.CTkButton(
    master=action_bar,
    text="🚀 Generate",
    width=220,
    height=45,
    font=("Segoe UI",16,"bold"),
    fg_color="#2563EB",
    hover_color="#1D4ED8",
    text_color="white",
    command=generate
)

generate_button.pack(
    side="left"
)

# ==========================
# RESPONSE
# ==========================

output_label = ctk.CTkLabel(
    master=main_frame,
    text="Response",
    font=("Segoe UI",18,"bold")
)

output_label.grid(
    row=4,
    column=0,
    sticky="w",
    padx=25,
    pady=(0,8)
)

output_box = ctk.CTkTextbox(
    master=main_frame,
    height=180,
    corner_radius=15,
    font=("Consolas",14),
    fg_color="#0B1220",
    border_width=1,
    border_color="#1F2937" 
    
)

output_box.grid(
    row=5,
    column=0,
    padx=25,
    pady=(0,20),
    sticky="nsew"
)

# ==========================
# BOTTOM BAR
# ==========================

bottom_bar = ctk.CTkFrame(
    master=main_frame,
    fg_color="transparent"
)

bottom_bar.grid(
    row=6,
    column=0,
    pady=(0,20)
)

save_txt_btn = ctk.CTkButton(
    master=bottom_bar,
    text="💾 Save TXT",
    width=180,
    height=42,
    fg_color="#1E3A8A",
    hover_color="#2563EB",
    command=save_as_txt
)

save_txt_btn.pack(
    side="left",
    padx=8
)

save_pdf_btn = ctk.CTkButton(
    master=bottom_bar,
    text="📄 Save PDF",
    width=180,
    height=42,
    fg_color="#1E3A8A",
    hover_color="#2563EB",
    command=save_as_pdf
)

save_pdf_btn.pack(
    side="left",
    padx=8
)

clear_btn = ctk.CTkButton(
    master=bottom_bar,
    text="🗑 Clear",
    width=180,
    height=42,
    fg_color="#B22222",
    hover_color="#8B0000",
    command=clear_output
)

clear_btn.pack(
    side="left",
    padx=8
)

# ==========================
# STATUS BAR
# ==========================

status = ctk.CTkLabel(
    master=window,
    text="● Ready",
    text_color="#55ff55",
    font=("Segoe UI",12)
)

status.grid(
    row=3,
    column=0,
    pady=(0,10)
)

window.mainloop()