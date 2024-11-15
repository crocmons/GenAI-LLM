from bs4 import BeautifulSoup

with open("file.html","r", encoding="utf-8") as f:
    htmldoc = f.read()

soup = BeautifulSoup(htmldoc, 'html.parser')

print(soup.find_all("a"))
print("First paragraph tag :", soup.p)
print("Parent tag of title: ", soup.title.parent.name)
print("Class attribute of first paragraph: ", soup.p['class'])
print("Tag with id=link3: ", soup.find(id="link3"))