from urllib.request import urlopen

def readurl(link):
    return bytes.decode(urlopen(link).read())

readurl("https://github.com/Sebastopolis841/sideProjects/blob/main/zsh%2B/newzsh")

readurl("https://raw.githubusercontent.com/Sebastopolis841/sideProjects/refs/heads/main/zsh%2B/version.txt")
