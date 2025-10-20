// --- Sélection des éléments DOM ---
const chatbox = document.querySelector(".chatbox");
const openBtn = document.getElementById("open-chat");
const closeBtn = document.getElementById("close-chat");
const sendBtn = document.getElementById("send-btn");
const inputField = document.getElementById("user-input");
const messagesContainer = document.querySelector(".chatbox__messages");

// --- Ouverture/fermeture du chat ---
openBtn.addEventListener("click", () => {
  chatbox.classList.add("chatbox--active");
});

closeBtn.addEventListener("click", () => {
  chatbox.classList.remove("chatbox--active");
});

// --- Fonction pour ajouter message dans la bulle ---
function addMessage(content, sender) {
  const msgDiv = document.createElement("div");
  msgDiv.textContent = content;
  msgDiv.classList.add(sender === "user" ? "user-msg" : "bot-msg");
  messagesContainer.appendChild(msgDiv);
  messagesContainer.scrollTop = messagesContainer.scrollHeight;
}

// --- Fonction pour envoyer la question au serveur Flask ---
async function sendMessage() {
  const question = inputField.value.trim();
  if (!question) return;

  // Affiche le message utilisateur
  addMessage(question, "user");
  inputField.value = "";

  try {
    const response = await fetch("/ask", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ question }),
    });

    if (!response.ok) throw new Error("Erreur serveur");

    const data = await response.json();
    addMessage(data.answer, "bot");
  } catch (err) {
    addMessage("❌ Une erreur est survenue. Réessayez.", "bot");
    console.error(err);
  }
}

// --- Envoi via bouton ou Enter ---
sendBtn.addEventListener("click", sendMessage);
inputField.addEventListener("keypress", (e) => {
  if (e.key === "Enter") sendMessage();
});
