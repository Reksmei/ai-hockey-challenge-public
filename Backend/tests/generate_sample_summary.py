# Copyright 2026 Reksmei Arkadiusz-Davidavic
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""Local CLI utility that seeds a sample 3-attempt hockey session and compiles a standalone HTML report."""

import os
from pathlib import Path
import sys

BACKEND_DIR = Path(__file__).resolve().parent.parent
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

from firestore_utils import db  # noqa: E402
import html_editor  # noqa: E402


def create_sample_summary() -> Path:
    """Writes a sample 3-attempt player session to Firestore and renders `sample_completed_summary.html`."""
    player_id = "sample-hockey-player-alex"
    sample_shot_video = os.getenv(
        "SAMPLE_SHOT_VIDEO_URL",
        "https://storage.googleapis.com/YOUR_HOCKEY_VIDEO_BUCKET/sample-shot.mp4",  # Replace with a test MP4 in your GCS bucket
    )
    sample_player_video = os.getenv(
        "SAMPLE_PLAYER_VIDEO_URL",
        "https://storage.googleapis.com/YOUR_HOCKEY_VIDEO_BUCKET/sample-player.mp4",  # Replace with a test MP4 in your GCS bucket
    )

    doc_ref = db.collection("sessions").document(player_id)
    doc_ref.set(
        {
            "player_name": "Alex",
            "event": "euro-hockey-showcase-2026",
            "status": "ended",
            "total_attempts": 3,
            "attempt_1": {
                "target": "top_right",
                "end_trajectory": "bottom_center",
                "top_speed_mph": 48.0,
                "shot_video_url": sample_shot_video,
                "player_video_url": sample_player_video,
                "feedback": (
                    "Solid initial strike, Alex! Your weight transfer and stick flex generated crisp pace, "
                    "though the ball stayed low down the center corridor into the backboard.\n\n"
                    "On your next attempt, open the face of your stick slightly at release and follow through "
                    "high toward the top-right corner."
                ),
                "overall_score": 78,
            },
            "attempt_2": {
                "target": "top_left",
                "end_trajectory": "top_left",
                "top_speed_mph": 56.0,
                "shot_video_url": sample_shot_video,
                "player_video_url": sample_player_video,
                "feedback": (
                    "Excellent adjustment on Attempt #2, Alex! Lowering your stance during the drag loaded the "
                    "shaft cleanly and lifted the ball into the top-left corner pocket at 56 MPH.\n\n"
                    "Keep your eyes locked on the ball a split second longer to disguise the corner from the keeper."
                ),
                "overall_score": 91,
            },
            "attempt_3": {
                "target": "top_right",
                "end_trajectory": "top_right",
                "top_speed_mph": 60.0,
                "shot_video_url": sample_shot_video,
                "player_video_url": sample_player_video,
                "feedback": (
                    "Outstanding finish, Alex! Textbook drag flick right into the top-right corner mesh at 60 MPH "
                    "with synchronized hip rotation, wrist snap, and balanced follow-through.\n\n"
                    "Fantastic consistency to close out the session."
                ),
                "overall_score": 95,
            },
        }
    )

    compiled_html = html_editor.generate_summary_html(player_id)
    sample_file_path = BACKEND_DIR / "sample_completed_summary.html"
    sample_file_path.write_text(compiled_html, encoding="utf-8")
    print(f"Sample completed summary created at: {sample_file_path}")
    return sample_file_path


if __name__ == "__main__":
    create_sample_summary()
