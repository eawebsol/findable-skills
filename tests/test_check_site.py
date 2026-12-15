import http.server, json, pathlib, subprocess, sys, threading, unittest
ROOT = pathlib.Path(__file__).resolve().parent
SCRIPT = ROOT.parent / "skills/visibility-audit/scripts/check_site.py"

class H(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **k): super().__init__(*a, directory=str(ROOT), **k)
    def log_message(self, *a): pass
    def do_GET(self):
        if self.path == "/robots.txt":
            body = b"User-agent: GPTBot\nDisallow: /\n\nUser-agent: *\nAllow: /\nSitemap: http://127.0.0.1:%d/sitemap.xml\n" % self.server.server_port
            self.send_response(200); self.send_header("Content-Type", "text/plain"); self.end_headers(); self.wfile.write(body)
        elif self.path == "/sitemap.xml":
            self.send_response(200); self.end_headers(); self.wfile.write(b"<urlset><url><loc>a</loc></url><url><loc>b</loc></url></urlset>")
        else: super().do_GET()

def run(*args):
    r = subprocess.run([sys.executable, str(SCRIPT), *args, "--json"], capture_output=True, text=True)
    return json.loads(r.stdout)

class T(unittest.TestCase):
    @classmethod
    def setUpClass(c):
        c.srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), H)
        threading.Thread(target=c.srv.serve_forever, daemon=True).start()
        c.base = f"http://127.0.0.1:{c.srv.server_port}"
    @classmethod
    def tearDownClass(c): c.srv.shutdown()
    def ids(self, page): return {f["id"] for f in page["findings"]}
    def test_private_blocked_by_default(self):
        out = run(self.base + "/sample_bad.html")
        self.assertIn("blocked", self.ids(out["pages"][0]))
    def test_unresolvable_host_reports_not_crashes(self):
        out = run("http://no-such-host.invalid/")
        self.assertIn("blocked", self.ids(out["pages"][0]))
    def test_bad_page(self):
        out = run(self.base + "/sample_bad.html", "--allow-private")
        ids = self.ids(out["pages"][0])
        for want in ["meta-desc", "h1", "viewport", "jsonld-invalid", "tel-link", "alt", "https"]: self.assertIn(want, ids)
        self.assertEqual(out["cross_page"][0]["id"], "phones")
    def test_leaks_dead_links_encoding(self):
        out = run(self.base + "/sample_leaky.html", "--allow-private")
        ids = self.ids(out["pages"][0])
        for want in ["code-leak", "dead-links", "encoding"]: self.assertIn(want, ids)
        msg = next(f["message"] for f in out["pages"][0]["findings"] if f["id"] == "dead-links")
        self.assertIn("Book Appointment", msg); self.assertNotIn("Contact", msg)
    def test_good_page_has_no_new_findings(self):
        out = run(self.base + "/sample_good.html", "--allow-private")
        for bad in ["code-leak", "dead-links", "encoding"]: self.assertNotIn(bad, self.ids(out["pages"][0]))
    def test_good_page(self):
        out = run(self.base + "/sample_good.html", "--allow-private")
        ids = self.ids(out["pages"][0])
        for bad in ["title", "meta-desc", "h1", "viewport", "jsonld", "jsonld-invalid", "tel-link", "alt", "canonical", "lang"]: self.assertNotIn(bad, ids)
        self.assertEqual(out["pages"][0]["schema_types"], ["MedicalBusiness", "MedicalClinic", "Physician"])
    def test_robots_ai_bots(self):
        out = run(self.base + "/sample_good.html", "--allow-private")
        self.assertEqual(out["site"]["ai_bots"]["GPTBot"]["status"], "blocked")
        self.assertIn("allowed", out["site"]["ai_bots"]["ClaudeBot"]["status"])
        self.assertIn("sitemap", {f["id"] for f in out["site"]["findings"]})

if __name__ == "__main__": unittest.main()
