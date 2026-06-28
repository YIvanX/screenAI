import tkinter as tk
from tkinter import messagebox
import threading
import keyboard
import markdown
from tkinterweb import HtmlFrame

from screenshot_module import take_screenshot
from vision_gemini import analyze_image_and_summarize
from saveAnalysis import save_analysis
import winsound

def play_capture_feedback():
    winsound.PlaySound("SystemAsterisk", winsound.SND_ALIAS | winsound.SND_ASYNC)
    
def restore_window():
    root.after(0, lambda: root.state("normal"))
    root.after(50, lambda: root.deiconify())
    root.after(100, lambda: root.lift())
    root.after(150, lambda: root.attributes("-topmost", True))
    root.after(250, lambda: root.attributes("-topmost", False))
    root.after(300, lambda: root.focus_force())
    
def process_capture():
    try:
        image_path = take_screenshot()
        markdown_result = analyze_image_and_summarize(image_path)
        save_analysis(markdown_result)
        html_result = markdown.markdown(markdown_result, extensions=["fenced_code", "tables"])

        def update_ui():
            restore_window()
            viewer.load_html(html_result)

        root.after(0, update_ui)

    except Exception as e:
        def show_error():
            root.deiconify()
            root.lift()
            root.focus_force()
            messagebox.showerror("Error", str(e))
        root.after(0, show_error)

def trigger_hotkey():
    play_capture_feedback()
    threading.Thread(target=process_capture, daemon=True).start()

def minimize_app():
    root.iconify()

root = tk.Tk()
root.title("ScreenAI")
root.geometry("900x700")

top_frame = tk.Frame(root)
top_frame.pack(fill="x", pady=10)

capture_btn = tk.Button(top_frame, text="Capturar ahora", command=trigger_hotkey)
capture_btn.pack(side="left", padx=10)

minimize_btn = tk.Button(top_frame, text="Minimizar", command=minimize_app)
minimize_btn.pack(side="left", padx=10)

viewer = HtmlFrame(root)
viewer.pack(fill="both", expand=True, padx=10, pady=10)

# Atajo global: funciona aunque la app esté minimizada
keyboard.add_hotkey("ctrl+shift+s", trigger_hotkey)

root.mainloop()