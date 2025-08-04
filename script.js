// document.addEventListener("DOMContentLoaded", function () {
//     const submitBtn = document.getElementById("submitBtn");
//     const codeInput = document.getElementById("codeInput");
//     const reviewOutput = document.getElementById("reviewOutput");
//     const loading = document.getElementById("loading");

//     submitBtn.addEventListener("click", async function () {
//         const code = codeInput.value.trim();
//         if (!code) {
//             alert("Please enter some Python code.");
//             return;
//         }

//         loading.classList.remove("hidden");
//         reviewOutput.classList.add("hidden");
//         reviewOutput.innerText = "";

//         try {
//             const response = await fetch("http://127.0.0.1:8000/review/", {
//                 method: "POST",
//                 headers: { "Content-Type": "application/json" },
//                 body: JSON.stringify({ code: code }),
//             });

//             const result = await response.json();
//             loading.classList.add("hidden");

//             if (result.error) {
//                 reviewOutput.innerText = `Error: ${result.error}`;
//             } else {
//                 reviewOutput.innerText = result.review;
//             }

//             reviewOutput.classList.remove("hidden");
//         } catch (error) {
//             reviewOutput.innerText = "Failed to connect to backend.";
//             loading.classList.add("hidden");
//             reviewOutput.classList.remove("hidden");
//         }
//     });
// });

// Initialize CodeMirror editor
const editor = CodeMirror.fromTextArea(document.getElementById("codeEditor"), {
    lineNumbers: true,
    mode: "python",
    autoCloseBrackets: true,
    theme: "dracula"
});

// Function to send the code to the Flask backend
async function reviewCode() {
    const code = editor.getValue();
    if (!code.trim()) {
        alert("Please enter some Python code.");
        return;
    }

    document.getElementById("response").classList.add("hidden");
    document.getElementById("submitBtn").innerText = "Reviewing...";

    try {
        const response = await fetch("/review", {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
            },
            body: JSON.stringify({ code })
        });

        const data = await response.json();
        document.getElementById("submitBtn").innerText = "Review Code";

        if (data.suggestions) {
            document.getElementById("aiResponse").innerText = data.suggestions;
            document.getElementById("response").classList.remove("hidden");
        } else {
            document.getElementById("aiResponse").innerText = "No suggestions found.";
            document.getElementById("response").classList.remove("hidden");
        }
    } catch (error) {
        alert("An error occurred. Please try again.");
        console.error(error);
    }
}

// Event listener for the submit button
document.getElementById("submitBtn").addEventListener("click", reviewCode);
