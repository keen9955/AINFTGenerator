# test_ainftgenerator.py
"""
Tests for AINFTGenerator module.
"""

import unittest
from ainftgenerator import AINFTGenerator

class TestAINFTGenerator(unittest.TestCase):
    """Test cases for AINFTGenerator class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = AINFTGenerator()
        self.assertIsInstance(instance, AINFTGenerator)
        
    def test_run_method(self):
        """Test the run method."""
        instance = AINFTGenerator()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
