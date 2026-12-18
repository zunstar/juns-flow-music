"""Exercise the registered tools without Chrome, MCP dependencies or OS registration."""
import unittest
from unittest.mock import AsyncMock, call, patch

with patch("juns_platform.require_platform"):
    import hands


MUSIC = {"tab": 1, "site": "https://www.flowmusic.app", "scope": "music"}
GOOGLE = {"tab": 2, "site": "https://flowmusic.google", "scope": "music"}
LIST = call("browser", "tabs")


class MusicHands(unittest.IsolatedAsyncioTestCase):
    def setUp(self):
        def register(fn):
            setattr(self, fn.__name__, fn)
            return fn
        self.tool = lambda: register
        hands.attach(self)
        self.send = self.enterContext(patch("browser_client.request_async", new_callable=AsyncMock))

    async def test_list_requires_music_scope_and_exact_origin(self):
        self.send.return_value = {"tabs": [
            MUSIC, dict(GOOGLE, title="hidden"),
            dict(MUSIC, tab=3, scope="web"),
            dict(GOOGLE, tab=4, site="https://flowmusic.google.example.org"),
            dict(MUSIC, tab=5, site="https://www.flowmusic.app:8443"),
            dict(GOOGLE, tab=6, scope="flow"),
        ]}
        self.assertEqual(await self.music_tabs(), {"tabs": [
            {"tab": 1, "site": MUSIC["site"]}, {"tab": 2, "site": GOOGLE["site"]},
        ]})
        self.send.assert_awaited_once_with("browser", "tabs")

    async def test_one_or_more_music_tabs(self):
        self.send.side_effect = [
            {"tabs": [MUSIC]}, {"snapshot": "s"}, {"tabs": [MUSIC, GOOGLE]},
            {"tabs": [MUSIC, GOOGLE]}, {"dispatched": True},
        ]
        self.assertEqual(await self.music_inspect(), {"snapshot": "s", "tab": 1})
        self.assertIn("error", await self.music_fill("s", 0, "hello"))
        self.assertTrue((await self.music_fill("s", 0, "hello", tab=1))["dispatched"])
        self.assertEqual(self.send.await_args_list, [
            LIST, call("music", "inspect", tab=1, expectedSite=MUSIC["site"]), LIST,
            LIST, call("music", "fill", tab=1, expectedSite=MUSIC["site"],
                       snapshot="s", index=0, text="hello"),
        ])

    async def test_no_fallback_if_selection_invalid_or_approval_revoked(self):
        self.send.side_effect = [
            {"tabs": []}, {"tabs": [MUSIC]}, {"error": "Paused"}, {"tabs": [MUSIC, GOOGLE]},
            {"error": "Outcome unknown"},
        ]
        self.assertIn("error", await self.music_inspect())
        self.assertIn("error", await self.music_click("s", 0, tab=2))
        self.assertEqual(await self.music_inspect(tab=1), {"error": "Paused"})
        self.assertEqual(await self.music_click("s", 0, tab=2), {"error": "Outcome unknown"})
        self.assertEqual(self.send.await_args_list, [
            LIST, LIST, LIST, LIST,
            call("music", "click", tab=2, expectedSite=GOOGLE["site"], snapshot="s", index=0),
        ])

    async def test_invalid_directory_or_tab_fails_closed(self):
        for rows in [None, [None], [{}], [MUSIC, MUSIC], [dict(MUSIC, tab=True)]]:
            with self.subTest(rows=rows):
                self.send.return_value = {"tabs": rows}
                self.assertIn("error", await self.music_inspect())
        self.send.return_value = {"tabs": [MUSIC]}
        for tab in [True, -1, 0, 1.0, "1"]:
            self.assertIn("error", await self.music_inspect(tab=tab))
        self.assertTrue(all(entry == LIST for entry in self.send.await_args_list))
