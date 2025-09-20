let isSidebarOpen = false;

    function toggleSidebar() {
        const sidebar = document.getElementById('sidebar');
        isSidebarOpen = !isSidebarOpen;
        sidebar.classList.toggle('active', isSidebarOpen);
    }

    function autoResize(textarea) {
        textarea.style.height = 'auto';
        textarea.style.height = Math.min(textarea.scrollHeight, 120) + 'px';
    }

    // ---------------- CHAT MESSAGE ----------------
    function sendMessage() {
        const input = document.getElementById('messageInput');
        const message = input.value.trim();
        if (!message) return;

        addMessage(message, 'user');
        input.value = '';
        input.style.height = 'auto';

        fetch("/chat_message", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ message })
        })
        .then(res => res.json())
        .then(data => {
            addMessage(data.reply, 'bot');
        })
        .catch(err => {
            addMessage("⚠️ Server error. Please try again.", 'bot');
            console.error(err);
        });
    }

    function sendQuickReply(text) {
        document.getElementById('messageInput').value = text;
        sendMessage();
    }

    function handleKeyPress(event) {
        if (event.key === 'Enter' && !event.shiftKey) {
            event.preventDefault();
            sendMessage();
        }
    }

    function addMessage(text, sender) {
        const messagesContainer = document.getElementById('messagesContainer');
        const messageDiv = document.createElement('div');
        messageDiv.className = `message ${sender}-message`;
        messageDiv.innerHTML = `<p>${text.replace(/\n/g, '<br>')}</p>`;
        messagesContainer.appendChild(messageDiv);
        messagesContainer.scrollTop = messagesContainer.scrollHeight;
    }

    // ---------------- PDF UPLOAD ----------------
    document.addEventListener("DOMContentLoaded", () => {
        const pdfForm = document.getElementById("pdfForm");
        if (pdfForm) {
            pdfForm.addEventListener("submit", e => {
                e.preventDefault();
                const file = document.getElementById("pdfFile").files[0];
                if (!file) {
                    addMessage("⚠️ Please select a PDF file first.", 'bot');
                    return;
                }

                const formData = new FormData();
                formData.append("pdf_file", file);

                fetch("/upload_pdf", { method: "POST", body: formData })
                    .then(res => res.json())
                    .then(data => {
                        addMessage(data.message || data.error, 'bot');
                    })
                    .catch(err => {
                        addMessage("⚠️ Error uploading PDF.", 'bot');
                        console.error(err);
                    });
            });
        }
    });

    // ---------------- ASK FROM PDF ----------------
    function askPDF(question) {
        if (!question) return;

        addMessage(question, 'user');

        fetch("/ask_pdf", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ question })
        })
        .then(res => res.json())
        .then(data => {
            addMessage(data.answer, 'bot');
        })
        .catch(err => {
            addMessage("⚠️ Could not fetch answer from PDF.", 'bot');
            console.error(err);
        });
    }


    