# Write a function in python to concatenate the string

def fullname(fname,mname,lname):
    fullname = "{}{}{}".format(fname,mname,lname)
    return fullname

nm = fullname("Hi","Hello","World")

print(nm)