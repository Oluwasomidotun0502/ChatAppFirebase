import os

project_name = "BrainWave ChatApp Firebase Setup Documentation"
intro_text = """Welcome to the BrainWave ChatApp project 

This project was part of my internship task at Brainwave Matrix Solutions, where I explored Firebase Hosting for the first time. 
The main goal was to deploy a simple static site (index.html) and make it live on the web.

This documentation provides a step-by-step guide to everything I did:

- Creating the project folder 🗂️
- Adding the index.html file 📝
- Installing and configuring Firebase CLI ⚙️
- Deploying the app to Firebase Hosting 🌐

Each step includes:

- Code snippets 💻 (so you can try it yourself)
- Screenshots 📸 (so you can visualize the process)

By the end, you’ll have a live hosted app just like mine.
"""

image_folder = "images"
code_placeholder = """# Example code snippet
console.log('Hello BrainWave ChatApp');
"""

# Collect and sort images
images = sorted([img for img in os.listdir(image_folder) if img.lower().endswith((".png", ".jpg", ".jpeg", ".gif"))])

with open("README.md", "w", encoding="utf-8") as f:
    f.write(f"# {project_name}\n\n")
    f.write(intro_text + "\n\n")
    
    if images:
        f.write("## Screenshots / Images\n\n")
        for img in images:
            f.write(f"![{img}]({image_folder}/{img})\n")
        f.write("\n")
    
    f.write("## Example Code\n\n")
    f.write(f"```javascript\n{code_placeholder}```\n")

print("README.md generated successfully!")
