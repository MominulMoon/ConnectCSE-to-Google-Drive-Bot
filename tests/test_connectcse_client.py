import unittest
from types import SimpleNamespace
from unittest.mock import Mock, patch

from connectcse_client import ConnectCSEClient


class ConnectCSEClientLoginTests(unittest.TestCase):
    def test_login_uses_csrf_meta_token_when_form_input_is_missing(self):
        config = SimpleNamespace(
            base_url="https://connectcse.example",
            email="student@example.com",
        )
        config.password = "not-used"
        client = ConnectCSEClient(config)
        page = Mock(text='<meta name="csrf-token" content="csrf-value">')
        logged_in = Mock(url="https://connectcse.example/dashboard")

        with (
            patch.object(client.session, "get", return_value=page),
            patch.object(client.session, "post", return_value=logged_in) as post,
        ):
            client.login()

        self.assertEqual(post.call_args.kwargs["data"]["_token"], "csrf-value")


if __name__ == "__main__":
    unittest.main()
