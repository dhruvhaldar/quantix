import unittest
import subprocess
import os
import shutil
import sys

class TestE2E(unittest.TestCase):
    def setUp(self):
        self.output_dir = "tests/e2e/output"
        if os.path.exists(self.output_dir):
            shutil.rmtree(self.output_dir)
            
    def tearDown(self):
        if os.path.exists(self.output_dir):
            shutil.rmtree(self.output_dir)

    def test_cli_run(self):
        # Construct command
        cmd = [
            sys.executable, "quantix/main.py",
            "--duration", "10",
            "--machines", "2",
            "--lambda-rate", "1",
            "--output", self.output_dir
        ]
        
        # Run process
        # We need PYTHONPATH to include current directory
        env = os.environ.copy()
        env["PYTHONPATH"] = os.getcwd()
        
        result = subprocess.run(cmd, capture_output=True, text=True, env=env)
        
        # Check success
        self.assertEqual(result.returncode, 0, f"CLI failed with error: {result.stderr}")
        self.assertIn("Simulation complete", result.stdout)
        
        # Check files created
        expected_files = ["system_state.png", "machine_health.png", "throughput.png"]
        for f in expected_files:
            filepath = os.path.join(self.output_dir, f)
            self.assertTrue(os.path.exists(filepath), f"File {f} not created")

if __name__ == '__main__':
    unittest.main()
