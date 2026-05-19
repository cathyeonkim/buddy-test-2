import unittest
from ip_validator import is_valid_ipv4

class TestIPValidator(unittest.TestCase):
    def test_valid_ip(self):
        # 정상적인 IP 주소 통과 검증
        self.assertTrue(is_valid_ipv4("192.168.0.1"))
        self.assertTrue(is_valid_ipv4("127.0.0.1"))

    def test_invalid_ip_range(self):
        # 255를 초과하는 잘못된 IP 주소 차단 검증
        self.assertFalse(is_valid_ipv4("256.1.2.3"))
        self.assertFalse(is_valid_ipv4("192.168.999.1"))

    def test_invalid_ip_format(self):
        # 형식이 완전히 잘못된 문자열 차단 검증
        self.assertFalse(is_valid_ipv4("not.an.ip.address"))

if __name__ == "__main__":
    unittest.main()