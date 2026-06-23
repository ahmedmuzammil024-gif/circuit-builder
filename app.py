import streamlit as st
import streamlit.components.v1 as components
import base64
import os

# --- PAGE CONFIGURATION ---
st.set_page_config(page_title="Circuit Builder", layout="wide")
st.title("Interactive Circuit Builder: DC Motor Starter")
st.write("Drag the components from the toolboxes into the correct gaps in the circuit schematic.")

# --- FILE PATH FIX ---
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))

def get_base64_image(filename):
    """Reads a local image file and converts it to a base64 string."""
    path = os.path.join(SCRIPT_DIR, filename)
    if os.path.exists(path):
        with open(path, "rb") as image_file:
            encoded_string = base64.b64encode(image_file.read()).decode()
        return f"data:image/png;base64,{encoded_string}" 
    else:
        print(f"WARNING: Could not find image at {path}")
        return ""

# --- LOAD IMAGES ---
bg_b64 = get_base64_image("bg_gaps.jpg") 

component_files = {
    "1TD": "1TD.png", "2TD": "2TD.png", "2TD_c": "2TD_c.png", "3TD": "3TD.png",
    "FL": "FL.png", "L": "L.png", "F1": "F1.png", "F2": "F2.png",
    "F3": "F3.png", "F4": "F4.png", "M_1": "M_1.png", "M1": "M1.png", "M2": "M2.png",
    "OL": "OL.png", "OL_1": "OL_1.png", "Radj": "Radj.png", "Rf": "Rf.png",
    "Rstart": "Rstart.png", "Start": "Start.png", "sw1": "sw1.png", "sw2": "sw2.png"
}

# --- SPLIT COMPONENTS INTO LEFT AND RIGHT PANELS ---
items_list = list(component_files.items())
left_components = items_list[:11]
right_components = items_list[11:]

def generate_toolbox_html(comp_list):
    html = ""
    for comp_id, filename in comp_list:
        img_b64 = get_base64_image(filename)
        html += f'''
            <div class="comp-container" title="{comp_id}">
                <img src="{img_b64}" class="draggable-comp" draggable="true" ondragstart="drag(event)" id="comp-{comp_id}">
            </div>
        '''
    return html

left_html = generate_toolbox_html(left_components)
right_html = generate_toolbox_html(right_components)

