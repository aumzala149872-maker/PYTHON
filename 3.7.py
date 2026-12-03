# Q7. COPY, MOVE AND DELETE FILES USING SHUTIL

import shutil

shutil.copy("source.txt", "copy.txt")
print("File copied")

shutil.move("copy.txt", "newfile.txt")
print("File moved")

shutil.copy("source.txt", "delete.txt")
shutil.rmtree("folder", ignore_errors=True)

print("Folder deleted")

shutil.rmtree("newfolder", ignore_errors=True)
