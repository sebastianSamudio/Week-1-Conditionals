def main():
    file_name  = input("File name: ")
    file_explorer = file_filter(file_name)
    
    if file_explorer.endswith("gif"):
            print("image/gif")
    elif file_explorer.endswith("jpg") | file_explorer.endswith("jpeg"):
            print("image/jpeg")
    elif file_explorer.endswith("png"):
            print("image/png")
    elif file_explorer.endswith("pdf"):
            print("application/pdf")
    elif file_explorer.endswith("txt"):
            print("text/plain")
    elif file_explorer.endswith("zip"):
            print("application/zip")
    else:
            print("application/octet-stream")

def file_filter(n):
    return (n).lower().strip()

main()