"""POST /trim com fim <= início deve dar 400 sem chamar o ffmpeg (não precisa de ffmpeg)."""
import unittest
from unittest import mock

try:
    from fastapi.testclient import TestClient
except Exception:  # httpx ausente
    TestClient = None

from clipper import pipeline
from clipper.server import app


@unittest.skipIf(TestClient is None, "httpx ausente")
class TrimValidationTest(unittest.TestCase):
    def setUp(self):
        self.api = TestClient(app)

    def post(self, start, end):
        return self.api.post("/api/jobs/j1/clips/c1/trim", json={"start": start, "end": end})

    def test_fim_menor_ou_igual_ao_inicio_da_400_sem_ffmpeg(self):
        for start, end in ((150, 150), (150, 120)):
            with self.subTest(start=start, end=end), \
                    mock.patch.object(pipeline, "rerender", return_value={"start": 0.0, "end": 60.0}) as rerender, \
                    mock.patch.object(pipeline.media, "probe") as probe, \
                    mock.patch.object(pipeline, "render_clip") as render:
                r = self.post(start, end)
                self.assertEqual(r.status_code, 400)
                self.assertTrue(r.json()["detail"])
                rerender.assert_not_called()
                probe.assert_not_called()
                render.assert_not_called()

    def test_intervalo_valido_segue_para_o_pipeline(self):
        clip = {"id": "c1", "start": 10.0, "end": 80.0}
        with mock.patch.object(pipeline, "rerender", return_value=clip) as rerender:
            r = self.post(10, 80)
        self.assertEqual(r.status_code, 200)
        rerender.assert_called_once_with("j1", "c1", 10.0, 80.0)


if __name__ == "__main__":
    unittest.main()
