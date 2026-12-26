
// ----------------------------------
// 1. API Configuration
// ----------------------------------

const API_BASE_URL = "http://127.0.0.1:8000";

let currentConversationId = null;


// ----------------------------------
// 2. Page Navigation
// ----------------------------------

const menuItems = document.querySelectorAll(".menu-item");

const pages = document.querySelectorAll(".page");


menuItems.forEach((item) => {

    item.addEventListener("click", () => {

        const selectedPage = item.dataset.page;

        // Remove active class from all menu items
        menuItems.forEach((menu) => {
            menu.classList.remove("active");
        });

        // Activate selected menu item
        item.classList.add("active");

        // Hide all pages
        pages.forEach((page) => {
            page.classList.remove("active");
        });

        // Show selected page
        document.getElementById(
            `${selectedPage}-page`
        ).classList.add("active");

        // Load analytics when analytics page opens
        if (selectedPage === "analytics") {
            loadAnalytics();
        }

    });

});


// ----------------------------------
// 3. Chat Functionality
// ----------------------------------

const userInput = document.getElementById("user-input");

const sendButton = document.getElementById("send-btn");

const chatMessages = document.getElementById("chat-messages");


function addMessage(content, sender) {

    const message = document.createElement("div");

    message.classList.add("message");

    if (sender === "user") {
        message.classList.add("user-message");
        message.textContent = content;
    } else {
        message.classList.add("ai-message");

        const formattedHTML = marked.parse(content);

        message.innerHTML = DOMPurify.sanitize(formattedHTML);
    }

    chatMessages.appendChild(message);

    chatMessages.scrollTop = chatMessages.scrollHeight;
}



async function sendMessage() {

    const query = userInput.value.trim();

    if (!query) {
        return;
    }

    // Display user's message
    addMessage(query, "user");

    userInput.value = "";

    sendButton.disabled = true;
    sendButton.textContent = "Thinking...";

    try {

        const response = await fetch(
            `${API_BASE_URL}/chat/`,
            {
                method: "POST",

                headers: {
                    "Content-Type": "application/json"
                },

                body: JSON.stringify({
                    query: query,
                    conversation_id: currentConversationId
                })
            }
        );

        const data = await response.json();

        if (!response.ok) {
            throw new Error(
                data.detail || "Unable to process your question."
            );
        }

        // Save conversation ID for future messages
        currentConversationId = data.conversation_id;

        // Display AI answer
        addMessage(
            data.answer || "No answer was generated.",
            "ai"
        );

        // Display agent information
        if (data.agents_used?.length) {
            addMessage(
                `Agents used: ${data.agents_used.join(", ")}`,
                "ai"
            );
        }

        // Display sources
        if (data.sources?.length) {
            addMessage(
                "Sources:\n" +
                data.sources.map((source) => {
                    return source.url
                        ? `${source.title || "Web source"}: ${source.url}`
                        : `Document ID: ${source.document_id}, Chunk: ${source.chunk_index}`;
                }).join("\n"),
                "ai"
            );
        }

    } catch (error) {

        addMessage(
            `Error: ${error.message}`,
            "ai"
        );

    } finally {

        sendButton.disabled = false;
        sendButton.textContent = "Send";

        userInput.focus();
    }

}


// Send button click
sendButton.addEventListener("click", sendMessage);


// Press Enter to send, Shift + Enter for a new line
userInput.addEventListener("keydown", (event) => {

    if (event.key === "Enter" && !event.shiftKey) {

        event.preventDefault();

        sendMessage();

    }

});


// ----------------------------------
// 4. New Conversation
// ----------------------------------

const newChatButton = document.getElementById("new-chat-btn");


newChatButton.addEventListener("click", () => {

    currentConversationId = null;

    chatMessages.innerHTML = `
        <div class="welcome-card">
            <h2>What can I help you with?</h2>
            <p>
                Ask questions about uploaded documents
                or research information from the web.
            </p>
        </div>
    `;

    userInput.value = "";

    // Switch back to Chat page
    document.querySelector('[data-page="chat"]').click();

});


// ----------------------------------
// 5. PDF Upload
// ----------------------------------

const fileInput = document.getElementById("file-input");

const uploadButton = document.getElementById("upload-btn");

const uploadStatus = document.getElementById("upload-status");


uploadButton.addEventListener("click", async () => {

    const file = fileInput.files[0];

    if (!file) {

        uploadStatus.textContent = "Please select a PDF first.";

        return;

    }

    const formData = new FormData();

    formData.append("file", file);

    uploadButton.disabled = true;
    uploadButton.textContent = "Uploading...";

    uploadStatus.textContent = "Processing your document...";

    try {

        const response = await fetch(
            `${API_BASE_URL}/documents/upload`,
            {
                method: "POST",
                body: formData
            }
        );

        const data = await response.json();

        if (!response.ok) {
            throw new Error(
                data.detail || "Document upload failed."
            );
        }

        uploadStatus.textContent =
            `${data.file_name} uploaded successfully. ` +
            `${data.total_chunks} chunks processed.`;

        fileInput.value = "";

    } catch (error) {

        uploadStatus.textContent =
            `Error: ${error.message}`;

    } finally {

        uploadButton.disabled = false;
        uploadButton.textContent = "Upload Document";

    }

});


// ----------------------------------
// 6. Analytics Dashboard
// ----------------------------------

const analyticsContent = document.getElementById(
    "analytics-content"
);

const refreshAnalyticsButton = document.getElementById(
    "refresh-analytics-btn"
);


async function loadAnalytics() {

    analyticsContent.textContent = "Loading analytics...";

    try {

        const response = await fetch(
            `${API_BASE_URL}/analytics/`
        );

        const data = await response.json();

        if (!response.ok) {
            throw new Error(
                data.detail || "Unable to load analytics."
            );
        }

        analyticsContent.innerHTML = `
            <div class="analytics-grid">

                <div class="analytics-card">
                    <h3>Total Conversations</h3>
                    <p>${data.total_conversations}</p>
                </div>

                <div class="analytics-card">
                    <h3>Total Messages</h3>
                    <p>${data.total_messages}</p>
                </div>

                <div class="analytics-card">
                    <h3>Agent Runs</h3>
                    <p>${data.total_agent_runs}</p>
                </div>

                <div class="analytics-card">
                    <h3>Total Tokens</h3>
                    <p>${data.token_usage.total_tokens}</p>
                </div>

                <div class="analytics-card">
                    <h3>Average Latency</h3>
                    <p>${data.average_latency_ms} ms</p>
                </div>

                <div class="analytics-card">
                    <h3>Successful Runs</h3>
                    <p>${data.execution_status.successful}</p>
                </div>

            </div>

            <div class="analytics-card agent-usage-card">
                <h3>Agent Usage</h3>
                <pre>${JSON.stringify(data.agent_usage, null, 2)}</pre>
            </div>

        `;

    } catch (error) {

        analyticsContent.textContent =
            `Error: ${error.message}`;

    }

}


refreshAnalyticsButton.addEventListener(
    "click",
    loadAnalytics
);
