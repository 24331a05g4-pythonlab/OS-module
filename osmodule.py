import os
print("Current Working Directory:", os.getcwd())
print("Files and Directories in Current Folder:")
print(os.listdir())

folder = os.path.join(os.getcwd(), "test_folder")
if not os.path.exists(folder):
    os.mkdir(folder)
    print("test_folder created")

os.chdir(folder)
print("Changed directory to:", os.getcwd())

file_path = os.path.join(os.getcwd(), "demo.txt")
file = open(file_path, "w")
file.write("This is a demo file for OS module")
file.close()
print("File 'demo.txt' created")

new_file_path = os.path.join(os.getcwd(), "new_demo.txt")
os.rename(file_path, new_file_path)
print("File renamed to 'new_demo.txt'")

os.remove(new_file_path)
print("File 'new_demo.txt' removed")

os.chdir("..")
print("returned to:", os.getcwd())

os.rmdir(folder)
print("Folder 'test_folder' removed")