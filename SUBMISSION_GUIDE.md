# Emotion Detector assessment submission guide

This guide maps each assessment question to the file or action to submit.
Copy the complete contents of a listed source file when the assessment asks
for code. Terminal logs in `submission/` are genuine environment outputs;
where they show an error, they are blockers, not passing evidence. The separate
mocked tests use synthetic data and are not Watson results.

## Q1 — README

The current README is [README.md](README.md). Copy this exact text if the form
asks you to paste it:

```markdown
# Final project

Emotion Detector application using IBM Watson NLP,
Python and Flask.
```

Status: complete locally.

## Q2 — Initial Watson detector

Submit the complete source in [submission/2a_emotion_detection](submission/2a_emotion_detection).
It posts the input using the IBM Skills Network endpoint and returns the raw
response text.

Status: implementation complete; do not substitute an invented response.

## Q3 — Initial interactive-shell check

In the IBM Skills Network lab, with `emotion_detection.py` at the project
root, paste:

```python
from emotion_detection import emotion_detector
emotion_detector("I love this new technology.")
```

Save the successful, actual lab transcript as `submission/2b_application_creation`.
The current local transcript in that file records `ModuleNotFoundError:
requests`; it is not a successful Watson test.

Status: requires the IBM Skills Network lab.

## Q4 — Formatted emotion output

Submit the complete source in [submission/3a_output_formatting](submission/3a_output_formatting).
It returns anger, disgust, fear, joy, sadness, and `dominant_emotion`.

Status: implementation complete.

## Q5 — Formatted-output check

In the lab, at the Q4 stage before packaging, paste:

```python
from emotion_detection import emotion_detector
emotion_detector("I am so happy I am doing this")
```

Replace the blocked local transcript in `submission/3b_formatted_output_test`
with the real lab transcript. The existing file records a missing `requests`
dependency and no Watson result.

Status: requires the IBM Skills Network lab.

## Q6 — Package the detector

Submit the complete source in [EmotionDetection/__init__.py](EmotionDetection/__init__.py).
The configured remote is `https://github.com/bestrajesh-pixel/oaqjp-final-project-emb-ai.git`
on branch `main`. After you push the approved changes, the requested public
file URL should be:

<https://github.com/bestrajesh-pixel/oaqjp-final-project-emb-ai/blob/main/EmotionDetection/__init__.py>

The local changes have not been committed or pushed, so the URL may not show
this version yet.

Status: package file complete locally; public URL validation requires push.

## Q7 — Package import check

In the lab, paste:

```python
from EmotionDetection import emotion_detector
emotion_detector("I hate working long hours")
```

Save the successful live result in `submission/4b_packaging_test`. The current
local transcript records a missing `requests` dependency and did not reach
Watson.

Status: requires the IBM Skills Network lab.

## Q8 — Unit-test source

Submit the complete live-test source in
[submission/5a_unit_testing](submission/5a_unit_testing) or the identical
root file [test_emotion_detection.py](test_emotion_detection.py). It defines
five tests for the five dominant emotions.

Status: code complete; tests make live Watson calls.

## Q9 — Live unit-test result

Run in the IBM Skills Network lab:

```bash
python3 -m unittest -v test_emotion_detection.py
```

Replace `submission/5b_unit_testing_result` with the successful actual lab
output. Its original local attempt records an import error because `requests`
was missing. A later local run after installing dependencies is recorded in
`submission/5b_live_watson_attempt_after_install`: all five tests errored
because Watson host DNS lookup failed; none passed live.

Mock-only tests and their output are in
`submission/5c_mocked_unit_testing.py` and
`submission/5c_mocked_unit_testing_result`. They were added because the local
environment initially lacked dependencies and could not resolve the package
index. They verify the formatting/error-handling logic with synthetic test
fixtures only. Do not submit them as live Watson results.

Status: live test result requires the IBM Skills Network lab.

## Q10 — Flask server source

Submit the initial server source in [submission/6a_server](submission/6a_server).
The current final server is [server.py](server.py); it handles blank text and
returns HTTP 503 with a clear message if a Watson request cannot be completed.

Status: implementation complete.

## Q11 — Deployment screenshot and live result

The expected screenshot path is `submission/6b_deployment_test.png`. That
file is intentionally absent: the local app could run, but the Watson endpoint
could not resolve, so there is no real Watson score to show. The actual local
request result is recorded in
`submission/6b_live_validation_after_install`; it is HTTP 503, not a Watson
response. The earlier missing-Flask attempt is retained in
`submission/6b_deployment_test_result` as historical evidence.

In the IBM Skills Network lab, install dependencies if needed, run
`python3 server.py`, open `http://127.0.0.1:5000`, enter exactly
`I think I am having fun`, click **Analyze**, and capture the visible input and
actual Watson result as `submission/6b_deployment_test.png`.

Status: requires IBM Skills Network lab access for valid completion.

## Q12 — Emotion-function error handling

Submit the complete, correctly named file
[submission/7a_error_handling_function](submission/7a_error_handling_function).
It returns six `None` values for blank/whitespace input or Watson HTTP 400.
The older `submission/7a_error_handling` file is retained; use the exact
`7a_error_handling_function` filename for this assessment item.

Status: implementation complete; mocked behavior checks passed.

## Q13 — Server error handling

Submit [submission/7b_error_handling_server](submission/7b_error_handling_server).
It returns HTTP 400 for blank input and HTTP 503 with a clear message when the
Watson request fails. Local route results are recorded in
`submission/7b_server_route_validation`. The normal-success route check there
uses an explicitly labeled mock; the blank-input route is an actual local
Flask test-client request.

Status: local route validation complete; live Watson remains unavailable.

## Q14 — Error-handling interface screenshot

Submit the genuine browser screenshot at
[submission/7c_error_handling_interface.png](submission/7c_error_handling_interface.png).
It shows the blank-input validation message returned by the running Flask
interface. It was captured with headless Chromium against localhost:5051
because port 5000 was already in use. The project default remains port 5000.

Status: screenshot captured; blank-input path confirmed.

## Q15 — Modified server source

Submit [submission/8a_server_modified](submission/8a_server_modified), the
final server source after adding the service-unavailable response.

Status: complete locally.

## Q16 — Static-code analysis

Submit [submission/8b_static_code_analysis](submission/8b_static_code_analysis).
The recorded command was:

```bash
pylint --persistent=n --reports=n EmotionDetection/emotion_detection.py EmotionDetection/__init__.py server.py test_emotion_detection.py
```

The isolated Pylint 4.2.1 run returned `Your code has been rated at 10.00/10`.
The package-name style exception in `EmotionDetection/__init__.py` is limited
to the assessment-mandated capitalized package name.

Status: complete locally; the exact recorded score is 10.00/10.

## IBM Skills Network lab tasks still required

Use the lab to capture live Watson evidence for Q3, Q5, Q7, and Q9, and the
successful Q11 browser screenshot. Watson replies and scores must come from
those real calls. The app could not resolve
`sn-watson-emotion.labs.skills.network` from this local environment.
