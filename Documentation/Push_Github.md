# How to Push Your Project to GitHub

## Step 1: Initialize Git

Open the terminal inside your project folder and run:

```bash
git init
```

---

## Step 2: Create a `.gitignore` File

Create a file named `.gitignore` in the project root.

Add the following content:

```gitignore
# Virtual Environment
venv/

# Python Cache
__pycache__/
*.py[cod]

# Django Database
db.sqlite3

# Environment Variables
.env

# VS Code Settings
.vscode/

# macOS
.DS_Store
```

---

## Step 3: Check the Status

```bash
git status
```

This shows all files Git is tracking.

---

## Step 4: Add Files

Stage all files for commit:

```bash
git add .
```

---

## Step 5: Commit the Changes

```bash
git commit -m "Initial Django project"
```

---

## Step 6: Create a Repository on GitHub

1. Log in to GitHub.
2. Click **New Repository**.
3. Enter a repository name (for example, `django-bootcamp`).
4. Leave it empty (do **not** add a README, `.gitignore`, or license if you've already created the project locally).
5. Click **Create Repository**.

---

## Step 7: Connect Your Local Project to GitHub

Copy the repository URL from GitHub and run:

```bash
git remote add origin https://github.com/<your-username>/<repository-name>.git
```

Example:

```bash
git remote add origin https://github.com/johndoe/django-bootcamp.git
```

---

## Step 8: Push Your Code

If your default branch is **main**:

```bash
git branch -M main
git push -u origin main
```

If your default branch is **master**:

```bash
git push -u origin master
```

---

## Step 9: Verify

Refresh your GitHub repository page.

You should now see:

```
django-bootcamp/
│
├── .gitignore
├── manage.py
├── myproject/
└── README.md (optional)
```

---

# Useful Git Commands

### Check Status

```bash
git status
```

### View Commit History

```bash
git log
```

### Add All Changes

```bash
git add .
```

### Commit Changes

```bash
git commit -m "Describe your changes"
```

### Push Changes

```bash
git push
```

### Pull Latest Changes

```bash
git pull
```

---

# Workflow for Future Changes

Whenever you modify your project:

```bash
git add .
git commit -m "Describe the changes"
git push
```

This three-command workflow is all you need to save your changes to GitHub.


### NOTE

or create a new repository on the command line
echo "# Django" >> README.md
git init
git add README.md
git commit -m "first commit"
git branch -M main
git remote add origin https://github.com/Sanjana-Jinaral/Django.git
git push -u origin main




…or push an existing repository from the command line
git remote add origin https://github.com/Sanjana-Jinaral/Django.git
git branch -M main
git push -u origin main



# Check the remote was added
git remote -v

# Add your files
git add Day_02_Django_Project_Structure.md

# Commit your changes
git commit -m "Add Day 02 Django project structure notes"

# Push to GitHub
git push -u origin main