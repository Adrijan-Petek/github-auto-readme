import os
import requests
import random
import textwrap
from datetime import datetime

QUOTES = [
    "Code is like humor. When you have to explain it, it's bad. – Cory House",
    "Simplicity is the soul of efficiency. – Austin Freeman",
    "Before software can be reusable it first has to be usable. – Ralph Johnson",
    "Make it work, make it right, make it fast. – Kent Beck",
    "First, solve the problem. Then, write the code. – John Johnson",
    "Programs must be written for people to read, and only incidentally for machines to execute. – Harold Abelson"
]

ASCII_ARTS = [
    r"""
   ____  _   _  ____   _____ 
  |  _ \| | | |/ ___| | ____|
  | |_) | |_| | |  _  |  _|  
  | _ <|  _  | |_| | | |___ 
  |_| \_\_| |_|\____| |_____|
    """,
    r"""
   _____ _     _     
  |_   _| |__ (_)_ __  
    | | | '_ \| | '_ \ 
    | | | | | | | | | |
    |_| |_| |_|_|_| |_|
    """,
    r"""
   ____        _       
  |  _ \  __ _| |_ __  
  | | |/ _` | | '_ \ 
  | |_| | (_| | | | | |
  |____/ \__,_|_|_| |_|
    """
]

BADGES = [
    "![Stars](https://img.shields.io/github/stars/{user}/{repo}?style=flat-square)",
    "![Forks](https://img.shields.io/github/forks/{user}/{repo}?style=flat-square)",
    "![Issues](https://img.shields.io/github/issues/{user}/{repo}?style=flat-square)",
    "![License](https://img.shields.io/github/license/{user}/{repo})",
    "![Python](https://img.shields.io/badge/python-3.8%2B-blue)",
    "![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen)"
]

def fetch_github_data(username, repo):
    url = f"https://api.github.com/repos/{username}/{repo}"
    try:
        res = requests.get(url, timeout=10)
        if res.status_code == 200:
            return res.json()
    except:
        pass
    return {}

def fetch_meme():
    try:
        res = requests.get("https://meme-api.com/gimme/programmingmemes", timeout=10)
        if res.status_code == 200:
            return res.json().get("url", "")
    except:
        pass
    return ""

def safe_get_license(repo_data):
    if not repo_data:
        return "MIT"
    license_info = repo_data.get("license")
    if license_info and isinstance(license_info, dict):
        return license_info.get("spdx_id", "MIT")
    return "MIT"

def generate_readme():
    print("🚀 GitHub README Generator (Ultimate Edition) 🚀\n")
    print("This tool will generate a professional README.md for your GitHub project")
    print("You can set environment variables in config.env or enter them when prompted\n")

    if os.path.exists("config.env"):
        from dotenv import load_dotenv
        load_dotenv("config.env")
        print("📁 Loaded configuration from config.env")

    github_user = os.getenv("GITHUB_USER") or input("Enter your GitHub username: ")
    project_name = os.getenv("PROJECT_NAME") or input("Enter your project name: ")
    author = os.getenv("AUTHOR") or input("Enter author name (press Enter to use GitHub username): ") or github_user

    repo_data = fetch_github_data(github_user, project_name)

    description = os.getenv("DESCRIPTION") or input("Enter project description: ") or repo_data.get("description", "A cool project that does amazing things 🚀")
    license_type = os.getenv("LICENSE") or input("Enter license type (press Enter for MIT): ") or safe_get_license(repo_data)
    install = os.getenv("INSTALL") or input("Enter install command (press Enter for default): ") or "pip install -r requirements.txt"
    usage = os.getenv("USAGE") or input("Enter usage command (press Enter for default): ") or "python main.py"
    tests = os.getenv("TESTS") or input("Enter test command (press Enter for default): ") or "pytest"

    ascii_banner = random.choice(ASCII_ARTS)
    quote = random.choice(QUOTES)
    random.shuffle(BADGES)
    meme_url = fetch_meme()

    content = f"""{ascii_banner}

# {project_name}

{" ".join(badge.format(user=github_user, repo=project_name) for badge in BADGES)}

## 📖 Description
{description}

💡 *{quote}*

_Last updated on {datetime.utcnow().strftime("%Y-%m-%d %H:%M:%S UTC")}_

---

## 🚀 Quick Start

### ⚙️ Installation

```bash
git clone https://github.com/{github_user}/{project_name}.git
cd {project_name}
{install}
```

### 🎯 Quick Usage
```bash
{usage}
```

### 🧪 Running Tests
```bash
{tests}
```

📝 License
This project is licensed under the {license_type} License.

{meme_url if meme_url else "# Enjoy coding! 🎉"}

"""

    with open("README.md", "w", encoding="utf-8") as f:
        f.write(content)

    print("✅ README.md generated successfully!")

if __name__ == "__main__":
    generate_readme()
