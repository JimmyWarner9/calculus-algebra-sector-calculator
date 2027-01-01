"""Exercise desktop results without opening a Tk window."""
import unittest
from unittest.mock import Mock

from sector_gui import Calculator


class DesktopTests(unittest.TestCase):
    def test_signed_zero_matches_zero_in_every_label(self):
        def render(angle):
            app = Mock()
            app.radius.get.return_value = "10"
            app.angle.get.return_value = angle
            app.canvas.winfo_width.return_value = 600
            app.canvas.winfo_height.return_value = 640
            app.canvas.bbox.return_value = (0, 0, 120, 20)
            Calculator.update(app)
            app.canvas.create_arc.assert_not_called()
            return (app.answer.config.call_args.kwargs["text"],
                    app.steps.config.call_args.kwargs["text"],
                    [call.kwargs["text"] for call in app.canvas.create_text.call_args_list])

        expected = render("0")
        self.assertEqual(expected[0], "0 units²")
        self.assertTrue(any("0.00%" in label for label in expected[2]))
        self.assertEqual(render("-0"), expected)
