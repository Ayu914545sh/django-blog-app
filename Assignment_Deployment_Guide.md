# Cloud Computing & Deployment Assignment

**Name:** Ayush  
**Subject:** Cloud Computing or Web Development  
**Date:** 2026-01-18  

---

## 1. Hosting Account Creation (PythonAnywhere)

### Step 1: Sign Up
1.  Navigate to [https://www.pythonanywhere.com/](https://www.pythonanywhere.com/).
2.  Click on the "Sign up" button.
3.  Choose "Create a Beginner account" (Free).
4.  Fill in the registration form:
    *   **Username**: (Choose a unique username, e.g., `myblogapp`)
    *   **Email**: (Your email address)
    *   **Password**: (Secure password)
5.  Agree to the Terms and Conditions and click "Register".

### Step 2: Dashboard Overview
Once logged in, you will be redirected to the Dashboard. The dashboard allows you to manage:
*   **Consoles**: For running terminal commands.
*   **Files**: For managing project files.
*   **Web**: For configuring the web application.

---

## 2. GitHub Repository Setup

### Step 1: Create Account
1.  Go to [https://github.com/](https://github.com/).
2.  Click "Sign Up" and follow the prompts to create a free account.

### Step 2: Create Repository
1.  Click the `+` icon in the top-right corner and select "New repository".
2.  **Repository name**: `django-blog-app`
3.  **Description**: A full-featured Django blog application.
4.  **Visibility**: Public.
5.  Click "Create repository".

### Step 3: Pushing Code
Commands executed in the local terminal to push the code:

```bash
# Initialize git in the project folder
git init

# Add all files
git add .

# Commit changes
git commit -m "Initial commit"

# Link to GitHub (Replace URL with your actual repo URL)
git remote add origin https://github.com/YOUR_USERNAME/django-blog-app.git

# Push to GitHub
git push -u origin main
```

**GitHub Repository Link:** [Insert your GitHub Link Here]  
*(Example: https://github.com/ayush/django-blog-app)*

---

## 3. Deployment on PythonAnywhere

### Step 1: Uploading Code
1.  Open a **Bash** console from the PythonAnywhere dashboard.
2.  Clone the repository:
    ```bash
    git clone https://github.com/YOUR_USERNAME/django-blog-app.git
    ```

### Step 2: Setting up the Virtual Environment
1.  In the Bash console, navigate to the project folder:
    ```bash
    cd django-blog-app
    ```
2.  Create a virtual environment:
    ```bash
    mkvirtualenv --python=/usr/bin/python3.10 my-virtualenv
    ```
3.  Install dependencies:
    ```bash
    pip install django pillow django-crispy-forms
    ```

### Step 3: Web App Configuration
1.  Go to the **Web** tab in the PythonAnywhere dashboard.
2.  Click **Add a new web app**.
3.  Select **Manual Configuration** (since we are setting up an existing Django project) -> Select **Python 3.10**.
4.  **Virtualenv**: Enter the path to your virtualenv (e.g., `/home/yourusername/.virtualenvs/my-virtualenv`).

### Step 4: WSGI Configuration
1.  In the **Web** tab, click the link to edit the **WSGI configuration file**.
2.  Delete the default content and add:
    ```python
    import os
    import sys

    # Assuming your username is 'ayush' and repo is 'django-blog-app'
    path = '/home/ayush/django-blog-app'
    if path not in sys.path:
        sys.path.append(path)

    os.environ['DJANGO_SETTINGS_MODULE'] = 'Blog_Project.settings'

    from django.core.wsgi import get_wsgi_application
    application = get_wsgi_application()
    ```
3.  Save the file.

### Step 5: Static Files
1.  In the **Web** tab, under **Static files**:
    *   **URL**: `/static/`
    *   **Directory**: `/home/ayush/django-blog-app/Blog_app/static`

### Step 6: Database & Allowed Hosts
1.  Go to the **Files** tab and edit `Blog_Project/settings.py`.
2.  Update `ALLOWED_HOSTS`:
    ```python
    ALLOWED_HOSTS = ['ayush.pythonanywhere.com']
    ```
3.  Run migrations in the Bash console:
    ```bash
    python manage.py migrate
    ```

### Step 7: Launch
1.  Go back to the **Web** tab.
2.  Click the big green **Reload** button.
3.  Visit your site at `https://ayush.pythonanywhere.com`.

**Hosting Link:** [Insert your PythonAnywhere Link Here]  
*(Example: https://ayush.pythonanywhere.com)*
