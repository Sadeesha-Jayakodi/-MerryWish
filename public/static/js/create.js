const form = document.getElementById("form");
const preview = document.getElementById("preview");
const button = document.getElementById("submit");
const statusBox = document.getElementById("status");
const limits = { recipient_name: 40, sender_name: 40, message: 300 };
const fallback = { recipient_name: "your friend", sender_name: "you", message: "Your message will appear here." };

const values = () => Object.fromEntries(new FormData(form));
const clean = (text) => text.replace(/\r\n/g, "\n").normalize("NFC").trim();
const length = (text) => [...text].length; // counts code points, like Python

function update() {
  const data = values();
  preview.className = "card " + data.template_key;
  for (const key in limits) {
    preview.querySelector(`[data-f="${key}"]`).textContent = clean(data[key]) || fallback[key];
  }
  const size = length(clean(data.message));
  document.getElementById("count").textContent = `${size} / 300`;
  preview.querySelector(".msg").classList.toggle("long", size > 160);
}

function showErrors(errors) {
  for (const key in limits) document.getElementById("e-" + key).textContent = errors[key] || "";
  const first = Object.keys(errors)[0];
  if (first && form.elements[first].focus) form.elements[first].focus();
}

function check() {
  const errors = {};
  const data = values();
  for (const [key, max] of Object.entries(limits)) {
    const text = clean(data[key]);
    if (!text) errors[key] = "Fill in this field.";
    else if (length(text) > max) errors[key] = `Use ${max} characters or fewer.`;
    else if (key === "message" && text.split("\n").length > 8) errors[key] = "Use 8 lines or fewer.";
  }
  return errors;
}

form.addEventListener("input", update);
form.addEventListener("submit", async (event) => {
  event.preventDefault();
  if (button.disabled) return;
  const errors = check();
  showErrors(errors);
  statusBox.textContent = "";
  if (Object.keys(errors).length) return;
  button.disabled = true;
  button.textContent = "Creating…";
  try {
    const response = await fetch("/api/greetings", {
      method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(values()),
    });
    const result = await response.json();
    if (response.ok) {
      location.assign("/card/" + result.greeting.public_id);
      return;
    }
    showErrors(result.error.fields || {});
    statusBox.textContent = result.error.message;
  } catch {
    statusBox.textContent = "Couldn't save your card. Check your connection and try again.";
  }
  button.disabled = false;
  button.textContent = "Create greeting";
});
// Restore the button if the visitor comes back with the Back button.
window.addEventListener("pageshow", () => { button.disabled = false; button.textContent = "Create greeting"; update(); });
