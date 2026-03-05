import unittest
from functions.get_file_content import get_file_content

class TestGetFileContent(unittest.TestCase):
    def test_lorem(self):
        result = get_file_content("calculator", "lorem.txt")
        print(len(result))
        
    def test_main(self):    
        result = get_file_content("calculator", "main.py")
        print(result)
        
    def test_calculator(self):
        result = get_file_content("calculator", "pkg/calculator.py")
        print(result)
        
    def test_bin_cat(self):
        result = get_file_content("calculator", "/bin/cat")
        print(result)
        
    def test_nonexisting(self):
        result = get_file_content("calculator", "pkg/does_not_exist.py")
        print(result)

if __name__ == "__main__":
    unittest.main()