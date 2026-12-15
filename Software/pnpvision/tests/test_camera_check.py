"""check_cameras: a job must not start while a camera serves crowsnest's black NO SIGNAL card."""
import pytest

from pnpvision import cli
from pnpvision.camera import CameraNoSignal


class FakeCam:
    def __init__(self, role, dead):
        self.role, self.dead, self.stopped = role, dead, False

    def fresh(self, settle_s=0.0):
        if self.role in self.dead:
            raise CameraNoSignal(f"{self.role}: no picture")
        return "frame"

    def stop(self):
        self.stopped = True


def _patch(monkeypatch, dead=(), broken=()):
    opened = []

    def open_cam(cfg, role):
        if role in broken:
            raise RuntimeError("snapshot is not an image")
        cam = FakeCam(role, dead)
        opened.append(cam)
        return cam, None

    monkeypatch.setattr(cli, "open_cam", open_cam)
    return opened


CFG = {"lighting": {"up": {"type": "none"}}}


def test_both_cameras_ok(monkeypatch):
    opened = _patch(monkeypatch)
    cli.check_cameras(CFG)
    assert [c.role for c in opened] == ["down", "up"]
    assert all(c.stopped for c in opened)


@pytest.mark.parametrize("role", ["down", "up"])
def test_no_signal_stops_the_job(monkeypatch, role):
    opened = _patch(monkeypatch, dead=(role,))
    with pytest.raises(SystemExit) as e:
        cli.check_cameras(CFG)
    msg = str(e.value)
    assert f"the {role} camera gives no picture" in msg and "full restart" in msg
    assert all(c.stopped for c in opened)


def test_unreadable_camera_stops_the_job(monkeypatch):
    _patch(monkeypatch, broken=("up",))
    with pytest.raises(SystemExit) as e:
        cli.check_cameras(CFG)
    assert "the up camera can't be read" in str(e.value)
