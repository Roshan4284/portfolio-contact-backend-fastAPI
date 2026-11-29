// Paste this entire file into the Google Apps Script project used by GOOGLE_SCRIPT_URL.
const SPREADSHEET_ID = "19nXevHsAZSa8jG-znoA-Z0ZfMQxQPYxhGiSfHXXg478";
const RECIPIENT_EMAIL = "roshanjha9743@gmail.com";

function doPost(e) {
  try {
    const name = cleanText(e.parameter.name, "Name");
    const email = cleanText(e.parameter.email, "Email");
    const message = cleanText(e.parameter.message, "Message");

    const sheet = SpreadsheetApp
      .openById(SPREADSHEET_ID)
      .getSheets()[0];

    sheet.appendRow([new Date(), name, email, message]);

    MailApp.sendEmail({
      to: RECIPIENT_EMAIL,
      subject: `New portfolio message from ${name}`,
      body: `Name: ${name}\nEmail: ${email}\n\nMessage:\n${message}`,
      htmlBody: `
        <h2>New portfolio contact message</h2>
        <p><strong>Name:</strong> ${escapeHtml(name)}</p>
        <p><strong>Email:</strong> ${escapeHtml(email)}</p>
        <p><strong>Message:</strong></p>
        <p>${escapeHtml(message).replace(/\n/g, "<br>")}</p>
      `,
      replyTo: email,
      name: "Portfolio Website"
    });

    return jsonResponse({
      status: "success",
      message: "Message saved and email sent successfully"
    });
  } catch (error) {
    console.error(error);
    return jsonResponse({
      status: "error",
      message: "The message could not be saved or emailed"
    });
  }
}

function doGet() {
  return jsonResponse({
    status: "success",
    message: "Portfolio contact email service is running"
  });
}

function cleanText(value, fieldName) {
  const text = String(value || "").trim();
  if (!text) {
    throw new Error(`${fieldName} is required.`);
  }
  return text;
}

function escapeHtml(value) {
  return String(value)
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;")
    .replace(/'/g, "&#39;");
}

function jsonResponse(data) {
  return ContentService
    .createTextOutput(JSON.stringify(data))
    .setMimeType(ContentService.MimeType.JSON);
}