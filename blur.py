import cv2
import numpy as np
import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk
import os

class BlurDetector:
    def __init__(self, root):
        self.root = root
        self.root.title("Blur Detection")
        self.root.geometry("600x500")
        
        # Initialize variables
        self.img = None
        self.laplacian_var = 0.0
        self.blur_threshold = 15.0
        
        # Create simple GUI
        self.create_widgets()
        
        # Load default image if available
        if os.path.exists("cupcakeCLEAR.jpg"):
            self.process_image("cupcakeCLEAR.jpg")
    
    def browse_image(self):
        """Browse and select an image file"""
        file_path = filedialog.askopenfilename(
            title="Select Image",
            filetypes=[("Image files", "*.jpg *.jpeg *.png *.bmp")]
        )
        if file_path:
            self.process_image(file_path)
    
    def process_image(self, image_path):
        """Process image and calculate Laplacian variance"""
        try:
            # code implementation
            self.img = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
            if self.img is None:
                raise FileNotFoundError("Could not load image")
            
            # Calculate Laplacian variance
            self.laplacian_var = cv2.Laplacian(self.img, cv2.CV_64F).var()
            
            # Update display
            self.update_display()
            
        except Exception as e:
            messagebox.showerror("Error", f"Error: {str(e)}")
    
    def cv2_to_tkinter(self, cv_image):
        """Convert OpenCV image to Tkinter format"""
        pil_image = Image.fromarray(cv_image)
        pil_image.thumbnail((300, 300), Image.Resampling.LANCZOS)
        return ImageTk.PhotoImage(pil_image)
    
    def update_display(self):
        """Update the display with results"""
        if self.img is not None:
            # Display image
            self.photo = self.cv2_to_tkinter(self.img)
            self.image_label.configure(image=self.photo)
            self.image_label.image = self.photo
            
            # Update variance
            self.variance_label.config(text=f"Laplacian Variance: {self.laplacian_var:.2f}")
            
            # Update status (your logic)
            if self.laplacian_var < self.blur_threshold:
                status = "BLURRY"
                color = "red"
            else:
                status = "SHARP"
                color = "green"
            
            self.status_label.config(text=f"Result: {status}", fg=color)
    
    def create_widgets(self):
        """Create simple GUI widgets"""
        # Title
        title = tk.Label(self.root, text="Blur Detection", 
                        font=("Arial", 16, "bold"))
        title.pack(pady=10)
        
        # Browse button
        browse_btn = tk.Button(self.root, text="Select Image", 
                            command=self.browse_image,
                            font=("Arial", 12), bg='lightblue', width=15)
        browse_btn.pack(pady=10)
        
        # Image display
        self.image_label = tk.Label(self.root, text="No image loaded", 
                                bg='lightgray', width=40, height=15)
        self.image_label.pack(pady=10)
        
        # Results
        results_frame = tk.Frame(self.root)
        results_frame.pack(pady=20)
        
        # Variance display
        self.variance_label = tk.Label(results_frame, text="Laplacian Variance: --", 
                                    font=("Arial", 12))
        self.variance_label.pack(pady=5)
        
        # Status display
        self.status_label = tk.Label(results_frame, text="Result: --", 
                                    font=("Arial", 14, "bold"))
        self.status_label.pack(pady=5)
        
        # Threshold info
        threshold_info = tk.Label(results_frame, 
                                text=f"Threshold: {self.blur_threshold} (values below = blurry)", 
                                font=("Arial", 10), fg='gray')
        threshold_info.pack(pady=5)

def main():
    root = tk.Tk()
    app = BlurDetector(root)
    root.mainloop()

if __name__ == "__main__":
    main()