# test_consensusworldx.py
"""
Tests for ConsensusWorldX module.
"""

import unittest
from consensusworldx import ConsensusWorldX

class TestConsensusWorldX(unittest.TestCase):
    """Test cases for ConsensusWorldX class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = ConsensusWorldX()
        self.assertIsInstance(instance, ConsensusWorldX)
        
    def test_run_method(self):
        """Test the run method."""
        instance = ConsensusWorldX()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
