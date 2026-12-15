import json, pathlib, subprocess, sys, unittest
ROOT = pathlib.Path(__file__).resolve().parent.parent
S = ROOT / "skills/visibility-fix"

class T(unittest.TestCase):
    def test_sample(self):
        out = subprocess.run([sys.executable, str(S / "scripts/make_clinic_schema.py"), str(S / "examples/sample-clinic.json")], capture_output=True, text=True, check=True).stdout
        g = json.loads(out)["@graph"]
        self.assertEqual(g[0]["@type"], "MedicalClinic")
        self.assertEqual(g[1]["parentOrganization"], {"@id": g[0]["@id"]})
        self.assertEqual(g[1]["openingHoursSpecification"][1]["dayOfWeek"], ["Saturday"])
        self.assertEqual(g[2]["@type"], "DiagnosticLab")

if __name__ == "__main__": unittest.main()
