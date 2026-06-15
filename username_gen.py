while True:

    print("-"*10 + "Username generator" + "-"*10)
    name=input("enter your name")
    year=input("enter your birth year")

    print("Suggested username:")

    if len(name)<=5:
        print(name + year )
        print(name + year[-2:])
        print(name + "@" + year)
    elif len(name)>5:
        print(name[ :5]+ year)
        print(name[ :5]+ year[-2:])
    else:
        print("Invalid input")

    c=0
    for i in name:
        c=c+1
        if i.isspace():
            print(name.replace(" ","_") + year)
            print(name.replace(" ","_") + year[-2:])
            print(name.lower()[c] + name[ :c-1] + year) 
            print(name.lower()[c] + name[ :c-1] + year[-2:])
            print(name[0] + name[c :] + year[-2:])   

    print("Do you want to generate another username? (yes/no)")
    if input().lower() != "yes":
        break