from urllib.request import urlopen
from urllib.error import URLError
from pathlib import Path
from sys import exit

def readurl(link):
    return bytes.decode(urlopen(link).read())

def update():
    with open("version.txt",'w+') as version:
        version.write(readurl("https://raw.githubusercontent.com/Sebastopolis841/sideProjects/refs/heads/main/zsh%2B/version.txt"))
    with open("zsh",'w') as zsh:
        zsh.write(f"python3 {Path.cwd()}/zshchange.py\n{readurl('https://raw.githubusercontent.com/Sebastopolis841/sideProjects/refs/heads/main/zsh%2B/newzsh')}")

    with open("zshchange.py", 'w') as this:
        this.write(readurl("https://raw.githubusercontent.com/Sebastopolis841/sideProjects/refs/heads/main/zsh%2B/zshchange.py"))

    print(f"{readurl("https://raw.githubusercontent.com/Sebastopolis841/sideProjects/refs/heads/main/zsh%2B/version.txt")}\n")

    print(readurl("https://raw.githubusercontent.com/Sebastopolis841/sideProjects/refs/heads/main/zsh%2B/updatenotes.txt"))

def updateCheck():
    try:
        with open("version.txt",'r') as version:
            if version.read().strip() != readurl("https://raw.githubusercontent.com/Sebastopolis841/sideProjects/refs/heads/main/zsh%2B/version.txt").strip():
                return True
            else:
                return False
    except URLError:
        exit("No internet connected.\n")
        
