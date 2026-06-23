```markdown
# ⚡ Interactive Circuit Builder: DC Motor Starter

Welcome to the Interactive Circuit Builder! This is a web-based educational tool built with Python and Streamlit. It allows users to drag and drop electrical components into a schematic diagram to successfully wire a DC Motor Starter Circuit.

## ✨ Features
* **Interactive Drag-and-Drop:** Built using custom HTML/JS embedded within Streamlit.
* **Real-time Feedback:** Components snap into place and provide visual cues (red flashes for incorrect drops).
* **Automatic Validation:** The app alerts the user automatically once all 21 components are placed correctly.
* **Organized Toolboxes:** Components are categorized into "Power / Control" and "Resistors / Timers" for easier navigation.

## 🚀 How to Run Locally

If you want to run this app on your own computer, follow these steps:

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/YOUR_USERNAME/YOUR_REPOSITORY_NAME.git](https://github.com/YOUR_USERNAME/YOUR_REPOSITORY_NAME.git)
   cd YOUR_REPOSITORY_NAME

```

2. **Install the required dependencies:**
Make sure you have Python installed, then run:
```bash
pip install -r requirements.txt

```


3. **Run the application:**
```bash
streamlit run app.py

```



## 📂 File Structure

* `app.py`: The main Python script that generates the Streamlit application.
* `requirements.txt`: Contains the required Python libraries (`streamlit`).
* `bg_gaps.jpg`: The background schematic image with blank gaps.
* `*.png` files: The individual draggable component images (e.g., fuses, switches, timers).

---

## 🛠️ How to Customize and Edit the Code

If you want to fork this project and change it to build a completely different circuit (or just tweak the current one), here are the exact places in `app.py` you need to modify:

### 1. Changing the Background Image

To use a different circuit schematic, replace `bg_gaps.jpg` with your own image.

* **Where to change in code:** Update the filename in this line:
`bg_b64 = get_base64_image("bg_gaps.jpg")`

### 2. Adding or Removing Components

If you want to use different draggable pieces, add your new images to the folder.

* **Where to change in code:** Update the `component_files` dictionary to reflect your new filenames.
```python
component_files = {
    "NewPart": "NewPart.png", 
    # Add or remove items here...
}

```


* **Adjusting the Toolboxes:** The app splits components into the Left and Right panels. If you change the total number of items, adjust this split:
```python
left_components = items_list[:11] # Adjust the '11' to split the list differently
right_components = items_list[11:]

```



### 3. Adjusting the Drop Zones (The Gaps)

If you change the background image, the "gaps" where users drop the components will need to be moved.

* **Where to change in code:** Look for the **CSS payload** section labeled `/* 21 GAP COORDINATES & SIZES */`.
* **How it works:** You will need to change the `top`, `left`, `width`, and `height` percentages for each ID.
```css
#gap-F1 { top: 22.65%; left: 6.03%; width: 3.5%; height: 9%; }

```


* *Tip: Use percentages rather than pixels so the circuit scales nicely on different screen sizes!*

### 4. Changing the Total Number of Required Pieces

Currently, the app requires 21 components to trigger the "Congratulations" alert. If your new circuit uses fewer or more components, you must update the JavaScript logic.

* **Where to change in code:** Find the `checkSuccess()` JavaScript function near the bottom.
* **What to change:** Change `21` to your new total number of drop zones.
```javascript
if (completed === 21) { // Change 21 to your new total
    setTimeout(function() {
        alert("Congratulations! You have successfully wired the circuit!");
    }, 300);
}

```



```

---

### **How to add this to your GitHub Repository:**

1. Go to your repository on GitHub.
2. Click the **Add file** button near the top and select **Create new file**.
3. Name the file exactly **`README.md`** (all caps for README, lowercase for .md).
4. Paste all the code block text from above into the text editor.
5. *(Optional but recommended)*: Change the placeholder URLs in the "How to Run Locally" section to match your actual GitHub link.
6. Click the green **Commit changes** button. 

GitHub will instantly render this markdown file as a beautiful, formatted instruction manual on the front page of your project!

```
