# 🚀 Challenge: Build a PDF Report Generator

Want to take your project to the next level? Your challenge is to add a feature that lets users download an **"Official Valuation Certificate"** as a PDF!

## 🎯 The Goal
When a user predicts a car price, show a **"Download Report 📄"** button. Clicking it should download a professional PDF containing:
1.  **Car Details** (Model, Year, Kms, etc.)
2.  **Predicted Value** (Big & Bold)
3.  **"Certified by AI Workshop"** watermark/footer.

---

## 🛠️ Implementation Steps

### Step 1: Install the Library
We will use `fpdf`, a simple library to create PDFs.
```bash
pip install fpdf
```

### Step 2: Create the PDF Generator Function
Add this helper function to your `dashboard.py`:

```python
from fpdf import FPDF
import base64

def create_pdf(car_name, year, price, predicted_price):
    pdf = FPDF()
    pdf.add_page()
    
    # Title
    pdf.set_font("Arial", 'B', 16)
    pdf.cell(200, 10, txt="Car Valuation Certificate", ln=True, align='C')
    pdf.ln(10) # Line break
    
    # Car Details (Table-ish format)
    pdf.set_font("Arial", size=12)
    pdf.cell(200, 10, txt=f"Vehicle: {year} {car_name}", ln=True)
    pdf.cell(200, 10, txt=f"Original Price: {price} Lakhs", ln=True)
    
    pdf.ln(20) # Space before final price
    
    # Predicted Price (Big & Bold)
    pdf.set_font("Arial", 'B', 24)
    pdf.set_text_color(0, 128, 0) # Green color
    pdf.cell(200, 10, txt=f"Valuation: {predicted_price:.2f} Lakhs", ln=True, align='C')
    
    # Footer
    pdf.ln(30)
    pdf.set_font("Arial", 'I', 10)
    pdf.set_text_color(128, 128, 128) # Gray
    pdf.cell(200, 10, txt="Certified by GenAI Workshop", ln=True, align='C')
    
    return pdf.output(dest="S").encode("latin-1")
```

### Step 3: Add the Button to Dashboard
Inside your **Tab 1 ("Price Predictor")**, after the success message:

```python
if res.status_code == 200:
    # ... existing success code ...
    st.success(f"### Estimated Value: ₹{pred:.2f} Lakhs")

    # --- NEW: PDF Download Button ---
    pdf_bytes = create_pdf(name, year, price, pred)
    st.download_button(
        label="📄 Download Official Report",
        data=pdf_bytes,
        file_name="valuation_report.pdf",
        mime="application/pdf"
    )
```

---

## 🏆 Bonus Points
*   Can you include the **AI Upgrade Recommendations** in the PDF too? (Hint: You'll need to pass the AI response text to the `create_pdf` function).
*   Can you add a **Company Logo** to the top left?

Good luck! 🚀
