# ewue – Python Practice Repository

Welcome! This guide will walk you through how to **clone this repository to your computer** using **Visual Studio Code (VS Code)**. Cloning means downloading a copy of the repository from GitHub and saving it in a folder on your PC so you can open, edit, and run the files locally.

---

## 📋 Prerequisites

Before you start, make sure you have:

- ✅ [Git](https://git-scm.com/downloads) installed on your computer
- ✅ [Visual Studio Code](https://code.visualstudio.com/) installed
- ✅ A GitHub account (you're already here, so you're good!)
- ✅ The repository URL: `https://github.com/zakimatmeen/ewue`

> **How to check if Git is installed:**
> Open a terminal (Command Prompt on Windows, Terminal on Mac) and type:
> ```
> git --version
> ```
> If you see something like `git version 2.x.x`, you're all set. If not, download it from [git-scm.com](https://git-scm.com/downloads).

---

## 🖥️ Step-by-Step: Clone the Repository in VS Code

### Step 1 – Open VS Code

Launch Visual Studio Code from your Start Menu (Windows) or Applications folder (Mac).

---

### Step 2 – Open the Command Palette to Start Cloning

1. Press `Ctrl + Shift + P` on **Windows**  
   Press `Cmd + Shift + P` on **Mac**

2. In the search box that appears at the top, type:
   ```
   Git: Clone
   ```
3. Click on **"Git: Clone"** from the dropdown list.

```
┌─────────────────────────────────────────────────────┐
│  > Git: Clone                                       │
│ ─────────────────────────────────────────────────── │
│  Git: Clone                                         │
│  Git: Clone (Recursive)                             │
└─────────────────────────────────────────────────────┘
```

---

### Step 3 – Enter the Repository URL

A text box will appear asking for the repository URL. Paste in:

```
https://github.com/zakimatmeen/ewue
```

Then press **Enter**.

```
┌─────────────────────────────────────────────────────┐
│  Provide repository URL                             │
│ ─────────────────────────────────────────────────── │
│  https://github.com/zakimatmeen/ewue                │
└─────────────────────────────────────────────────────┘
```

---

### Step 4 – Choose a Folder to Save the Repository

This is the most important step! A **file browser window** (called "Open Folder" dialog) will pop up, asking you **where** on your computer you want to save the cloned repository.

> 💡 **What this means:** VS Code will download all the files from GitHub and place them inside the folder you choose. The folder becomes the home of your local copy of the repository.

---

## 📁 How to Choose the Right Folder

### Option A – Select an Existing Empty Folder

Use this option if you have already created a folder and want the repository files placed inside it.

**On Windows:**
1. In the file browser dialog, navigate to your desired location (e.g., `C:\Users\YourName\Projects\`)
2. Click on the folder you want to use so it is **highlighted/selected**
3. Click **"Select Repository Location"** button

**On Mac:**
1. In the file browser dialog, navigate to your desired location (e.g., `/Users/YourName/Projects/`)
2. Click on the folder you want to use so it is **highlighted/selected**
3. Click **"Select Repository Location"** (or **"Open"**) button

> ⚠️ **Important:** The folder you select should ideally be **empty**. VS Code will create a **new subfolder** named `ewue` inside your chosen folder and place all the repository files there.

```
Before cloning:
📁 Projects/          ← You select this folder
   (empty or has other projects)

After cloning:
📁 Projects/
   └── 📁 ewue/       ← VS Code creates this automatically
       ├── main.py
       ├── dictionary.py
       └── ... (all other files)
```

---

### Option B – Create a New Folder During the Clone Process

If you don't have a folder yet, you can create one right in the file browser dialog without closing VS Code.

**On Windows:**
1. In the file browser dialog, navigate to where you want to create your new folder (e.g., inside `Documents`)
2. Right-click in an empty area of the dialog window
3. Select **"New" → "Folder"**
4. Type a name for your folder (e.g., `MyProjects` or `GitRepos`)
5. Press **Enter** to confirm the name
6. **Double-click** to open the new folder, or just click it once to select it
7. Click **"Select Repository Location"**

**On Mac:**
1. In the file browser dialog, navigate to where you want to create your new folder
2. Click the **"New Folder"** button (usually at the bottom-left of the dialog) — or press `Cmd + Shift + N`
3. Type a name for your folder (e.g., `MyProjects` or `GitRepos`)
4. Press **Return** to confirm the name
5. Click **"Open"** or **"Select Repository Location"**

```
Recommended folder locations:

Windows:
  C:\Users\YourName\Documents\GitHub\
  C:\Users\YourName\Projects\

Mac:
  /Users/YourName/Documents/GitHub/
  /Users/YourName/Projects/
```

---

### 📌 Empty Folder vs. New Folder — What's the Difference?

| | Empty Folder | New Folder |
|---|---|---|
| **What it is** | A folder you created earlier that has no files in it | A brand-new folder you create during the clone dialog |
| **When to use** | You already organized your project folder in advance | You haven't set up a folder yet |
| **End result** | Same — VS Code creates an `ewue` subfolder inside it | Same — VS Code creates an `ewue` subfolder inside it |
| **Risk** | None, as long as it's empty or only has unrelated files | None — it's brand new |

> ✅ **Best practice for beginners:** Create a folder called `GitHub` or `Projects` inside your `Documents` folder, then use that as your location every time you clone a repository. This keeps all your projects organized in one place.

---

### Step 5 – Wait for the Clone to Complete

VS Code will show a progress notification at the bottom-right of the screen while it downloads the files. This usually takes only a few seconds.

```
┌──────────────────────────────────────────┐
│  Cloning into '/Users/.../ewue'...       │
│  ████████████████░░░░  Cloning...        │
└──────────────────────────────────────────┘
```

---

### Step 6 – Open the Cloned Repository

Once cloning is done, VS Code will show a notification asking:

> **"Would you like to open the cloned repository?"**

Click **"Open"** to open the `ewue` folder directly in VS Code. You will now see all the Python files in the Explorer panel on the left side.

---

## ✅ You're Done!

Your repository is now saved on your computer. Here's a summary of what happened:

```
GitHub (online)                    Your Computer (local)
─────────────────                  ─────────────────────
zakimatmeen/ewue        ─clone──►  📁 Projects/
  main.py                              └── 📁 ewue/
  dictionary.py                            ├── main.py
  tuple.py                                 ├── dictionary.py
  ...                                      └── ...
```

---

## 🔧 Troubleshooting

**"Git not found" error?**
- Make sure Git is installed: [git-scm.com/downloads](https://git-scm.com/downloads)
- On Windows, restart VS Code after installing Git

**"Permission denied" error?**
- Try choosing a folder in your `Documents` or `Desktop` — avoid system folders like `C:\Program Files`
- On Mac, avoid folders like `/System` or `/Library`

**The clone dialog doesn't appear?**
- Make sure you typed `Git: Clone` correctly in the Command Palette
- Try using the menu instead: **View → Command Palette → Git: Clone**

**Want to use the VS Code menu instead of the Command Palette?**
- Click the **Source Control** icon on the left sidebar (the branch/fork icon, third icon from the top, or press `Ctrl + Shift + G` on Windows / `Cmd + Shift + G` on Mac)
- Click **"Clone Repository"**
- Follow Steps 3–6 above

---

## 📚 Additional Resources

- [VS Code – Clone a Repository (Official Docs)](https://code.visualstudio.com/docs/sourcecontrol/github)
- [Git Download](https://git-scm.com/downloads)
- [GitHub for Beginners](https://docs.github.com/en/get-started)
