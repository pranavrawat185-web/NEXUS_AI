import customtkinter as ctk
from tkinter import filedialog, messagebox
from google import genai

from config import API_KEY
from chatbot import chat_with_ai
from generator import generate_paper
from save import save_txt, save_pdf
from encrypt import encrypt_pdf

# ==========================
# APP SETTINGS
# ==========================

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

client = genai.Client(api_key=API_KEY)

# ==========================
# WINDOW
# ==========================

window = ctk.CTk()

window.title("Nexus AI")

window.geometry("1400x900")

window.minsize(1200,750)

window.grid_columnconfigure(0, weight=1)
window.grid_rowconfigure(1, weight=1)

# ==========================
# FUNCTIONS
# ==========================

def generate():

    prompt = prompt_box.get("1.0", "end").strip()

    if prompt == "":
        messagebox.showwarning(
            "Warning",
            "Please enter a prompt."
        )
        return

    output_box.delete("1.0", "end")

    mode = mode_option.get()

    try:

        if mode == "🤖 AI Chat":

            response = chat_with_ai(prompt)

            output_box.insert("1.0", response)

        else:

            paper = generate_paper(prompt)

            output_box.insert("1.0", paper)

        status_label.configure(
            text="🟢 Ready",
            text_color="#4CAF50"
        )

    except Exception as e:

        output_box.insert(
            "1.0",
            str(e)
        )

        status_label.configure(
            text="🔴 Error",
            text_color="red"
        )


def clear_output():

    prompt_box.delete("1.0", "end")

    output_box.delete("1.0", "end")

    status_label.configure(
        text="🟢 Ready",
        text_color="#4CAF50"
    )


def save_as_txt():

    text = output_box.get("1.0","end").strip()

    if text == "":

        messagebox.showwarning(
            "Warning",
            "Nothing to save."
        )
        return

    file = filedialog.asksaveasfilename(

        defaultextension=".txt",

        filetypes=[("Text File","*.txt")]

    )

    if file:

        save_txt(text,file)

        messagebox.showinfo(
            "Success",
            "TXT Saved Successfully."
        )


def save_as_pdf():

    text = output_box.get("1.0","end").strip()

    if text == "":

        messagebox.showwarning(
            "Warning",
            "Nothing to save."
        )
        return

    file = filedialog.asksaveasfilename(

        defaultextension=".pdf",

        filetypes=[("PDF File","*.pdf")]

    )

    if not file:
        return

    save_pdf(text,file)

    encrypt = messagebox.askyesno(

        "Encrypt PDF",

        "Do you want to encrypt this PDF?"

    )

    if encrypt:

        dialog = ctk.CTkInputDialog(

            title="Encryption",

            text="Enter Password"

        )

        password = dialog.get_input()

        if password:

            encrypt_pdf(

                file,

                file.replace(".pdf","_encrypted.pdf"),

                password

            )

            messagebox.showinfo(

                "Success",

                "Encrypted PDF Saved."

            )

# =====================================================
# HEADER
# =====================================================

header = ctk.CTkFrame(
    master=window,
    height=110,
    fg_color="#111827",
    corner_radius=0
)

header.grid(
    row=0,
    column=0,
    sticky="ew"
)

header.grid_propagate(False)

header.grid_columnconfigure(0, weight=1)

title = ctk.CTkLabel(
    master=header,
    text="NEXUS AI",
    font=("Segoe UI", 34, "bold"),
    text_color="white"
)

title.pack(
    pady=(18,0)
)

subtitle = ctk.CTkLabel(
    master=header,
    text="AI Assistant for Everything",
    font=("Segoe UI",15),
    text_color="#A1A1AA"
)

subtitle.pack(
    pady=(2,15)
)

# =====================================================
# MAIN CONTAINER
# =====================================================

main_frame = ctk.CTkFrame(
    master=window,
    corner_radius=20,
    border_width=1,
    border_color="#2A2A2A"
)

main_frame.grid(
    row=1,
    column=0,
    padx=25,
    pady=10,
    sticky="nsew"
)

main_frame.grid_columnconfigure(0, weight=1)
main_frame.grid_rowconfigure(5, weight=1)

# =====================================================
# PROMPT
# =====================================================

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
    height=120,
    corner_radius=15,
    font=("Segoe UI",15)
)

prompt_box.grid(
    row=1,
    column=0,
    padx=25,
    sticky="ew"
)

# =====================================================
# ACTION BAR
# =====================================================

action_bar = ctk.CTkFrame(
    master=main_frame,
    fg_color="transparent"
)

action_bar.grid(
    row=2,
    column=0,
    pady=20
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
    command=generate
)

generate_button.pack(
    side="left"
)

# =====================================================
# RESPONSE
# =====================================================

response_label = ctk.CTkLabel(
    master=main_frame,
    text="Response",
    font=("Segoe UI",18,"bold")
)

response_label.grid(
    row=3,
    column=0,
    sticky="w",
    padx=25,
    pady=(10,8)
)

output_box = ctk.CTkTextbox(
    master=main_frame,
    corner_radius=15,
    font=("Consolas",14)
)

output_box.grid(
    row=4,
    column=0,
    padx=25,
    pady=(0,20),
    sticky="nsew"
)

# =====================================================
# BOTTOM TOOLBAR
# =====================================================

toolbar = ctk.CTkFrame(
    master=main_frame,
    fg_color="transparent"
)

toolbar.grid(
    row=5,
    column=0,
    pady=(0,20)
)

save_txt_btn = ctk.CTkButton(
    master=toolbar,
    text="💾 Save TXT",
    width=170,
    height=42,
    command=save_as_txt
)

save_txt_btn.pack(
    side="left",
    padx=8
)

save_pdf_btn = ctk.CTkButton(
    master=toolbar,
    text="📄 Save PDF",
    width=170,
    height=42,
    command=save_as_pdf
)

save_pdf_btn.pack(
    side="left",
    padx=8
)

clear_btn = ctk.CTkButton(
    master=toolbar,
    text="🗑 Clear",
    width=170,
    height=42,
    fg_color="#B91C1C",
    hover_color="#991B1B",
    command=clear_output
)

clear_btn.pack(
    side="left",
    padx=8
)

# =====================================================
# STATUS BAR
# =====================================================

status_label = ctk.CTkLabel(
    master=window,
    text="🟢 Ready",
    font=("Segoe UI",12),
    text_color="#4CAF50"
)

status_label.grid(
    row=2,
    column=0,
    pady=(0,10)
)

# =====================================================
# START APPLICATION
# =====================================================

window.mainloop()
