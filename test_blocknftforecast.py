# test_blocknftforecast.py
"""
Tests for BlockNFTForecast module.
"""

import unittest
from blocknftforecast import BlockNFTForecast

class TestBlockNFTForecast(unittest.TestCase):
    """Test cases for BlockNFTForecast class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = BlockNFTForecast()
        self.assertIsInstance(instance, BlockNFTForecast)
        
    def test_run_method(self):
        """Test the run method."""
        instance = BlockNFTForecast()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
