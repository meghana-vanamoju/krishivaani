# KrishiVaani — కృషివాణి

**Agricultural knowledge, spoken in your language.**

KrishiVaani is a Telugu agricultural text-to-speech application designed to make farming information more accessible through voice-based communication. Powered by VISWAM.AI's Vachik Spanda Telugu TTS model, the application converts agricultural advisories and user-provided Telugu text into audible speech using lightweight, CPU-based inference.

The project demonstrates how regional language speech technologies can be applied to real-world challenges in agriculture and digital accessibility.

**Live Demo:** [KrishiVaani]([https://f6b3044112762ae0dd.gradio.live](https://krishivaani-j4c9.onrender.com/))

**Source Repository:** [KrishiVaani — Swecha GitLab](https://code.swecha.org/Meghana_Vanamoju/krishivaani)

**Model:** [Vachik Spanda Telugu Callcentre 5M](https://huggingface.co/viswamaicoe/vachik-spanda-telugu-callcentre-5M)

---

## 1. Objective

The primary objective of KrishiVaani is to bridge the accessibility gap between digital agricultural information and Telugu-speaking farming communities through regional language text-to-speech technology.

The project aims to:

- Make agricultural information accessible through Telugu audio.
- Reduce dependence on reading text-based agricultural advisories.
- Demonstrate a practical application of VISWAM.AI's Vachik TTS technology.
- Enable speech generation on affordable, CPU-based computing systems.
- Provide a simple and accessible interface for users with varying levels of digital literacy.
- Promote the adoption of regional language AI technologies in agriculture.
- Establish a foundation for future voice-enabled agricultural information systems.

---

## 2. Problem Statement

Agricultural information is increasingly distributed through digital platforms, government portals, mobile applications and online advisory services.

However, several challenges can limit its accessibility:

- Agricultural information may not be available in a farmer's preferred language.
- Text-heavy platforms can be difficult for users with limited reading proficiency.
- Technical agricultural terminology can make written information difficult to understand.
- Many AI-powered applications require expensive computing resources or external services.
- Regional language voice-based agricultural applications remain limited.

KrishiVaani addresses the text accessibility component of these challenges by converting existing Telugu agricultural information into speech.

Rather than requiring users to read lengthy advisories, the application allows them to listen to the same information in Telugu.

---

## 3. Proposed Solution

KrishiVaani provides a lightweight web-based interface through which users can select predefined agricultural advisories or enter their own Telugu text and convert it into speech.

The application integrates the official Vachik Spanda Telugu TTS model through ONNX Runtime, enabling speech synthesis without requiring a dedicated GPU or a paid external text-to-speech API.

The generated audio can be played directly within the application or downloaded as a WAV file for later use and distribution.

KrishiVaani is a speech accessibility tool. It does not independently generate agricultural recommendations, diagnose crop diseases or retrieve real-time weather information.

---

## 4. Key Features

### 4.1 Telugu Text-to-Speech

- Converts Telugu text into audible speech.
- Uses the official Vachik Spanda Telugu model.
- Supports regional language agricultural content.
- Generates audio through actual model inference.

### 4.2 Agricultural Advisory Library

Provides predefined Telugu advisory templates covering six agricultural categories.

| Category | Purpose |
|---|---|
| Irrigation | Water management and irrigation awareness |
| Crop Care | General crop maintenance information |
| Weather Precautions | General weather-related farming precautions |
| Soil Health | Soil maintenance and fertility awareness |
| Pest Awareness | General pest monitoring and prevention awareness |
| Harvesting | Harvesting and post-harvest awareness |

These templates provide illustrative agricultural information and are not personalized or dynamically generated recommendations.

### 4.3 Custom Telugu Text Input

- Allows users to enter their own Telugu content.
- Supports agricultural messages, announcements and advisories.
- Provides a character counter.
- Enables conversion of existing written information into speech.

### 4.4 Audio Playback

- Plays generated speech directly within the application.
- Provides an audio preview interface.
- Displays generated audio through an interactive player.

### 4.5 Audio Download

- Allows users to download generated speech as a WAV file.
- Enables offline listening to previously downloaded audio.
- Supports sharing recorded advisories through external communication platforms.

### 4.6 Responsive User Interface

- Clean, agriculture-inspired visual design.
- Responsive desktop and mobile layouts.
- Light and dark themes.
- Telugu and English interface labels.
- Organized advisory selection and speech generation workspace.

### 4.7 Lightweight Inference

- CPU-based speech synthesis.
- Compact ONNX model.
- No dedicated GPU requirement.
- No paid TTS API dependency.
- Local inference after the required model assets have been downloaded.

---

## 5. Target Users

KrishiVaani is intended for:

- Telugu-speaking farmers.
- Agricultural extension workers.
- Rural community organizations.
- Agricultural educators and trainers.
- Farmer producer organizations.
- Volunteers working on rural digital literacy.
- Developers exploring regional language speech technologies.

The application can also serve as a reference implementation for integrating lightweight Indian language TTS models into practical applications.

---

## 6. Use Cases

### Agricultural Advisory Distribution

Agricultural extension workers can convert written Telugu advisories into audio messages for distribution among farming communities.

### Rural Digital Accessibility

Users who find reading digital agricultural information difficult can listen to the same content through speech.

### Agricultural Education

Educators and trainers can prepare Telugu audio explanations for agricultural awareness programmes.

### Community Communication

Community organizations can convert Telugu announcements and agricultural awareness messages into downloadable audio.

### Offline Audio Consumption

Generated WAV files can be downloaded and played later without requiring an active internet connection.

---

## 7. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application development and inference orchestration |
| Gradio | Web interface and application hosting |
| Vachik Spanda | Telugu text-to-speech model |
| ONNX Runtime | Lightweight model inference |
| NumPy | Numerical and audio-related processing |
| Hugging Face Hub | Official model asset distribution |
| CSS | Custom user interface styling |
| SVG | Lightweight visual assets |
| Pytest | Automated testing |
| Git | Version control |
| Swecha GitLab | Source code management |
| Gradio Share | Temporary public demonstration |

---

## 8. System Architecture

KrishiVaani follows a modular architecture that separates the user interface, agricultural content, speech synthesis service and model inference runtime.

### Architecture Overview

    ┌─────────────────────────────────────┐
    │                User                 │
    │       Telugu Text / Advisory        │
    └──────────────────┬──────────────────┘
                       │
                       ▼
    ┌─────────────────────────────────────┐
    │         Gradio User Interface       │
    │    Input · Templates · Controls     │
    └──────────────────┬──────────────────┘
                       │
                       ▼
    ┌─────────────────────────────────────┐
    │          TTS Service Layer          │
    │    Input Handling · Orchestration   │
    └──────────────────┬──────────────────┘
                       │
                       ▼
    ┌─────────────────────────────────────┐
    │       Telugu Text Processing        │
    │      Phonemization / Encoding       │
    └──────────────────┬──────────────────┘
                       │
                       ▼
    ┌─────────────────────────────────────┐
    │       Vachik Spanda TTS Model       │
    │        ONNX Runtime · CPU           │
    └──────────────────┬──────────────────┘
                       │
                       ▼
    ┌─────────────────────────────────────┐
    │          Generated WAV Audio        │
    └──────────────────┬──────────────────┘
                       │
                ┌──────┴──────┐
                ▼             ▼
         Audio Playback   WAV Download

### Architectural Principles

- Separation of responsibilities.
- Lightweight application dependencies.
- Modular speech synthesis implementation.
- Reusable agricultural advisory templates.
- Local-first inference.
- Minimal infrastructure requirements.
- Maintainable and extensible project structure.

---

## 9. Vachik TTS Model Integration

KrishiVaani uses the official Vachik Spanda Telugu Callcentre 5M model developed by VISWAM.AI.

### Model Specifications

| Parameter | Details |
|---|---|
| Model | Vachik Spanda Telugu Callcentre 5M |
| Publisher | VISWAM.AI |
| Model repository | viswamaicoe/vachik-spanda-telugu-callcentre-5M |
| Task | Text-to-Speech |
| Language | Telugu |
| Model size | Approximately 5.4 MB |
| Model scale | Approximately 5 million parameters |
| Inference format | ONNX |
| Inference device | CPU |
| Voice | Female |
| Output sample rate | 16,000 Hz |
| Audio channels | Mono |
| Download format | WAV |
| Model license | CC BY 4.0 |

### Why Vachik Spanda?

The model was selected because of its:

- Compact model size.
- Telugu language specialization.
- CPU-compatible inference.
- Low infrastructure requirements.
- Suitability for lightweight regional language applications.
- Availability through the official VISWAM.AI Hugging Face repository.

### Inference Implementation

KrishiVaani directly integrates the official ONNX model assets using ONNX Runtime.

This implementation avoids dependence on the unavailable Vachik Python package distribution while retaining the official Vachik model for speech synthesis.

The application does not substitute another TTS model, use prerecorded speech as a fallback or simulate model output.

### Official Resources

- [Vachik TTS Collection](https://huggingface.co/collections/viswamaicoe/vachik-tts)
- [Vachik Spanda Telugu Model](https://huggingface.co/viswamaicoe/vachik-spanda-telugu-callcentre-5M)
- [VISWAM.AI Hugging Face Organization](https://huggingface.co/viswamaicoe)

---

## 10. Application Workflow

1. The user opens the KrishiVaani application.
2. The user selects a predefined agricultural advisory or enters custom Telugu text.
3. The application passes the input to the speech synthesis service.
4. Telugu text is processed into the representation required by the model.
5. The Vachik Spanda ONNX model performs speech synthesis using the CPU.
6. The generated speech is prepared as a WAV audio output.
7. The user listens to the generated audio through the built-in player.
8. The user can download the WAV file for later use.

---

## 11. Project Structure

    krishivaani/
    ├── app.py
    ├── config.py
    │
    ├── audio/
    │   ├── __init__.py
    │   ├── phonemizer.py
    │   └── vachik_runtime.py
    │
    ├── services/
    │   ├── __init__.py
    │   └── tts_service.py
    │
    ├── templates/
    │   ├── __init__.py
    │   └── advisories.py
    │
    ├── assets/
    │   ├── krishivaani.css
    │   └── SVG visual assets
    │
    ├── tests/
    │   └── test_basic.py
    │
    ├── docs/
    │   └── BLOCKERS.md
    │
    ├── requirements.txt
    ├── .gitignore
    └── README.md

### Component Responsibilities

| Component | Responsibility |
|---|---|
| app.py | Gradio interface, event handling and application launch |
| config.py | Central application configuration |
| audio/phonemizer.py | Telugu text preparation and phonemization |
| audio/vachik_runtime.py | Vachik ONNX model loading and inference |
| services/tts_service.py | Speech synthesis orchestration |
| templates/advisories.py | Predefined agricultural advisory content |
| assets/ | Custom styling and visual resources |
| tests/ | Automated application tests |
| docs/ | Technical investigation and blocker documentation |
| requirements.txt | Python dependency definitions |

---

## 12. System Requirements

### Software Requirements

- Python with support for the required ONNX Runtime and Gradio dependencies.
- Git.
- pip or uv package manager.
- Modern web browser.
- Internet connection for initial dependency and model asset downloads.

### Hardware Requirements

- CPU-based computer or laptop.
- Sufficient RAM for Python, Gradio and model inference.
- Available storage for application dependencies and model assets.

A dedicated GPU is not required.

### Tested Environment

| Component | Environment |
|---|---|
| Operating system | Debian GNU/Linux 13 |
| Processor | AMD Ryzen 5 3500U |
| Memory | Approximately 16 GB |
| Inference | CPU |
| Interface framework | Gradio 6.32.0 |
| Model runtime | ONNX Runtime |

The project has been demonstrated on a CPU-only development laptop. Minimum hardware requirements have not been formally benchmarked.

---

## 13. Installation and Setup

### Step 1: Clone the Repository

    git clone https://code.swecha.org/Meghana_Vanamoju/krishivaani.git
    cd krishivaani

### Step 2: Create a Virtual Environment

Using Python:

    python3 -m venv .venv
    source .venv/bin/activate

Alternatively, using uv:

    uv venv .venv
    source .venv/bin/activate

### Step 3: Install Dependencies

Using pip:

    python -m pip install --upgrade pip
    python -m pip install -r requirements.txt

Alternatively, using uv:

    uv pip install --python .venv/bin/python -r requirements.txt

Use a Python version compatible with the dependencies defined in the repository.

### Step 4: Run the Application

    python app.py

Alternatively:

    .venv/bin/python app.py

### Step 5: Access the Application

Open the local application URL displayed in the terminal.

The default local address is typically:

http://127.0.0.1:7860

The initial model download may require an internet connection. Once the necessary model assets are available locally, speech synthesis is performed on the local CPU.

---

## 14. Usage Guide

### Generate Speech from an Agricultural Advisory

1. Open the application in a web browser.
2. Select an agricultural advisory category.
3. Review the populated Telugu text.
4. Modify the text if required.
5. Select the speech generation control.
6. Wait for the model to complete inference.
7. Listen to the generated Telugu speech.
8. Download the WAV audio if required.

### Generate Speech from Custom Text

Enter a Telugu message in the text input area.

Example:

    రైతులు పంటలకు అవసరమైన నీటిని సరైన సమయంలో అందించాలి.
    నేలలో తేమను పరిశీలించి నీటిపారుదల చేపట్టాలి.
    నీటిని వృథా చేయకుండా జాగ్రత్తలు తీసుకోవాలి.

Select the speech generation control to convert the message into audio.

### Download Generated Audio

After successful speech generation, use the available download control to save the WAV file.

The downloaded audio can be played using a compatible media player without requiring KrishiVaani to remain running.

### Change the Interface Theme

Use the theme control in the application header to switch between light and dark modes.

---

## 15. User Interface

The KrishiVaani interface is designed around simplicity, accessibility and agricultural relevance.

### Design Approach

- Nature-inspired green and neutral colour palette.
- Minimal visual distractions.
- Clear content hierarchy.
- Telugu branding.
- Responsive layouts.
- Accessible input and audio controls.
- Light and dark theme support.

### Main Interface Components

| Component | Description |
|---|---|
| Header | Application branding, model status and theme control |
| Hero section | Project purpose and introduction |
| Message workspace | Telugu text input and advisory preparation |
| Advisory library | Six agricultural advisory categories |
| Speech controls | Initiates text-to-speech generation |
| Voice preview | Displays and plays generated audio |
| Download control | Saves generated WAV audio |
| Footer | Project and model attribution |

The interface is built using Gradio with custom CSS and lightweight SVG assets.

---

## 16. Testing and Validation

KrishiVaani has undergone automated testing and manual application validation.

### Automated Testing

Run the test suite using:

    python -m pytest -q

The automated test suite covers basic application behaviour.

Python syntax validation can also be performed using:

    python -m py_compile app.py templates/advisories.py tests/test_basic.py

### Manual Validation

| Validation Area | Status |
|---|---|
| Application startup | Verified |
| Official Vachik ONNX inference | Verified |
| Telugu speech generation | Verified locally |
| 16 kHz mono WAV output | Verified |
| Audio preview | Verified locally |
| WAV download control | Verified locally |
| Agricultural advisory selection | Verified |
| Desktop interface | Verified |
| Mobile interface | Verified |
| Light and dark themes | Verified |
| Public Gradio application loading | Verified |

The recorded automated validation completed with three passing tests.

Public speech generation and file download should be rechecked whenever a new public demo session is launched.

---

## 17. Performance and Resource Efficiency

KrishiVaani is designed to operate on conventional CPU-based systems rather than relying on dedicated GPU infrastructure.

The lightweight Vachik Spanda model helps reduce model storage requirements and enables practical local speech generation.

### Observed Development Results

| Metric | Observed Result |
|---|---|
| Model asset size | Approximately 5.4 MB |
| Inference device | CPU |
| Audio sample rate | 16 kHz |
| Audio channels | Mono |
| Example speech generation time | Approximately 4–9 seconds |
| Dedicated GPU | Not required |
| External paid TTS API | Not required |

These timings are observations from individual development runs and are not formal performance benchmarks.

Actual inference time may vary depending on input length, hardware, model initialization and system load.

---

## 18. Deployment

### Local Deployment

KrishiVaani can be launched directly from the project environment:

    source .venv/bin/activate
    python app.py

Local deployment is suitable for development, testing and demonstrations on the host computer.

### Temporary Public Deployment

The application supports temporary public access using Gradio's sharing functionality.

**Public demonstration URL:**

https://f6b3044112762ae0dd.gradio.live

The public URL forwards requests to the application running on the host computer.

For the public demonstration to remain accessible:

- The host computer must remain powered on.
- The application process must remain running.
- The host must maintain an active internet connection.
- The Gradio sharing session must remain active.

Gradio share URLs are temporary and may change when the application is restarted.

### Hugging Face Spaces

The project has been prepared for Hugging Face Spaces deployment.

However, an attempted deployment encountered an HTTP 402 account or hosting restriction. Permanent Hugging Face hosting has therefore not been completed.

The temporary Gradio public demonstration is used as an alternative.

### Source Code Management

Swecha GitLab remains the primary source repository:

https://code.swecha.org/Meghana_Vanamoju/krishivaani

---

## 19. Privacy and Security

KrishiVaani follows a lightweight application design without requiring user registration or a dedicated database.

### Privacy Considerations

- Speech inference is performed on the application host.
- No paid external text-to-speech API is used.
- Users are not required to create an account.
- The application does not require personal information for speech generation.
- Model assets are retrieved from the official model repository.

When public sharing is enabled, submitted text and generated audio pass through the public application infrastructure.

Users should avoid submitting confidential information, personal identifiers or sensitive agricultural records through the public demonstration.

The current application is a prototype and has not undergone a comprehensive production security or privacy audit.

---

## 20. Challenges and Solutions

| Challenge | Resolution |
|---|---|
| Vachik Python package unavailable through the attempted installation route | Integrated official ONNX model assets directly |
| CPU-only development environment | Selected the lightweight Vachik Spanda model |
| Model runtime integration | Implemented modular text processing and ONNX inference |
| Dependency compatibility | Configured an isolated Python virtual environment |
| Regional language speech generation | Integrated Telugu-specific model processing |
| User interface accessibility | Developed a responsive Gradio interface with custom styling |
| Hugging Face deployment restriction | Used Gradio public sharing as an alternative |
| Temporary hosting dependency | Documented host and connectivity requirements |

Technical investigation details are maintained in `docs/BLOCKERS.md`.

---

## 21. Current Limitations

KrishiVaani is currently a functional prototype with the following limitations:

- Speech synthesis is limited to Telugu.
- The current model provides a fixed voice.
- The application does not generate agricultural recommendations independently.
- Predefined agricultural advisories are static.
- No real-time weather or agricultural market data integration is available.
- No crop disease diagnosis or personalized crop recommendations are provided.
- Speech generation time depends on input length and available computing resources.
- Initial model asset retrieval requires internet access.
- Public demonstration links are temporary.
- Permanent cloud deployment has not been completed.
- Large-scale concurrent usage has not been formally evaluated.
- Speech quality has not been formally evaluated through a structured user study.

Agricultural information provided through the application should not be considered a substitute for advice from qualified agricultural experts.

---

## 22. Future Enhancements

### 22.1 Multilingual Speech Support

Extend the application to additional Indian languages using compatible regional language TTS models.

### 22.2 Agricultural Knowledge Integration

Integrate verified agricultural information from trusted government, research and agricultural extension sources.

### 22.3 Weather-Based Advisories

Explore integration with reliable weather data providers to deliver relevant agricultural information in audio form.

### 22.4 District-Specific Information

Provide localized agricultural content based on regional crops, seasonal conditions and verified district-level information.

### 22.5 Voice-Based Interaction

Integrate automatic speech recognition to allow users to interact with the application using spoken Telugu.

### 22.6 Offline Application

Explore a standalone offline distribution suitable for rural environments with limited internet connectivity.

### 22.7 Mobile Accessibility

Develop a mobile-friendly application or Progressive Web Application for easier access through smartphones.

### 22.8 Audio Sharing

Provide convenient sharing of generated agricultural audio through supported communication platforms.

### 22.9 Model Evaluation

Conduct structured evaluations covering:

- Telugu pronunciation accuracy.
- Agricultural terminology pronunciation.
- Speech intelligibility.
- Inference latency.
- Memory consumption.
- User experience among Telugu-speaking communities.

### 22.10 Permanent Deployment

Establish stable hosting infrastructure with appropriate resource management, monitoring, security and availability controls.

All enhancements listed in this section are proposed future work and are not part of the current implementation.

---

## 23. Social Impact

KrishiVaani explores the potential of regional language AI to improve access to agricultural knowledge.

Its intended social benefits include:

- Improving access to digital agricultural information.
- Supporting Telugu-speaking farming communities.
- Reducing dependence on text-based communication.
- Encouraging inclusive regional language technology.
- Supporting agricultural awareness and education.
- Demonstrating practical applications of lightweight AI models.
- Promoting affordable and accessible speech technologies.

The project aligns with the broader objectives of linguistic inclusion, digital accessibility and community-oriented technology development.

These represent intended benefits rather than measured outcomes from a field deployment.

---

## 24. Project Status

| Component | Status |
|---|---|
| Core application | Implemented |
| Telugu text-to-speech | Implemented |
| Vachik ONNX integration | Implemented |
| Agricultural advisory templates | Implemented |
| Custom Telugu input | Implemented |
| Audio playback | Implemented |
| WAV download | Implemented |
| Responsive interface | Implemented |
| Light and dark themes | Implemented |
| Automated testing | Completed for current scope |
| Local deployment | Verified |
| Temporary public demonstration | Available during active sharing session |
| Permanent cloud deployment | Pending |
| Multilingual support | Future enhancement |
| Real-time agricultural data | Future enhancement |

**Current development stage:** Functional prototype.

---

## 25. Contributing

Contributions that improve accessibility, regional language support, speech synthesis quality, agricultural content and application maintainability are welcome.

### Contribution Workflow

1. Clone or fork the repository.
2. Create a dedicated feature or fix branch.
3. Implement the proposed changes.
4. Run the automated test suite.
5. Validate the application manually where applicable.
6. Update relevant documentation.
7. Submit a merge request for review.

### Contribution Guidelines

- Preserve the modular project architecture.
- Avoid unnecessary dependencies.
- Maintain CPU-compatible inference.
- Use verified agricultural information.
- Respect the licenses of models and third-party resources.
- Do not commit access tokens, credentials, virtual environments, model caches or generated audio.
- Document new features and implementation limitations.
- Ensure existing functionality remains operational.

---

## 26. Acknowledgements

KrishiVaani acknowledges the contributions and technologies of:

### VISWAM.AI

For developing and publishing the Vachik TTS model collection and advancing Indian language speech technologies.

### Swecha Telangana

For supporting open-source development, community-oriented technology initiatives and practical AI experimentation.

### Hugging Face

For providing infrastructure for model discovery, distribution and access.

### ONNX Runtime

For enabling efficient and portable machine learning inference.

### Gradio

For providing an accessible framework for building and demonstrating machine learning applications.

### Open-Source Community

For maintaining the tools, libraries and resources that support the development of accessible AI applications.

---

## 27. References

- [VISWAM.AI](https://huggingface.co/viswamaicoe)
- [Vachik TTS Collection](https://huggingface.co/collections/viswamaicoe/vachik-tts)
- [Vachik Spanda Telugu Callcentre 5M](https://huggingface.co/viswamaicoe/vachik-spanda-telugu-callcentre-5M)
- [Swecha Telangana](https://swecha.org/)
- [ONNX Runtime Documentation](https://onnxruntime.ai/docs/)
- [Gradio Documentation](https://www.gradio.app/docs)
- [Hugging Face Hub Documentation](https://huggingface.co/docs/huggingface_hub/)
- [KrishiVaani Source Repository](https://code.swecha.org/Meghana_Vanamoju/krishivaani)

---

## 28. License

### Application Source Code

The licensing terms for the KrishiVaani application source code are subject to the license explicitly adopted in the project repository.

Until a project license is formally selected and included in the repository, no specific open-source license is asserted for the application source code.

### Vachik TTS Model

KrishiVaani uses the Vachik Spanda Telugu Callcentre 5M model published by VISWAM.AI.

The model is distributed under the Creative Commons Attribution 4.0 International (CC BY 4.0) license.

- Model publisher: VISWAM.AI
- Model repository: viswamaicoe/vachik-spanda-telugu-callcentre-5M
- Model license: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)

Appropriate attribution must be maintained when using or redistributing the model in accordance with its license terms.

### Third-Party Dependencies

All third-party libraries, frameworks and resources remain subject to their respective licenses.

The application does not claim ownership of the Vachik model or other third-party technologies.

---

**KrishiVaani — కృషివాణి**

*Agricultural knowledge, spoken in your language.*

Built to explore the potential of regional language AI for accessible agricultural communication.
