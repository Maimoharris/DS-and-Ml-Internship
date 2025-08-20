while True:
    comman=input("> ")
    main=list(comman)
    if main[1]=='+':
        sum=int(main[0]) + int(main[2])
        print(sum)
    elif main[1]=='-':
        sub=int(main[0]) - int(main[2])
        print(sub)
    elif main[1]=='*':
        mult=int(main[0]) * int(main[2])
        print(mult)
    elif main[1]=='/':
        div=int(main[0]) / int(main[2])
        print(div)
    else:
        sum="Invalid operation" 