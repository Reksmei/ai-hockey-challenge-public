# AI Hockey Challenge 🏑

![AI Hockey Challenge](https://storage.googleapis.com/ai-pg-demo-media/ai-hockey-challenge-report-example.png)

## Overview

**AI Hockey Challenge** is a real-time sports coaching application that analyzes field hockey shots from dual-camera video using **Gemini Helium** on **Gemini Platform** and **Google's Agent Development Kit (ADK)**. Players take up to three shots at assigned target corners (`top_left`, `top_right`, `bottom_left`, `bottom_right`) while two synchronized mobile cameras record each attempt: a side-angle camera capturing stick mechanics and stance, and a behind-the-shooter camera facing the goal cage.

Within seconds of each shot, a graph of specialized agents evaluates stick flex and body mechanics, estimates ball speed in MPH, and tracks where the ball landed across 22 goal zones. The system then synthesizes spoken coaching commentary via **Gemini 3.8 Flash-Lite TTS**, builds a collectible player card using **Gemini 4 Hydrogen**, **Nano Banana 3**, and **Pillow**, and compiles a standalone HTML report with dual-angle video replays and an interactive **Three.js** 3D trajectory viewer.

> [!NOTE]
> **Repository Scope & Production Requirements**:
> - **Frontend Omitted**: The Next.js frontend codebase (`Frontend/`) has been omitted from this public repository for privacy and intellectual property reasons. The provided `Agent/` and `Backend/` directories contain the complete server, pipeline reconciler, and multi-agent implementations, along with the REST and Firestore specifications needed to connect a custom client.
> - **GCP Project Required**: Running these services in production requires an active **Google Cloud Platform (GCP) project** with **Gemini Platform** (Agent Runtime, Gemini Helium, Gemini 4 Hydrogen, Nano Banana 3, and Gemini Flash-Lite TTS), Cloud Run, Cloud Firestore, and Cloud Storage enabled.

---

## How It Works: The Tech Stack

- **Gemini Helium (`gemini-helium`) & Gemini 4 Hydrogen (`gemini-4-hydrogen`) on Gemini Platform**: **Gemini Helium** powers the five agents in the ADK coaching workflow (`technique_agent`, `speed_agent`, `trajectory_agent`, `summarizer_agent`, and `scores_agent`), reading MP4 clips directly from `gs://` Cloud Storage URIs. **Gemini 4 Hydrogen** selects the sharpest action frame from Attempt 1 video for the player card.
- **Agent Development Kit (ADK 2.0)**: Orchestrates the coaching pipeline as a Directed Acyclic Graph (`Workflow` + `JoinNode`) with typed Pydantic output schemas, per-agent camera routing (`before_model_callback`), and per-attempt session isolation.
- **Nano Banana 3 (`gemini-nano-banana-3`) & Pillow**: Two-stage player card generator. After Attempt 1, Nano Banana 3 turns the selected video frame into a stylized 3:4 field hockey stadium portrait in the background; once all attempts finish, Pillow composites the portrait and averaged `0–100` ratings onto `card-template.png`.
- **Gemini 3.8 Flash-Lite TTS (`gemini-3.8-flash-lite-tts`)**: Generates natural voice audio for welcome messages, target callouts, per-attempt coaching feedback, and session outros across 7 languages.
- **Gemini Platform Agent Runtime (`Agent/`)**: Containerized FastAPI runtime hosting the ADK graph workflow via `/api/reasoning_engine` (`:query`) and `/api/stream_reasoning_engine`, deployed with `agents-cli`.
- **Cloud Run Backend (`Backend/`)**: FastAPI service that normalizes browser-recorded WebM clips into H.264 MP4 via FFmpeg, uploads media to Cloud Storage, coordinates pipeline stages through Firestore transactional locks, and compiles the final HTML report.
- **Cloud Firestore**: Real-time state store (`events` and `sessions` collections). The backend handles writes while client screens listen to `onSnapshot()` updates for instant UI transitions.
- **Cloud Storage (GCS)**: Stores normalized shot and player MP4 videos, WAV audio clips, PNG player cards, and standalone HTML coaching reports.
- **Frontend Client (Next.js 14 / React - *Omitted for IP*)**: Multi-screen web app (Host Panel, Show Screen, Dual-Camera Recorder, Leaderboard, and Coaching View) that records and uploads camera clips with `player_id` and `attempt_no` metadata.

---

## Architecture Diagram

![AI Hockey Challenge Architecture](https://storage.googleapis.com/ai-pg-demo-media/ai-hockey-challenge-architecture.png)

### Multi-Agent Graph Workflow

```mermaid
flowchart TD
    START(["START: Dual Video gs:// URIs"]) --> T["technique_agent (Side Cam @ 4 FPS)"]
    START --> S["speed_agent (Shot Cam @ 15 FPS)"]
    START --> A["trajectory_agent (Shot Cam @ 15 FPS)"]

    T --> JOIN{"analysis_join (ADK JoinNode)"}
    S --> JOIN
    A --> JOIN

    JOIN --> PREP_SUM["prepare_summarizer_input"]
    JOIN --> PREP_SCORE["prepare_scores_input"]

    PREP_SUM --> SUM["summarizer_agent"]
    SUM --> DB_FB["update_firestore_feedback_node"]

    PREP_SCORE --> SCORE["scores_agent"]
    SCORE --> DB_SCORE["update_firestore_scores_node"]

    DB_FB --> FIN{"finalize_join (ADK JoinNode)"}
    DB_SCORE --> FIN
    FIN --> DONE(["completed_message_function"])
```

Each attempt is scored out of **100 points** (`Accuracy 0–40` + `Technique 0–30` + `Speed 0–30`):
- **Accuracy (`0–40`)**: Direct target hit (`37–40`), post/crossbar strike (`33–36`), adjacent cage zone (`30–35`), center/other cage zone (`25–30`), narrow miss (`20–24`), wide miss (`16–20`).
- **Technique (`0–30`)**: Hand grip spacing, low athletic stance, stick-flex loading, weight transfer, and follow-through (`26–30` strong, `21–25` solid, `17–20` developing).
- **Speed (`0–30`)**: Calibrated for ~5m indoor/event shooting booths (`45+ MPH` = `26–30`, `30–44 MPH` = `22–25`, `<30 MPH` = `19–21`).

### Key Engineering Decisions

1. **Per-Agent Camera & Frame-Rate Isolation**: A brisk field hockey shot across a 5-meter booth reaches the backboard in roughly `0.25s`, so default 1 FPS video sampling misses most of the ball's flight, while passing both orthogonal cameras to one prompt confuses left/right cage coordinates. Using ADK `before_model_callback`, `technique_agent` only sees the side camera at `4 FPS`, while `speed_agent` and `trajectory_agent` only see the net-facing camera with `VideoMetadata(fps=15.0)` (`3–8` frames of ball flight).
2. **Two-Tier Parallel Execution & Backboard Physics Guardrails**: Running the three vision agents concurrently and branching `summarizer_agent` and `scores_agent` in parallel after `analysis_join` keeps total latency to two LLM round-trips. Because standard `3.66m × 2.14m` field hockey goals have a `46 cm` lower backboard and sideboards, low goals often bounce inside the cage; `_resolve_ground_truth_zone` verifies whether the ball settled inside the cage so internal backboard rebounds are never misclassified as post strikes.
3. **Transactional Pipeline Reconciler & Two-Stage Cards**: Two mobile cameras uploading over venue Wi-Fi finish at different times. `Backend/main.py` uses an `8.0s` grace window alongside `@firestore.transactional` claim locks so stages never run twice. Generating the Stage 1 hero portrait right after Attempt 1 also hides image generation time while the player takes Attempts 2 and 3.

---

## Real-World Agentic Use Cases

While AI Hockey Challenge focuses on field hockey, the underlying architecture (**synchronized multi-angle video ingestion, parallel high-FPS vision agents in an ADK graph, deterministic physics/domain checks, and automated report compilation**) applies directly to practical operational problems:

### 1. Sports Academies & Automated Drill Analysis
- **Accessible Biomechanical Coaching**: Hockey clubs, cricket nets, golf ranges, and batting cages can evaluate stick/club mechanics, ball speed, and target placement from standard smartphone cameras without dedicated radar guns or optical motion-capture rigs.
- **Session-Over-Session Progression**: Structured Pydantic scores stored in Firestore let coaches and players track technique and accuracy improvements across training sessions.

### 2. Manufacturing & Assembly Line Quality Assurance
- **Multi-Angle Defect Inspection**: Top-down and side-profile cameras on a conveyor line can feed parallel vision agents at tailored frame rates to check part alignment, seal integrity, and surface defects simultaneously.
- **Deterministic Pass/Fail Guardrails**: Pairing structured model outputs with Python validation rules ensures consistent defect classifications and auditable visual reports.

### 3. Physical Therapy & Workplace Ergonomics
- **Movement & Posture Screening**: Physiotherapy clinics and industrial safety teams can assess range of motion, joint symmetry, or lifting posture from dual-angle video clips, producing clear corrective feedback and rubric scores over time.

### 4. Warehouse & Dock-Door Verification
- **Automated Shipment Condition Reports**: Synchronize multi-camera dock uploads with transactional state locks to verify pallet wrapping, parcel condition, and hazard labels automatically before dispatch.

---

## Project Structure

```text
ai-hockey-challenge-public/
├── Agent/                                 # ADK 2.0 Multi-Agent Graph & Agent Runtime Server
│   ├── __init__.py                        # Package entrypoint
│   ├── agent.py                           # Specialist LlmAgents, cage physics guardrails & Workflow DAG
│   ├── agent_utils.py                     # Lazy Firestore client, text cleaner & retry helpers
│   ├── instructions.py                    # Prompts for technique, speed, trajectory, summary & scoring
│   ├── server.py                          # FastAPI HTTP (:query) & NDJSON streaming server
│   ├── agents-cli-manifest.yaml           # Gemini Platform Agent Runtime manifest
│   ├── deploy.sh                          # Deployment script via agents-cli (updates Backend/.env)
│   ├── Dockerfile                         # Non-root Python 3.12 container image
│   ├── requirements.txt                   # Agent Python dependencies
│   ├── .env.example                       # Environment configuration template
│   └── .gcloudignore                      # Deployment ignore rules
├── Backend/                               # FastAPI Gateway, Reconciler & Media/Report Pipeline
│   ├── main.py                            # REST routes & event-driven pipeline reconciler
│   ├── agent_runtime_utils.py             # Authenticated client for Gemini Platform Agent Runtime
│   ├── firestore_utils.py                 # Firestore state management & transactional claim locks
│   ├── gcs_utils.py                       # Cloud Storage upload helpers
│   ├── gemini_utils.py                    # Two-stage Player Card pipeline (Hydrogen + Nano Banana 3 + Pillow)
│   ├── tts_utils.py                       # Multilingual coaching TTS via Gemini 3.8 Flash-Lite TTS
│   ├── tts_lang_manager.py                # Prompt templates across 7 languages
│   ├── video_utils.py                     # FFmpeg WebM-to-MP4 H.264 normalizer
│   ├── html_editor.py                     # BeautifulSoup HTML report compiler + Three.js injector
│   ├── summary-template.html              # HTML report template with Three.js 3D trajectory viewer
│   ├── GoogleSans-Regular.ttf             # Font used for Pillow card composition
│   ├── images/                            # Blank card template & app logo
│   ├── build.sh                           # Cloud Build script
│   ├── deploy.sh                          # Cloud Run deployment script (--no-cpu-throttling)
│   ├── Dockerfile                         # Python 3.11 + FFmpeg container image
│   ├── requirements.txt                   # Backend Python dependencies
│   ├── .env.example                       # Environment configuration template
│   ├── .gcloudignore                      # Cloud Build ignore rules
│   └── tests/                             # Unit tests, sample report generator & smoke tests
├── docs/
│   └── multi_agent_workflow_guide.md      # Walkthrough of ADK 2.0 graph workflows
├── cors-config.json                       # GCS CORS configuration for browser media playback
└── LICENSE                                # Apache 2.0 License
```

*(Note: The `Frontend/` directory has been omitted for privacy and IP reasons.)*

---

## API & Protocol Specification

To connect a custom frontend, send write actions to the **Backend** REST API and subscribe to `events/{event_id}` and `sessions/{player_id}` in **Cloud Firestore** via `onSnapshot()`.

### Backend REST Endpoints (`Backend/main.py`)

Parameters are sent as URL query parameters unless marked as `multipart/form-data`:

| Method | Endpoint | Parameters | Description |
| :--- | :--- | :--- | :--- |
| `GET` | `/ping` | — | Health check returning `{"status": "ok"}`. |
| `POST` | `/create_event` | `eventName`, `event_id`, `password` | Creates `events/{event_id}` in Firestore (default language: `English`). |
| `POST` | `/add_event_player` | `event_id`, `player_id` *(player name)* | Creates `sessions/{name}-{uuid}` with `attempt_1` target; returns `{"player_id": "..."}`. |
| `POST` | `/set_active_session` | `event_id`, `player_id` | Sets `events/{event_id}.current_player` for show screens. |
| `POST` | `/add_attempt` | `event_id`, `player_id`, `attempt_no` | Initializes `attempt_2` or `attempt_3` with a random target corner. |
| `POST` | `/set_active_attempt` | `event_id`, `player_id`, `attempt_no` | Updates `sessions/{player_id}.current_attempt`. |
| `POST` | `/upload_video` | **Multipart**: `player_id`, `attempt_no`, `video_type` (`shot` \| `player`), `file` | Transcodes clip to H.264 MP4, uploads to GCS, and runs `advance_session_pipeline`. |
| `POST` | `/update_session_status` | `status` (`ready` \| `recording` \| `recorded` \| `ended`), `player_id` | Updates session status; `ended` locks completed attempts and triggers report compilation. |
| `POST` | `/generate_welcome_audio` | `event_id`, `player_id` | Synthesizes welcome WAV audio (`welcome_audio_url`). |
| `POST` | `/generate_pre_attempt_audio` | `event_id`, `player_id`, `attempt_no` | Synthesizes target callout WAV audio (`attempt_{n}.audio_url`). |
| `POST` | `/generate_outro_audio` | `event_id`, `player_id` | Synthesizes session wrap-up WAV audio (`outro_audio_url`). |
| `POST` | `/generate_feedback_audio` | `event_id`, `player_id`, `attempt_no` | Synthesizes spoken coaching audio (`attempt_{n}.coaching_audio`). |
| `POST` | `/call_runtime_agent` | `query`, `player_id`, `attempt_no`, `event_id` *(opt)* | Directly invokes the Agent Runtime workflow and generates feedback TTS. |
| `POST` | `/generate_player_image` | `player_id` | Triggers Stage 1 hero portrait generation via the reconciler. |
| `POST` | `/generate_card` | `player_id` | Triggers Stage 2 Pillow player card composition. |
| `POST` | `/generate_html` | `player_id`, `event_id` | Triggers standalone HTML coaching report compilation. |
| `POST` | `/advance_pipeline` | `player_id`, `event_id` *(opt)* | Manually nudges the idempotent pipeline reconciler. |
| `POST` | `/retry_report` | `player_id`, `event_id` *(opt)* | Resets failed/stuck stage flags and retries missing assets + HTML compilation. |
| `POST` | `/update_admin_settings` | `admin_control` (`language` \| `test_mode`), `event_id`, `value` | Updates event language or test mode. |
| `DELETE` | `/delete_session` | `player_id` | Deletes `sessions/{player_id}`. |
| `DELETE` | `/delete_attempt` | `player_id`, `attempt_no` | Removes `attempt_{n}` from `sessions/{player_id}`. |

### Agent Runtime `:query` Payload (`Agent/server.py`)

```json
{
  "class_method": "query",
  "input": {
    "query": "Analyze hockey shot technique and velocity",
    "player_id": "Alex-8a2b1c90-...",
    "attempt_no": 1,
    "language": "English"
  }
}
```

---

## Getting Started

### Prerequisites
- Python 3.11+ (Python 3.12 recommended for `Agent/`) and `ffmpeg` installed locally
- Active **Google Cloud Project** with billing and **Gemini Platform** enabled
- **Cloud Firestore** database in Native mode and four **Cloud Storage** buckets (videos, audio, HTML reports, player cards)
- [`agents-cli`](https://pypi.org/project/agents-cli/) for Agent Runtime deployment

---

### 1. Local Development Setup

#### Step A: Authenticate Google Cloud ADC
```bash
gcloud auth application-default login
gcloud config set project YOUR_GCP_PROJECT_ID
```

#### Step B: Run the Agent Service (`port 8080`)
```bash
cd Agent
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

cp .env.example .env
# Edit Agent/.env with your PROJECT_ID and FIRESTORE_ID

uvicorn server:app --reload --host 0.0.0.0 --port 8080
```

#### Step C: Run the Backend Service (`port 8000`)
```bash
cd Backend
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

cp .env.example .env
# Edit Backend/.env with your PROJECT_ID, FIRESTORE_ID, GCS buckets,
# and set AGENT_RUNTIME_URL="http://localhost:8080/api/reasoning_engine" for local runs

uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

To run the offline unit test suite from the repository root:
```bash
pytest Backend/tests/test_accuracy_gating.py \
       Backend/tests/test_physics_and_retry.py \
       Backend/tests/test_pipeline_reliability.py \
       Backend/tests/test_two_stage_card.py
```

---

### 2. Production Deployment on Google Cloud

#### Step A: Enable APIs & Create GCS Buckets
```bash
gcloud services enable \
  run.googleapis.com \
  cloudbuild.googleapis.com \
  firestore.googleapis.com \
  storage.googleapis.com \
  aiplatform.googleapis.com

for BUCKET in YOUR_VIDEO_BUCKET YOUR_AUDIO_BUCKET YOUR_HTML_BUCKET YOUR_CARD_BUCKET; do
  gcloud storage buckets create "gs://${BUCKET}" --location=europe-west1
  gcloud storage buckets update "gs://${BUCKET}" --cors-file=cors-config.json
done
```

#### Step B: Deploy the Agent to Gemini Platform Agent Runtime
```bash
cd Agent
cp .env.example .env
# Fill in PROJECT_ID, AGENT_ENGINE_LOCATION, FIRESTORE_ID, and STAGING_BUCKET

./deploy.sh
```
`Agent/deploy.sh` deploys the ADK workflow and automatically updates `AGENT_RUNTIME_URL` in `../Backend/.env`.

#### Step C: Deploy the Backend to Cloud Run
> [!IMPORTANT]
> **Background Pipeline Tasks Require `--no-cpu-throttling`**: Endpoints like `/upload_video` and `/update_session_status` return immediately while `advance_session_pipeline` runs agent calls, TTS synthesis, portrait generation, and HTML compilation inside FastAPI `BackgroundTasks`. Keep `--no-cpu-throttling` enabled (configured in `Backend/deploy.sh`) so Cloud Run does not freeze background work after the HTTP response completes.

```bash
cd ../Backend
./build.sh
./deploy.sh
```

---

## Environment Variables Reference

### Agent Service (`Agent/.env`)

| Variable | Description | Example / Placeholder |
| :--- | :--- | :--- |
| `PROJECT_ID` | Google Cloud Project ID | `your-gcp-project-id` |
| `AGENT_ENGINE_LOCATION` | Gemini Platform Agent Runtime region | `europe-west1` |
| `FIRESTORE_ID` | Cloud Firestore database ID | `ai-hockey-challenge-db` |
| `STAGING_BUCKET` | GCS staging bucket for Agent Runtime builds | `gs://your-gcp-project-id-staging` |
| `SERVICE_ACCOUNT` | *(Optional)* Custom IAM service account email | `your-project-number-compute@developer.gserviceaccount.com` |

### Backend Service (`Backend/.env`)

| Variable | Description | Example / Placeholder |
| :--- | :--- | :--- |
| `PROJECT_ID` | Google Cloud Project ID | `your-gcp-project-id` |
| `AGENT_ENGINE_LOCATION` | Region where Agent Runtime is deployed | `europe-west1` |
| `FIRESTORE_ID` | Cloud Firestore database ID | `ai-hockey-challenge-db` |
| `HOCKEY_VIDEO_STORAGE_BUCKET` | GCS bucket for MP4 `shot` & `player` videos | `your-hockey-videos-bucket` |
| `HOCKEY_AUDIO_STORAGE_BUCKET` | GCS bucket for synthesized WAV audio | `your-hockey-audio-bucket` |
| `HOCKEY_HTML_STORAGE_BUCKET` | GCS bucket for compiled HTML coaching reports | `your-hockey-reports-bucket` |
| `CARD_STORAGE_BUCKET` | GCS bucket for hero portraits & player cards | `your-hockey-cards-bucket` |
| `AGENT_RUNTIME_URL` | Deployed Agent Runtime `:query` URL | `https://europe-west1-aiplatform.googleapis.com/v1/projects/YOUR_PROJECT_NUMBER/locations/europe-west1/reasoningEngines/YOUR_REASONING_ENGINE_ID:query` |

---

## License

Distributed under the Apache 2.0 License. See `LICENSE` for more information.
