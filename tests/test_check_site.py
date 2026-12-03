import contextlib
import io
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import check_site  # noqa: E402

FOOTER = check_site.FOOTER_SENTENCE


def write(root: Path, rel: str, text: str = "") -> Path:
    p = root / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text)
    return p


def page(body: str, footer: bool = True) -> str:
    return f"<html><body>{body}<footer>{FOOTER if footer else ''}</footer></body></html>"


class Tmp(unittest.TestCase):
    def setUp(self):
        self._t = tempfile.TemporaryDirectory()
        self.root = Path(self._t.name)

    def tearDown(self):
        self._t.cleanup()


class CadFiles(Tmp):
    def test_cad_file_fails(self):
        write(self.root, "x/Link 1-1.STL")
        write(self.root, "y/fixture.step")
        write(self.root, "vendor/a.stl")
        write(self.root, "_site/b.stl")
        write(self.root, "ok.md")
        self.assertEqual(sorted(check_site.cad_files(self.root)), ["x/Link 1-1.STL", "y/fixture.step"])


class UnlistedAssets(Tmp):
    def csv(self, rows):
        write(self.root, "assets/provenance.csv",
              "path,source,owner\n" + "".join(f"{p},{s},{o}\n" for p, s, o in rows))

    def test_unlisted_asset_fails(self):
        write(self.root, "assets/images/a.jpg")
        self.csv([])
        self.assertEqual(check_site.unlisted_assets(self.root), ["assets/images/a.jpg"])

    def test_asset_owned_by_someone_else_fails(self):
        write(self.root, "assets/images/a.jpg")
        self.csv([("assets/images/a.jpg", "manual figure", "Annin Robotics")])
        self.assertEqual(check_site.unlisted_assets(self.root), ["assets/images/a.jpg"])

    def test_owned_asset_passes(self):
        write(self.root, "assets/images/a.jpg")
        self.csv([("assets/images/a.jpg", "talk slide 7 photo", "Ajitesh Sandhu")])
        self.assertEqual(check_site.unlisted_assets(self.root), [])


class Metadata(Tmp):
    def fake_run(self, identify_out="", ffprobe_tags=None):
        def run(cmd, **kw):
            if cmd[0] == "identify":
                return subprocess.CompletedProcess(cmd, 0, stdout=identify_out, stderr="")
            if cmd[0] == "ffprobe":
                out = json.dumps({"format": {"tags": ffprobe_tags or {}}})
                return subprocess.CompletedProcess(cmd, 0, stdout=out, stderr="")
            raise AssertionError(cmd)
        return run

    def test_metadata_flags_exif_and_location(self):
        write(self.root, "assets/images/a.jpg")
        write(self.root, "assets/video/v.mp4")
        with mock.patch.object(check_site.subprocess, "run",
                               self.fake_run("GPSLatitude=33/1, 57/1", {"location": "+33.9-084.0/"})):
            self.assertEqual(sorted(check_site.metadata(self.root)),
                             ["assets/images/a.jpg", "assets/video/v.mp4"])

    def test_clean_media_passes(self):
        write(self.root, "assets/images/a.jpg")
        write(self.root, "assets/video/v.mp4")
        with mock.patch.object(check_site.subprocess, "run", self.fake_run("", {"encoder": "Lavf"})):
            self.assertEqual(check_site.metadata(self.root), [])

    def test_real_stripped_image_passes(self):
        img = self.root / "assets/images/red.jpg"
        img.parent.mkdir(parents=True)
        subprocess.run(["convert", "-size", "4x4", "xc:red", "-strip", str(img)], check=True)
        self.assertEqual(check_site.metadata(self.root), [])

    def test_real_exif_image_fails(self):
        import struct
        img = self.root / "assets/images/phone.jpg"
        img.parent.mkdir(parents=True)
        subprocess.run(["convert", "-size", "4x4", "xc:red", str(img)], check=True)
        tiff = (b"MM\x00\x2a" + struct.pack(">I", 8) + struct.pack(">H", 1)
                + struct.pack(">HHI", 0x010F, 2, 4) + b"abc\x00" + struct.pack(">I", 0))
        payload = b"Exif\x00\x00" + tiff
        data = img.read_bytes()
        img.write_bytes(data[:2] + b"\xff\xe1" + struct.pack(">H", len(payload) + 2) + payload + data[2:])
        self.assertEqual(check_site.metadata(self.root), ["assets/images/phone.jpg"])

    def test_missing_ffprobe_fails_video(self):
        write(self.root, "assets/video/v.mp4")

        def run(cmd, **kw):
            raise FileNotFoundError(cmd[0])
        with mock.patch.object(check_site.subprocess, "run", run):
            self.assertEqual(check_site.metadata(self.root), ["assets/video/v.mp4 (ffprobe-missing)"])


