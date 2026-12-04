documents =input("file name: ").strip().lower().replace(" ","")

if  documents.endswith(".gif") :
    print("image/gif")
elif documents.endswith((".jpg", ".jpeg")):
    print("image/jpeg")
elif documents.endswith(".png"):
    print("image/png")
elif documents.endswith(".pdf") :
    print("application/pdf")
elif documents.endswith(".txt"):
    print("text/plain")
elif documents.endswith(".zip"):
    print("application/zip")
else:
    print("application/octet-stream")

    