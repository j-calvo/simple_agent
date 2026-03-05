import unittest
from functions.get_files_info import get_files_info

class TestGetFilesInfo(unittest.TestCase):
    def test_calculator_root_folder(self):
        result = get_files_info("calculator", ".")
        print(result)
        self.assertTrue("tests.py" in result)
        
    def test_calculator_pkg_folder(self):
        result = get_files_info("calculator", "pkg")
        print(result)
        self.assertTrue("render.py" in result)
        
    def test_calculator_bin_folder(self):
        result = get_files_info("calculator", "/bin")
        print(result)
        self.assertTrue("Error" in result)
        
    def test_calculator_parent_folder(self):
        result = get_files_info("calculator", "../")
        print(result)
        self.assertTrue("Error" in result)

if __name__ == "__main__":
    unittest.main()