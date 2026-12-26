def main():
    height = int(input())
    pyramid(height)

def pyramid(n):  
    j = (n +1 )

    for i in range(n):
            print(("#"*i).rjust((j-1))+("#"*i).ljust((j - 2)))
    i = n
    for i in range (n , 0 ,-1):
        i -= 1
        print(("#"*(i-1)).rjust(j - 1) + ("#"*(i-1)).ljust(j - 2))

if __name__ == main():
    main()
     
# another solution:
""" def main():
    height = int(input())
    pyramid(height)

def pyramid(n):  
    

    for i in range(n):
        spaces = n - i
        hashes = 2 * i
        print(" "*spaces , "#"*hashes  )
    for i in range(n , 0 ,-1):
        spaces = n - i
        hashes = 2 * i
        print(" "*spaces , "#"*hashes  )


if __name__ == main():
    main()
"""