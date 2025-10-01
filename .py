import tkinter as tk
from tkinter import messagebox
import openpyxl
from openpyxl.styles import PatternFill, Font
import re
from datetime import datetime

class IMEIApp:
    def __init__(self, root):
        self.root = root
        self.root.title("IMEI Scanner App")
        self.root.geometry("600x400")
        
        # List to store IMEI numbers and their status
        self.imei_list = []
        
        # GUI Elements
        self.label = tk.Label(root, text="Enter or scan IMEI (15 digits, starts with 89):")
        self.label.pack(pady=10)
        
        self.imei_entry = tk.Entry(root, width=30)
        self.imei_entry.pack(pady=5)
        
        self.add_button = tk.Button(root, text="Add IMEI", command=self.add_imei)
        self.add_button.pack(pady=5)
        
        self.export_button = tk.Button(root, text="Export to Excel", command=self.export_to_excel)
        self.export_button.pack(pady=5)
        
        # Text area for displaying IMEI list
        self.display = tk.Text(root, height=10, width=50)
        self.display.pack(pady=10)
        
        # Error label
        self.error_label = tk.Label(root, text="", fg="red")
        self.error_label.pack(pady=5)
        
    def validate_imei(self, imei):
        # Validate IMEI: 15 digits, starts with 89
        return bool(re.match(r'^89[0-9]{13}$', imei))
    
    def is_duplicate(self, imei):
        # Check if IMEI already exists in the list
        return any(item['imei'] == imei for item in self.imei_list)
    
    def add_imei(self):
        imei = self.imei_entry.get().strip()
        self.error_label.config(text="")
        
        if not self.validate_imei(imei):
            self.error_label.config(text="Invalid IMEI! Must be 15 digits and start with 89.")
            return
        
        is_duplicate = self.is_duplicate(imei)
        self.imei_list.append({'imei': imei, 'is_duplicate': is_duplicate})
        self.update_display()
        self.imei_entry.delete(0, tk.END)
        
    def update_display(self):
        # Clear and update the text display
        self.display.delete(1.0, tk.END)
        self.display.insert(tk.END, "IMEI\t\tStatus\n")
        self.display.insert(tk.END, "-" * 40 + "\n")
        
        for item in self.imei_list:
            status = "Duplicate" if item['is_duplicate'] else "Unique"
            self.display.insert(tk.END, f"{item['imei']}\t{status}\n")
            if item['is_duplicate']:
                # Highlight duplicate lines (simplified, using tags would be better)
                self.display.insert(tk.END, f"{'-' * 40}\n")
    
    def export_to_excel(self):
        if not self.imei_list:
            messagebox.showwarning("Warning", "No IMEI numbers to export!")
            return
        
        # Create new workbook
        wb = openpyxl.Workbook()
        ws = wb.active
        ws.title = "IMEI Records"
        
        # Add headers
        ws['A1'] = "IMEI"
        ws['B1'] = "Status"
        ws['A1'].font = ws['B1'].font = Font(bold=True)
        
        # Red fill for duplicates
        red_fill = PatternFill(start_color="FFCCCC", end_color="FFCCCC", fill_type="solid")
        
        # Add data
        for idx, item in enumerate(self.imei_list, start=2):
            ws[f'A{idx}'] = item['imei']
            ws[f'B{idx}'] = "Duplicate" if item['is_duplicate'] else "Unique"
            if item['is_duplicate']:
                ws[f'A{idx}'].fill = ws[f'B{idx}'].fill = red_fill
        
        # Auto-adjust column widths
        for col in ws.columns:
            max_length = 0
            column = col[0].column_letter
            for cell in col:
                try:
                    if len(str(cell.value)) > max_length:
                        max_length = len(str(cell.value))
                except:
                    pass
            adjusted_width = max_length + 2
            ws.column_dimensions[column].width = adjusted_width
        
        # Save file with timestamp
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"imei_records_{timestamp}.xlsx"
        wb.save(filename)
        messagebox.showinfo("Success", f"Exported to {filename}")

if __name__ == "__main__":
    root = tk.Tk()
    app = IMEIApp(root)
    root.mainloop()