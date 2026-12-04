from colorama import Fore, Back, Style # https://pypi.org/project/colorama/ (doc)
licha=40
wite= " Python"
def launch():
    print("╔",licha*"═","╗")
    print("║",wite, (licha-1-len(wite))*" ", "║")
    print("╠",licha*"=","╣")

launch()