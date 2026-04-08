import tkinter as tk
from PIL import Image, ImageTk
from structure import Carousel

class StoryViewer:
    def __init__(self, root):
        self.root = root
        self.root.title("Social Media Story Viewer")
        self.root.geometry("450x650")
        self.root.config(bg="#F0F0F0")

        self.system = Carousel()
        self.system.load_default_stories()

        self.create_widgets()
        self.update_ui()

    def create_widgets(self):
        self.user_label = tk.Label(self.root, text="", font=("Arial", 14, "bold"), bg="#F0F0F0")
        self.user_label.pack(pady=15)

        self.viewer = tk.Canvas(self.root, width=350, height=450, bg="white", highlightthickness=1)
        self.viewer.pack(pady=5)

        nav_frame = tk.Frame(self.root, bg="#F0F0F0")
        nav_frame.pack(pady=20)

        self.btn_back = tk.Button(nav_frame, text="PREVIOUS", width=12, command=self.go_back)
        self.btn_back.pack(side=tk.LEFT, padx=20)

        self.btn_next = tk.Button(nav_frame, text="NEXT", width=12, command=self.go_forward)
        self.btn_next.pack(side=tk.LEFT, padx=20)

    def go_forward(self):
        self.system.move_forward()
        self.update_ui()

    def go_back(self):
        self.system.move_backward()
        self.update_ui()

    def update_ui(self):
        item = self.system.current
        if item:
            self.user_label.config(text=f"STORY BY: {item.user}")
            self.viewer.delete("all")
            
            try:
                img_open = Image.open(item.image_file)
                img_resización = img_open.resize((350, 450), Image.Resampling.LANCZOS)
                self.photo = ImageTk.PhotoImage(img_resización)
                self.viewer.create_image(175, 225, image=self.photo)
            except:
                self.viewer.create_rectangle(20, 20, 330, 430, outline="red", dash=(4,4))
                self.viewer.create_text(175, 225, text=f"Error loading:\n{item.image_file}", 
                                        fill="red", justify="center")

if __name__ == "__main__":
    root = tk.Tk()
    app = StoryViewer(root)
    root.mainloop()