class Oversized(Tmp):
    def test_large_image_fails(self):
        (self.root / "assets/images").mkdir(parents=True)
        (self.root / "assets/images/big.jpg").write_bytes(b"0" * (400 * 1024 + 1))
        (self.root / "assets/images/ok.jpg").write_bytes(b"0" * (400 * 1024))
        self.assertEqual(check_site.oversized(self.root), ["assets/images/big.jpg"])

    def test_large_video_fails(self):
        (self.root / "assets/video").mkdir(parents=True)
        (self.root / "assets/video/hero.mp4").write_bytes(b"0" * (6 * 1024 * 1024 + 1))
        self.assertEqual(check_site.oversized(self.root), ["assets/video/hero.mp4"])


class BuiltSite(Tmp):
    def test_missing_footer(self):
        write(self.root, "a.html", page("hi"))
        write(self.root, "b/index.html", page("hi", footer=False))
        self.assertEqual(check_site.missing_footer(self.root), ["b/index.html"])

    def test_footer_with_links_and_line_breaks_passes(self):
        linked = FOOTER.replace("Annin Robotics,", '<a href="https://www.anninrobotics.com">Annin\n  Robotics</a>,', 1)
        write(self.root, "a.html", f"<html><body><footer><p>\n  {linked}\n</p></footer></body></html>")
        self.assertEqual(check_site.missing_footer(self.root), [])

    def test_confirm_marker_fails(self):
        write(self.root, "a.html", page("ok"))
        write(self.root, "g.html", page("<!-- CONFIRM: which button? -->"))
        self.assertEqual(check_site.confirm_markers(self.root), ["g.html"])

    def test_draft_banner_fails_on_built_page(self):
        write(self.root, "a.html", page("ok"))
        write(self.root, "g/index.html", page(f"<blockquote><p>{check_site.DRAFT_BANNER}</p></blockquote>"))
        self.assertEqual(check_site.draft_pages(self.root), ["g/index.html"])

    def test_forbidden_link_fails(self):
        write(self.root, "a.html", page('<a href="https://github.com/Annin-Robotics/ar4-hmi">x</a>'))
        write(self.root, "b.html", page('<a href="https://github.com/MrClouDD/AR4-MK5-Custom">x</a>'))
        self.assertEqual(check_site.forbidden_links(self.root), ["b.html"])

    def test_video_tags_need_muted_playsinline_poster(self):
        write(self.root, "bad.html", page('<video autoplay loop><source src="v.mp4"></video>'))
        write(self.root, "good.html",
              page('<video autoplay loop muted playsinline poster="p.jpg"><source src="v.mp4"></video>'))
        self.assertEqual(check_site.bad_video_tags(self.root), ["bad.html"])


class Main(Tmp):
    def test_main_exit_code(self):
        repo, site = self.root / "repo", self.root / "site"
        write(repo, "assets/provenance.csv", "path,source,owner\n")
        write(site, "index.html", page("ok"))
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            self.assertEqual(check_site.main(repo, site), 0)
            write(site, "bad.html", page("ok", footer=False))
            self.assertEqual(check_site.main(repo, site), 1)
        self.assertIn("FAIL missing_footer: bad.html", out.getvalue())


if __name__ == "__main__":
    unittest.main()
