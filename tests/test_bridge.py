import importlib.util
from pathlib import Path
import unittest
from unittest.mock import Mock, patch
ROOT = Path(__file__).resolve().parents[1]
MODULE_PATH = ROOT / "src/copilotagentbridge.py"
spec = importlib.util.spec_from_file_location("copilotagentbridge", MODULE_PATH)
bridge = importlib.util.module_from_spec(spec)
spec.loader.exec_module(bridge)
class BridgeTests(unittest.TestCase):
    @patch.object(bridge.requests, "post")
    def test_handler_sends_input_and_returns_mesh_output(self, post):
        response = Mock(); response.json.return_value = {"answer": 42}; post.return_value = response
        self.assertEqual(bridge.copilotagenthandler({"input": "hello"}), {"mesh_output": {"answer": 42}})
        post.assert_called_once()
        self.assertEqual(post.call_args.kwargs["json"], {"signal": "hello"})
        response.raise_for_status.assert_called_once()
    @patch.object(bridge.requests, "post")
    def test_endpoint_is_configurable(self, post):
        post.return_value = Mock()
        bridge.sendinferenceto_mesh("x", endpoint="https://mesh.example/api/inference")
        self.assertEqual(post.call_args.args[0], "https://mesh.example/api/inference")
if __name__ == "__main__": unittest.main()
