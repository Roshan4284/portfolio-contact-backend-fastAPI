# Contact-form email setup

Your FastAPI backend sends every form submission to the Google Apps Script URL in `Backend.py`. The script then sends the email to you using your Google account.

## One-time setup

1. Open the Google Apps Script project that owns the current `GOOGLE_SCRIPT_URL` from `Backend.py`.
2. Replace its code with the contents of `GoogleAppsScript.gs`.
3. The prepared script already uses your existing `portfolio contact` Sheet and the recipient address from your previous script. Do not change them unless you want to use a different Sheet or recipient inbox.

4. Click **Deploy** > **New deployment** and select **Web app**.
5. Set **Execute as** to **Me**. This allows the script to send email from your Google account.
6. Set access to the option that permits visitors to your public website to use the web app (shown as **Anyone** or **Anyone with the link**, depending on your Google account).
7. Click **Deploy**, authorize the script when Google asks, and copy the web-app URL ending in `/exec`.
8. Replace `GOOGLE_SCRIPT_URL` in `Backend.py` with that copied `/exec` URL if it changed.

## Test

1. Start the API from the `FastAPI` folder:

   ```powershell
   uvicorn Backend:app --reload
   ```

2. Submit the form in `index.html` using an email address you can check.
3. Confirm that the recipient inbox receives an email headed `New portfolio message from ...` and that replying to it addresses the visitor who completed the form.

## Important for a public website

`http://127.0.0.1:8000` works only on your own computer. Before other people can submit your form, deploy the FastAPI backend to a public HTTPS host, then replace the `fetch` URL in `index.html` with that public backend URL.