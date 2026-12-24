
// HK SmartCampus AI - Chat and Voice Features

const input = document.getElementById("user-input");
const chatBox = document.getElementById("chat-box");
const inputArea = document.querySelector(".input-area");

// Add microphone button
const micButton = document.createElement("button");
micButton.type = "button";
micButton.textContent = "🎤";
micButton.title = "Speak your question";
inputArea.insertBefore(micButton, inputArea.lastElementChild);

// Voice recognition setup
const SpeechRecognition =
    window.SpeechRecognition || window.webkitSpeechRecognition;

let recognition = null;

if (SpeechRecognition) {
    recognition = new SpeechRecognition();
    recognition.lang = "en-IN";
    recognition.continuous = false;
    recognition.interimResults = false;

    recognition.onresult = function(event) {
        input.value = event.results[0][0].transcript;
        sendMessage();
    };

    recognition.onerror = function() {
        micButton.textContent = "🎤";
        alert("Voice recognition failed. Please try again.");
    };

    recognition.onend = function() {
        micButton.textContent = "🎤";
    };
}

micButton.addEventListener("click", function() {
    if (!recognition) {
        alert("Voice input is not supported in this browser. Try Google Chrome.");
        return;
    }

    micButton.textContent = "🔴";
    recognition.start();
});

// Speak chatbot answer
function speakAnswer(text) {
    if (!("speechSynthesis" in window)) {
        alert("Voice output is not supported in this browser.");
        return;
    }

    window.speechSynthesis.cancel();

    const speech = new SpeechSynthesisUtterance(text);
    speech.lang = "en-IN";
    speech.rate = 1;

    window.speechSynthesis.speak(speech);
}

// Add message to chat
function addMessage(text, className) {
    const messageDiv = document.createElement("div");
    messageDiv.className = className;

    const content = document.createElement("div");
    content.className = "message-content";
    content.textContent = text;

    messageDiv.appendChild(content);

    if (className === "bot-message") {
        const speakButton = document.createElement("button");
        speakButton.type = "button";
        speakButton.textContent = "🔊";
        speakButton.title = "Listen to this answer";
        speakButton.style.marginTop = "8px";
        speakButton.style.cursor = "pointer";
        speakButton.onclick = function() {
            speakAnswer(text);
        };

        messageDiv.appendChild(speakButton);
    }

    chatBox.appendChild(messageDiv);
    chatBox.scrollTop = chatBox.scrollHeight;

    return messageDiv;
}

// Send question to Flask backend
async function sendMessage() {
    const message = input.value.trim();

    if (message === "") {
        return;
    }

    addMessage(message, "user-message");
    input.value = "";

    // Thinking animation
    const loadingDiv = addMessage("Thinking...", "bot-message");
    loadingDiv.classList.add("typing");

    try {
        const response = await fetch("/chat", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                message: message
            })
        });

        if (!response.ok) {
            throw new Error("Server error");
        }

        const data = await response.json();

        loadingDiv.classList.remove("typing");
        loadingDiv.innerHTML = "";

        const answer = data.response || "Sorry, I could not find an answer.";

        const content = document.createElement("div");
        content.className = "message-content";
        content.textContent = answer;
        loadingDiv.appendChild(content);

        const speakButton = document.createElement("button");
        speakButton.type = "button";
        speakButton.textContent = "🔊 Listen";
        speakButton.style.marginTop = "8px";
        speakButton.style.cursor = "pointer";
        speakButton.onclick = function() {
            speakAnswer(answer);
        };

        loadingDiv.appendChild(speakButton);

    } catch (error) {
        loadingDiv.classList.remove("typing");
        loadingDiv.textContent =
            "Unable to connect. Please try again.";
    }

    chatBox.scrollTop = chatBox.scrollHeight;
}
