print("entrez trois nombres a,b et c")
a= int(input("a ="))
b= int(input("b ="))
c= int(input("c ="))
max=a
if b> max :
  max = b
if c>max :
  max=c
print(f"le maximum entre {a},{b} et {c} est {max}")