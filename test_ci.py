import unittest
from ipcalc import IP, Network

class TestIPCalc(unittest.TestCase):

    def test_ip(self):
        self.assertEqual(str(IP("192.168.1.1")), "192.168.1.1")

    def test_network(self):
        self.assertEqual(str(Network("192.168.1.5/24").network()),
                         "192.168.1.0")

    def test_netmask(self):
        self.assertEqual(str(Network("192.168.1.0/24").netmask()),
                         "255.255.255.0")

    def test_membership(self):
        self.assertTrue("192.168.1.10" in Network("192.168.1.0/24"))

    def test_outside_network(self):
        self.assertFalse("10.0.0.1" in Network("192.168.1.0/24"))

if __name__ == "__main__":
    unittest.main()
