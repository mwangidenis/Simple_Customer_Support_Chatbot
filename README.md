# 💬 Simple Customer Support Chatbot

A lightweight, browser-based chatbot that classifies customer questions into categories and responds with predefined answers. Built using **HTML**, **CSS**, and **JavaScript**, this chatbot runs entirely in the browser and includes **local storage** to preserve chat history across sessions.

---

## 🚀 Features

- ✅ Classifies questions into Billing, Technical Support, or General Inquiry
- ✅ Detects frustration and escalates to human support
- ✅ Scrollable chat history
- ✅ Persists conversation using localStorage
- ✅ No backend required — runs entirely in the browser
- ✅ Easy to customize and extend

---

## 📁 Project Structure
simple-chatbot/ ├── index.html       # Main interface └── script.js        # Chatbot logic with local storage


---

## 🧱 Technologies Used

- HTML5
- CSS3
- JavaScript (Vanilla)
- Browser localStorage

---

## ⚙️ How to Run

1. Clone or download the project folder
2. Open `index.html` in any modern browser
3. Type a question and press **Enter**
4. See the chatbot respond and remember your conversation

---

## 🧪 Sample Questions

- `"How do I update my payment method?"` → Billing
- `"My device is not working."` → Technical Support
- `"Where is your office located?"` → General Inquiry
- `"I'm frustrated with this service."` → Escalation

---

## 🛠️ Customization

To add new categories or responses:
- Edit the `keywords` and `responses` objects in `script.js`

To style the interface:
- Modify the CSS inside the `<style>` block in `index.html`

To clear chat history:
- Open browser dev tools → Application → Local Storage → Delete `chatHistory`

---

## 📌 Future Enhancements

- 🧹 Add a “Clear Chat” button
- 🧠 Upgrade to NLP-based classification
- 🌐 Connect to a backend or database
- 📱 Integrate with WhatsApp or Telegram

---