# --- HTML / CSS / JAVASCRIPT PAYLOAD ---
interactive_html = f"""
<!DOCTYPE html>
<html>
<head>
<style>
    body {{ 
        display: flex; 
        flex-direction: row;
        justify-content: space-between; 
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; 
        margin: 0; 
        padding: 0; 
        background-color: transparent;
        color: #333;
        width: 100%;
    }}
    
    /* Shared Toolbox Styles */
    .toolbox {{
        width: 260px;
        background-color: #ffffff;
        padding: 20px;
        height: 800px; 
        overflow-y: auto; 
        z-index: 10;
        flex-shrink: 0;
    }}

    #left-toolbox {{
        border-right: 2px solid #e2e8f0;
        box-shadow: 4px 0 15px rgba(0,0,0,0.03);
    }}

    #right-toolbox {{
        border-left: 2px solid #e2e8f0;
        box-shadow: -4px 0 15px rgba(0,0,0,0.03);
    }}
    
    .component-grid {{
        display: grid;
        grid-template-columns: repeat(2, 1fr);
        gap: 12px;
        margin-top: 15px;
    }}
    
    .comp-container {{
        display: flex;
        align-items: center;
        justify-content: center;
        padding: 15px 10px;
        border: 2px solid #edf2f7;
        border-radius: 8px;
        background: #f8fafc;
        transition: all 0.2s ease;
        min-height: 60px;
    }}
    .comp-container:hover {{ 
        transform: translateY(-2px); 
        border-color: #3b82f6; 
        box-shadow: 0 4px 6px rgba(59, 130, 246, 0.1);
    }}
    
    .draggable-comp {{
        max-width: 100%; 
        max-height: 55px;
        cursor: grab;
        object-fit: contain;
    }}
    .draggable-comp:active {{ cursor: grabbing; }}
    
    /* Force the dropped component to stretch flush to the edges of the drop zone */
    .gap .draggable-comp {{
        max-height: none;
        max-width: none;
        width: 100%;
        height: 100%;
        object-fit: fill; 
        margin: 0;
        padding: 0;
        border-radius: 0;
    }}
    
    /* Main Circuit Area */
    #main-wrapper {{
        flex-grow: 1;
        display: flex;
        justify-content: center; 
        align-items: center;     
        padding: 20px;
        height: 800px;           
        overflow: hidden;        
    }}

    #circuit-area {{ 
        position: relative; 
        display: inline-block;   
    }}
    
    #circuit-bg {{ 
        max-height: 780px;       
        width: auto;             
        max-width: 100%;
        display: block;
        border-radius: 8px; 
        box-shadow: 0 10px 25px rgba(0,0,0,0.05); 
        background-color: white; 
    }}
    
    /* Base Gap Style */
    .gap {{
        position: absolute;
        border: 2px dashed #cbd5e1;
        background-color: rgba(241, 245, 249, 0.6);
        display: flex;
        align-items: center;
        justify-content: center;
        border-radius: 4px;
        transition: all 0.2s ease;
        transform: translate(-50%, -50%); 
    }}
    
    /* =========================================
       21 GAP COORDINATES & SIZES 
       ========================================= */
       
    /* 1. TALL & NARROW (Fuses & Switches) */
    #gap-F1 {{ top: 22.65%; left: 6.03%; width: 3.5%; height: 9%; }}
    #gap-F2 {{ top: 23.37%; left: 90.52%; width: 3.5%; height: 9%; }}
    #gap-F3 {{ top: 53.08%; left: 5.84%; width: 3.5%; height: 9%; }}
    #gap-F4 {{ top: 53.08%; left: 90.52%; width: 3.5%; height: 9%; }}
    #gap-sw1 {{ top: 13.15%; left: 6.1%; width: 3.5%; height: 8%; }}
    #gap-sw2 {{ top: 13.58%; left: 90.73%; width: 3.5%; height: 8%; }}

    /* 2. WIDE & SHORT (Resistors, Coils, Push Buttons) */
    #gap-Radj {{ top: 33.30%; left: 32.54%; width: 9%; height: 5%; }}
    #gap-Rf {{ top: 33.16%; left: 52.80%; width: 9%; height: 5%; }}
    #gap-L {{ top: 33.16%; left: 74.36%; width: 9%; height: 4%; }}
    #gap-Rstart {{ top: 43.81%; left: 33.84%; width: 14%; height: 5%; }}
    #gap-Start {{ top: 63.21%; left: 16.78%; width: 8%; height: 6%; }}

    /* 3. SQUARE-ISH (Coils, Contacts, Overloads) */
    #gap-1TD {{ top: 84.36%; left: 16.97%; width: 5.5%; height: 5.5%; }}
    #gap-2TD {{ top: 95%; left: 17.16%; width: 5.5%; height: 5.5%; }}
    #gap-2TD_c {{ top: 84.36%; left: 73.21%; width: 6%; height: 6%; }}
    #gap-3TD {{ top: 94.87%; left: 73.04%; width: 6%; height: 6%; }}
    #gap-FL {{ top: 33.30%; left: 12.72%; width: 6%; height: 6%; }}
    #gap-M_1 {{ top: 63.33%; left: 54.59%; width: 6%; height: 6%; }}
    #gap-M1 {{ top: 43.81%; left: 12.93%; width: 5.5%; height: 5.5%; }}
    #gap-M2 {{ top: 43.85%; left: 83.38%; width: 5.5%; height: 5.5%; }}
    #gap-OL {{ top: 43.59%; left: 74.94%; width: 8%; height: 4.5%; }}
    #gap-OL_1 {{ top: 62.95%; left: 83.77%; width: 5.5%; height: 5.5%; }}
    
    .correct {{ border-color: transparent !important; background-color: transparent !important; }}
    .incorrect {{ border-color: #ef4444 !important; background-color: rgba(239, 68, 68, 0.2) !important; box-shadow: 0 0 15px rgba(239, 68, 68, 0.5); }}
    
    button {{
        padding: 14px; background-color: #3b82f6; color: white; border: none;
        border-radius: 8px; cursor: pointer; font-weight: 600; font-size: 15px;
        width: 100%; margin-bottom: 10px; box-shadow: 0 4px 6px rgba(59, 130, 246, 0.2); transition: background-color 0.2s;
    }}
    button:hover {{ background-color: #2563eb; }}
</style>
</head>
<body>

    <div class="toolbox" id="left-toolbox">
        <button onclick="resetApp()">↻ Reset Circuit</button>
        <div style="text-align: center; color: #64748b; font-size: 14px; margin-bottom: 15px;">Power / Control</div>
        <div class="component-grid">
            {left_html}
        </div>
    </div>

    <div id="main-wrapper">
        <div id="circuit-area">
            <img id="circuit-bg" src="{bg_b64}" alt="Circuit Schematic">
            
            <div class="gap" id="gap-1TD" data-accept="comp-1TD" ondrop="drop(event)" ondragover="allowDrop(event)"></div>
            <div class="gap" id="gap-2TD" data-accept="comp-2TD" ondrop="drop(event)" ondragover="allowDrop(event)"></div>
            <div class="gap" id="gap-2TD_c" data-accept="comp-2TD_c" ondrop="drop(event)" ondragover="allowDrop(event)"></div>
            <div class="gap" id="gap-3TD" data-accept="comp-3TD" ondrop="drop(event)" ondragover="allowDrop(event)"></div>
            <div class="gap" id="gap-FL" data-accept="comp-FL" ondrop="drop(event)" ondragover="allowDrop(event)"></div>
            <div class="gap" id="gap-L" data-accept="comp-L" ondrop="drop(event)" ondragover="allowDrop(event)"></div>
            <div class="gap" id="gap-F1" data-accept="comp-F1" ondrop="drop(event)" ondragover="allowDrop(event)"></div>
            <div class="gap" id="gap-F2" data-accept="comp-F2" ondrop="drop(event)" ondragover="allowDrop(event)"></div>
            <div class="gap" id="gap-F3" data-accept="comp-F3" ondrop="drop(event)" ondragover="allowDrop(event)"></div>
            <div class="gap" id="gap-F4" data-accept="comp-F4" ondrop="drop(event)" ondragover="allowDrop(event)"></div>
            <div class="gap" id="gap-M_1" data-accept="comp-M_1" ondrop="drop(event)" ondragover="allowDrop(event)"></div>
            <div class="gap" id="gap-M1" data-accept="comp-M1" ondrop="drop(event)" ondragover="allowDrop(event)"></div>
            <div class="gap" id="gap-M2" data-accept="comp-M2" ondrop="drop(event)" ondragover="allowDrop(event)"></div>
            <div class="gap" id="gap-OL" data-accept="comp-OL" ondrop="drop(event)" ondragover="allowDrop(event)"></div>
            <div class="gap" id="gap-OL_1" data-accept="comp-OL_1" ondrop="drop(event)" ondragover="allowDrop(event)"></div>
            <div class="gap" id="gap-Radj" data-accept="comp-Radj" ondrop="drop(event)" ondragover="allowDrop(event)"></div>
            <div class="gap" id="gap-Rf" data-accept="comp-Rf" ondrop="drop(event)" ondragover="allowDrop(event)"></div>
            <div class="gap" id="gap-Rstart" data-accept="comp-Rstart" ondrop="drop(event)" ondragover="allowDrop(event)"></div>
            <div class="gap" id="gap-Start" data-accept="comp-Start" ondrop="drop(event)" ondragover="allowDrop(event)"></div>
            <div class="gap" id="gap-sw1" data-accept="comp-sw1" ondrop="drop(event)" ondragover="allowDrop(event)"></div>
            <div class="gap" id="gap-sw2" data-accept="comp-sw2" ondrop="drop(event)" ondragover="allowDrop(event)"></div>
        </div>
    </div>

    <div class="toolbox" id="right-toolbox">
        <div style="text-align: center; color: #64748b; font-size: 14px; margin-bottom: 15px; margin-top: 10px;">Resistors / Timers</div>
        <div class="component-grid">
            {right_html}
        </div>
    </div>

    <script>
        function allowDrop(ev) {{ ev.preventDefault(); }}
        function drag(ev) {{ ev.dataTransfer.setData("text", ev.target.id); }}

        function checkSuccess() {{
            // Count how many components have been correctly placed
            var completed = document.querySelectorAll('.gap.correct').length;
            // There are exactly 21 components to place
            if (completed === 21) {{
                // Slight delay so the final image renders before the browser alert blocks the page
                setTimeout(function() {{
                    alert("Congratulations! You have successfully wired the DC Motor Starter Circuit!");
                }}, 300);
            }}
        }}

        function drop(ev) {{
            ev.preventDefault();
            var data = ev.dataTransfer.getData("text");
            var draggedElement = document.getElementById(data);
            
            var targetElement = ev.target;
            if (targetElement.tagName === 'IMG' && targetElement.parentElement.classList.contains('gap')) {{
                targetElement = targetElement.parentElement; 
            }}

            if (targetElement.classList.contains("gap")) {{
                var expectedComponent = targetElement.getAttribute("data-accept");
                
                if (data === expectedComponent) {{
                    targetElement.innerHTML = ''; 
                    targetElement.appendChild(draggedElement);
                    targetElement.classList.add("correct");
                    targetElement.classList.remove("incorrect");
                    targetElement.style.border = "none"; 
                    targetElement.style.backgroundColor = "transparent";
                    
                    // Trigger the success check every time a correct piece is placed
                    checkSuccess();
                }} else {{
                    targetElement.classList.add("incorrect");
                    setTimeout(function() {{ targetElement.classList.remove("incorrect"); }}, 800);
                }}
            }}
        }}

        function resetApp() {{ location.reload(); }}
    </script>
</body>
</html>
"""

# Render the HTML block across the full width
components.html(interactive_html, height=850, width=None)