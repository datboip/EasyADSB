import os
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import server  # noqa: E402

HOST = "192.168.1.50:8085"
DASH = "http://192.168.1.50:8081"
OTHER = "https://other.example"


class BackupApiTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        server.BACKUP_DIR = Path(self.tmp.name)
        (server.BACKUP_DIR / "easyadsb-config-1.tar.gz").write_bytes(b"secret")
        self.c = server.app.test_client()

    def tearDown(self):
        self.tmp.cleanup()

    def get(self, path, origin=None):
        h = {"Origin": origin} if origin else {}
        return self.c.get(path, headers=h, base_url="http://" + HOST)

    def post(self, path, origin=None):
        h = {"Origin": origin} if origin else {}
        return self.c.post(path, headers=h, base_url="http://" + HOST)

    def test_dashboard_on_same_pi_can_read_the_list(self):
        r = self.get("/api/backup/list", DASH)
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.headers.get("Access-Control-Allow-Origin"), DASH)

    def test_other_origin_read_the_list(self):
        r = self.get("/api/backup/list", OTHER)
        self.assertEqual(r.status_code, 403)
        self.assertNotIn("Access-Control-Allow-Origin", r.headers)

    def test_other_origin_download(self):
        r = self.get("/api/backup/download/easyadsb-config-1.tar.gz", OTHER)
        self.assertEqual(r.status_code, 403)
        self.assertNotIn(b"secret", r.data)

    def test_other_origin_create(self):
        r = self.post("/api/backup/create/config", OTHER)
        self.assertEqual(r.status_code, 403)

    def test_other_origin_delete(self):
        r = self.post("/api/backup/delete/easyadsb-config-1.tar.gz", OTHER)
        self.assertEqual(r.status_code, 403)
        self.assertTrue((server.BACKUP_DIR / "easyadsb-config-1.tar.gz").exists())

    def test_sandboxed_null_origin_is_refused(self):
        self.assertEqual(self.get("/api/backup/list", "null").status_code, 403)

    def test_lookalike_hostname_is_refused(self):
        self.assertEqual(self.get("/api/backup/list", "http://192.168.1.50.other.example").status_code, 403)

    def test_create_by_plain_link_is_refused(self):
        self.assertEqual(self.get("/api/backup/create/config").status_code, 405)

    def test_clicking_download_link_still_works(self):
        r = self.get("/api/backup/download/easyadsb-config-1.tar.gz")
        self.assertEqual(r.status_code, 200)
        self.assertEqual(r.data, b"secret")


class HostNameTests(unittest.TestCase):
    """A web page can point its own domain name at the Pi; only answer to home-network names."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        server.BACKUP_DIR = Path(self.tmp.name)
        (server.BACKUP_DIR / "easyadsb-config-1.tar.gz").write_bytes(b"secret")
        self.c = server.app.test_client()
        os.environ.pop("BACKUP_ALLOWED_HOSTS", None)

    def tearDown(self):
        self.tmp.cleanup()
        os.environ.pop("BACKUP_ALLOWED_HOSTS", None)

    def status(self, host, path="/api/backup/list", origin=None):
        h = {"Origin": origin} if origin else {}
        return self.c.get(path, headers=h, base_url="http://" + host).status_code

    def test_home_network_names_work(self):
        for host in ["192.168.1.50:8085", "10.0.0.7:8085", "100.101.102.103:8085", "[fd00::5]:8085",
                     "localhost:8085", "raspberrypi:8085", "pi.lan:8085",
                     "pi.home.arpa:8085", "PI.LOCAL:8085", "raspberrypi.fritz.box:8085",
                     "pi.tailnet-name.ts.net:8085", "pi.intranet:8085", "pi.private:8085", "pi.local.:8085"]:
            self.assertEqual(self.status(host), 200, host)

    def test_public_domain_name_is_refused(self):
        self.assertEqual(self.status("other.example:8085", origin="http://other.example:8081"), 403)

    def test_public_domain_name_cannot_download(self):
        self.assertEqual(self.status("other.example:8085", "/api/backup/download/easyadsb-config-1.tar.gz"), 403)

    def test_own_domain_can_be_allowed(self):
        os.environ["BACKUP_ALLOWED_HOSTS"] = "mypi.example.net, other.home"
        self.assertEqual(self.status("mypi.example.net:8085"), 200)
        self.assertEqual(self.status("other.example:8085"), 403)

    def test_garbage_host_is_refused(self):
        for host in ["", "pi:99999", "[nope:8085", "other.example.", "local:8085.example", "evil-ts.net:8085", "fritz.box.evil.example:8085"]:
            self.assertFalse(server.host_allowed(host), host)


if __name__ == "__main__":
    unittest.main()
