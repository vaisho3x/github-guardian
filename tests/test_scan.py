import sys, tempfile, unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from scan import scan
class ScanTests(unittest.TestCase):
    def test_detection_and_redaction(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d); (root/'app.py').write_text('password = "example-secret-123"')
            (root/'.env').write_text('password = "example-secret-123"')
            result=scan(root)
            self.assertEqual(len(result),1)
            self.assertEqual(result[0]['file'],'app.py')
            self.assertNotIn('example-secret-123',str(result))
    def test_clean(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d); (root/'app.py').write_text('print(42)')
            self.assertEqual(scan(root),[])
if __name__=='__main__': unittest.main()
