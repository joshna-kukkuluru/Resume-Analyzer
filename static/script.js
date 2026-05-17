const body = document.body;
const storedTheme = localStorage.getItem("resume-theme");
if (storedTheme === "dark") body.classList.add("dark");

document.addEventListener("DOMContentLoaded", () => {
    const themeToggle = document.querySelector(".theme-toggle");
    const navToggle = document.querySelector(".nav-toggle");
    const navLinks = document.querySelector(".nav-links");
    const dropZone = document.querySelector(".drop-zone");
    const fileInput = document.querySelector("#resume");
    const fileName = document.querySelector(".file-name");
    const uploadForm = document.querySelector(".upload-card");
    const chatButton = document.querySelector(".chat-controls button");
    const voiceButton = document.querySelector(".voice-btn");
    const customRoleInput = document.querySelector("#custom_role");
    const jobRoleSelect = document.querySelector("#job_role");

    themeToggle?.addEventListener("click", () => {
        body.classList.toggle("dark");
        localStorage.setItem("resume-theme", body.classList.contains("dark") ? "dark" : "light");
    });

    navToggle?.addEventListener("click", () => navLinks?.classList.toggle("open"));

    if (dropZone && fileInput) {
        ["dragenter", "dragover"].forEach((eventName) => {
            dropZone.addEventListener(eventName, (event) => {
                event.preventDefault();
                dropZone.classList.add("dragover");
            });
        });

        ["dragleave", "drop"].forEach((eventName) => {
            dropZone.addEventListener(eventName, (event) => {
                event.preventDefault();
                dropZone.classList.remove("dragover");
            });
        });

        dropZone.addEventListener("drop", (event) => {
            const files = event.dataTransfer.files;
            if (files.length) {
                fileInput.files = files;
                updateFileName(files[0].name);
            }
        });

        fileInput.addEventListener("change", () => {
            if (fileInput.files.length) updateFileName(fileInput.files[0].name);
        });
    }

    uploadForm?.addEventListener("submit", () => {
        uploadForm.querySelector(".submit-btn")?.classList.add("loading");
        const role = customRoleInput?.value.trim() || jobRoleSelect?.value || "selected role";
        showToast(`Analyzing resume for ${role}...`);
    });

    document.querySelectorAll(".score-card").forEach((card) => {
        const score = Number(card.dataset.score || 0);
        const ring = card.querySelector(".ring");
        if (ring) {
            ring.style.background = `conic-gradient(var(--accent) 0 ${score}%, rgba(98,112,132,0.2) ${score}% 100%)`;
        }
    });

    document.querySelectorAll(".strength-meter").forEach((meter) => {
        const score = Number(meter.dataset.score || 0);
        requestAnimationFrame(() => meter.style.setProperty("--strength", `${score}%`));
    });

    customRoleInput?.addEventListener("input", () => {
        const value = customRoleInput.value.trim();
        if (value.length > 2) {
            customRoleInput.classList.add("typing");
        } else {
            customRoleInput.classList.remove("typing");
        }
    });

    customRoleInput?.addEventListener("change", () => {
        const value = customRoleInput.value.trim();
        if (value) showToast(`Custom role enabled: ${value}`);
    });

    chatButton?.addEventListener("click", () => {
        const input = document.querySelector(".chat-controls input");
        const log = document.querySelector(".chat-log");
        const question = input?.value.trim();
        if (!question || !log) return;
        const answer = getAssistantAnswer(question);
        log.innerHTML += `<p><strong>You:</strong> ${escapeHtml(question)}</p><p><strong>Assistant:</strong> ${answer}</p>`;
        input.value = "";
        log.scrollTop = log.scrollHeight;
    });

    voiceButton?.addEventListener("click", () => {
        const text = "Focus on missing role skills, measurable achievements, ATS keywords, and concise project bullets.";
        if ("speechSynthesis" in window) {
            window.speechSynthesis.cancel();
            window.speechSynthesis.speak(new SpeechSynthesisUtterance(text));
        }
    });

    function updateFileName(name) {
        if (fileName) fileName.textContent = name;
    }
});

function getAssistantAnswer(question) {
    const q = question.toLowerCase();
    if (q.includes("ats")) {
        return "Use clear section headings, simple formatting, contact links, and keywords from the selected job role.";
    }
    if (q.includes("skill")) {
        return "Add missing skills through a project bullet, certification, or tools section only when you can explain them.";
    }
    if (q.includes("summary")) {
        return "Write a 3-line summary with target role, strongest tools, best project area, and measurable value.";
    }
    return "Start with the top three suggestions in the dashboard, then revise your headline, summary, and strongest project.";
}

function escapeHtml(value) {
    return value.replace(/[&<>"']/g, (char) => ({
        "&": "&amp;",
        "<": "&lt;",
        ">": "&gt;",
        '"': "&quot;",
        "'": "&#039;",
    }[char]));
}

function showToast(message) {
    let toast = document.querySelector(".toast");
    if (!toast) {
        toast = document.createElement("div");
        toast.className = "toast";
        document.body.appendChild(toast);
    }
    toast.textContent = message;
    toast.classList.add("show");
    window.setTimeout(() => toast.classList.remove("show"), 3200);
}
