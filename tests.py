from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content
from functions.write_file import write_file
from functions.run_python import run_python

def test_file_info():
    print("Result for current directory:","")
    print(get_files_info("calculator", "."),"\n")
    print("Result for 'pkg' directory:")
    print(get_files_info("calculator", "pkg"),"\n")
    print("Result for '/bin' directory:")
    print(get_files_info("calculator", "/bin"),"\n")
    print("Result for '../' directory:")
    print(get_files_info("calculator", "../"),"\n")

def test_file_contents():
    print(get_file_content("calculator", "main.py"))
    print(get_file_content("calculator", "pkg/calculator.py"))
    print(get_file_content("calculator", "/bin/cat"))
    print(get_file_content("calculator", "pkg/does_not_exist.py"))

def test_write_file():
    print(write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum"))
    print(write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"))
    print(write_file("calculator", "/tmp/temp.txt", "this should not be allowed"))
    print(write_file("wintermute", "main.txt", "this better work"))

def test_run_py():
    print(run_python("calculator", "main.py"))
    print(run_python("calculator", "main.py", ["3 + 5"]))
    print(run_python("calculator", "tests.py"))
    print(run_python("calculator", "../main.py"))
    print(run_python("calculator", "nonexistent.py"))

def main():
    #test_file_info()
    #test_file_contents()
    #test_write_file()
    #test_run_py()

if __name__ == "__main__":
    main()

