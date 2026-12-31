# Deployment test status

Flask and the project dependencies are now installed in the temporary
environment at `/tmp/emotion-detector-venv`. A genuine blank-input screenshot
was captured at `submission/7c_error_handling_interface.png`. The Q11 success
screenshot cannot be produced locally because the Watson endpoint DNS lookup
fails; no successful Watson result is available to show. See
`submission/6b_live_validation_after_install` for the actual HTTP 503.

In the IBM Skills Network lab, from the project directory:

1. Run `python3 -m pip install -r requirements.txt` if dependencies are not
   already installed.
2. Run `python3 server.py` and wait for Flask's local server startup message.
3. Open `http://127.0.0.1:5000` in the lab browser.
4. Enter `I think I am having fun`, choose **Analyze**, and confirm the
   statement and returned emotion scores/dominant emotion appear.
5. Capture the browser window with the statement and result visible, then save
   the genuine screenshot as `submission/6b_deployment_test.png`.
