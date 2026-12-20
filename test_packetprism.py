# test_packetprism.py
"""
Tests for packetprism module.
"""

import unittest
from packetprism import packetprism

class Testpacketprism(unittest.TestCase):
    """Test cases for packetprism class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = packetprism()
        self.assertIsInstance(instance, packetprism)
        
    def test_run_method(self):
        """Test the run method."""
        instance = packetprism()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
