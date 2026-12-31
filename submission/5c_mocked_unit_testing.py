"""Mock-only tests; these do not call Watson NLP."""

from pathlib import Path
import sys
import types
import unittest
from unittest.mock import Mock


# Provide a requests stub so tests can run without installing the dependency.
requests_stub = types.ModuleType("requests")
requests_stub.post = Mock()
sys.modules["requests"] = requests_stub
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from EmotionDetection import emotion_detector


class TestEmotionDetectorWithMocks(unittest.TestCase):
    """Test parsing and invalid-input behavior with synthetic responses."""

    def setUp(self):
        requests_stub.post.reset_mock()

    def test_each_dominant_emotion_from_mock_response(self):
        for emotion_name in ("anger", "disgust", "fear", "joy", "sadness"):
            with self.subTest(emotion=emotion_name):
                scores = dict.fromkeys(
                    ("anger", "disgust", "fear", "joy", "sadness"), 0.01
                )
                scores[emotion_name] = 0.96
                response = Mock(status_code=200)
                response.json.return_value = {
                    "emotionPredictions": [{"emotion": scores}]
                }
                requests_stub.post.return_value = response
                result = emotion_detector("test text")
                self.assertEqual(result["dominant_emotion"], emotion_name)
                self.assertEqual(set(result), set(scores) | {"dominant_emotion"})

    def test_http_400_returns_empty_scores(self):
        requests_stub.post.return_value = Mock(status_code=400)
        self.assertEqual(
            emotion_detector("invalid text"),
            {
                "anger": None,
                "disgust": None,
                "fear": None,
                "joy": None,
                "sadness": None,
                "dominant_emotion": None,
            },
        )

    def test_blank_text_skips_request(self):
        self.assertIsNone(emotion_detector("   ")["dominant_emotion"])
        requests_stub.post.assert_not_called()


if __name__ == "__main__":
    unittest.main(verbosity=2)
