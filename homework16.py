try:
    num = int(input("input the number:"))
    if num%2==0:
        print("even")
    else:
        print("odd")

except SyntaxError:
    print("Syntax error")
except ZeroDivisionError:
    print("zero")
except:
    print("input error")