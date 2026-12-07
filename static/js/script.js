const sendBtn = document.getElementById("send-btn");
const input = document.getElementById("user-input");
const chatBox = document.getElementById("chat-box");
const language = document.getElementById("language");

const historyList = document.getElementById("history-list");
const newChatBtn = document.getElementById("new-chat");

const historyToggle = document.getElementById("history-toggle");
const historySection = document.getElementById("history-section");

// =========================
// Event Listeners
// =========================

sendBtn.addEventListener("click", sendMessage);

input.addEventListener("keypress", function (e) {

    if (e.key === "Enter") {

        sendMessage();

    }

});

if (newChatBtn) {

    newChatBtn.addEventListener("click", newChat);

}

if (historyToggle) {

    historyToggle.addEventListener("click", toggleHistory);

}

// =========================
// Time
// =========================

function getTime() {

    return new Date().toLocaleTimeString([], {

        hour: "2-digit",

        minute: "2-digit"

    });

}

// =========================
// User Message
// =========================

function addUserMessage(message) {

    chatBox.innerHTML += `

    <div class="message user-message">

        <div class="bubble">

            <div class="name">👩 You</div>

            ${message}

            <div class="time">${getTime()}</div>

        </div>

        <div class="avatar">👩</div>

    </div>

    `;

}

// =========================
// Bot Message
// =========================

function addBotMessage(message) {

    chatBox.innerHTML += `

    <div class="message bot-message">

        <div class="avatar">🤖</div>

        <div class="bubble">

            <div class="name">🌾 AI शेतकरी मित्र</div>

            ${message}

            <div class="time">${getTime()}</div>

        </div>

    </div>

    `;

}

// =========================
// Scroll Bottom
// =========================

function scrollBottom() {

    chatBox.scrollTop = chatBox.scrollHeight;

}

// =========================
// Send Message
// =========================

async function sendMessage() {

    const question = input.value.trim();

    if (question === "") return;

    addUserMessage(question);

    input.value = "";

    scrollBottom();

    try {

        const response = await fetch("/chat", {

            method: "POST",

            headers: {

                "Content-Type": "application/json"

            },

            body: JSON.stringify({

                message: question,

                language: language.value

            })

        });

        const data = await response.json();

        addBotMessage(data.response);

        scrollBottom();

        if (historySection.style.display === "block") {

            loadHistory();

        }

    }

    catch (error) {

        addBotMessage("❌ Server Error.");

    }

}
// =========================
// Toggle History
// =========================

function toggleHistory() {

    if (historySection.style.display === "none") {

        historySection.style.display = "block";

        loadHistory();

    } else {

        historySection.style.display = "none";

    }

}

// =========================
// Load History
// =========================

async function loadHistory() {

    try {

        const response = await fetch("/history");

        const chats = await response.json();

        historyList.innerHTML = "";

        if (chats.length === 0) {

            historyList.innerHTML = `
                <li style="padding:10px;color:white;">
                    कोणताही संवाद उपलब्ध नाही.
                </li>
            `;

            return;

        }

        chats.forEach(chat => {

            const li = document.createElement("li");

            li.className = "history-item";

           li.innerHTML = `
                <strong>${
                    chat.question.length > 30
                    ? chat.question.substring(0,30) + "..."
                    : chat.question
                }</strong>
                <br>
                <small>${chat.created_at}</small>
            `;

            li.addEventListener("click", async () => {

                try {

                    const response = await fetch(`/history/${chat.id}`);

                    const data = await response.json();

                    chatBox.innerHTML = "";

                    addUserMessage(data.question);

                    addBotMessage(data.answer);

                    scrollBottom();

                }

                catch (err) {

                    console.log(err);

                }

            });

            historyList.appendChild(li);

        });

    }

    catch (err) {

        console.log("History Error :", err);

    }

}
// =========================
// New Chat
// =========================

function newChat() {

    chatBox.innerHTML = `

    <div class="message bot-message">

        <div class="avatar">🤖</div>

        <div class="bubble">

            <div class="name">🌾 AI शेतकरी मित्र</div>

            नमस्कार शेतकरी! 👋

            <br><br>

            AI शेतकरी मित्रामध्ये आपले स्वागत आहे.

            <br><br>

            तुम्ही खालील विषयांवर प्रश्न विचारू शकता.

            <br><br>

            🌱 पीक माहिती
            <br>
            🌿 खत माहिती
            <br>
            💧 सिंचन
            <br>
            🦠 रोग माहिती
            <br>
            ✅ उपाय

        </div>

    </div>

    `;

    input.value = "";

    input.focus();

    scrollBottom();

    historySection.style.display = "none";

}

// =========================
// Auto Scroll on Load
// =========================

window.onload = function () {

    scrollBottom();

    historySection.style.display = "none";

};

// =========================
// Optional Refresh History
// =========================

// जर History Open असेल तर दर 10 सेकंदांनी Refresh होईल

setInterval(() => {

    if (historySection &&
        historySection.style.display === "block") {

        loadHistory();

    }

}, 10000);

// =========================
// End of File
// =========================