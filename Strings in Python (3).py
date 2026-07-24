# (len) لحساب عدد العناصر الموجوده
a = "I love Python"
b = "     I Love Python     " 
print(len(a))
print(len(b))

# strip بتشيل المسافات من اليمين والشمال
# rstrip بتشيل المسافات من اليمين
# lstrip بتشيل المسافات من الشمال
a = "      I Love Python    "
print(a.strip())
print(a.rstrip())
print(a.lstrip())

print("*"*2)

a = "####I Love Python####"
print(a.strip("#"))
print(a.rstrip("#"))
print(a.lstrip("#"))

print("*"*2)

a = "@#@#@#I Love Python@#@#@#"
print(a.strip("@#"))
print(a.rstrip("@#"))
print(a.lstrip("@#"))

print("*"*15)

# title() بتخلي اول حرف من كل كلمه كابتل ولو حرف قبله كلمة بتخليه كابتل
b = "I Love 2d graphics and 3d technology and python"
print(b.title())


b = "i love 2d graphics and 3g technology and python"
print(b.capitalize())

# zfill
c, d, e, f = "1", "11", "111", "1111"
print(c)
print(d)
print(e)
print("*")
print(c.zfill(4))
print(d.zfill(4))
print(e.zfill(4))
print(f.zfill(4))

# upper  بتخلي الحروف كلها كابتل
g = "youssef"
print(g.upper())

# lower بتخلي الحروف كلها سمول
h = "YOUSSEF"
print(h.lower())
